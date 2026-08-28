from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.finance.schemas import (
    AccountCreate,
    AccountResponse,
    ExpenseClaimCreate,
    ExpenseClaimResponse,
    JournalEntryCreate,
    JournalEntryResponse,
    ProfitAndLossStatement,
)
from app.domains.finance.services import FinanceService
from app.domains.identity.models import User

router = APIRouter(prefix="/finance", tags=["Financial Accounting & General Ledger"])


@router.post("/accounts", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
async def create_account(
    data: AccountCreate,
    current_user: User = Depends(require_permission("finance.view")),
    db: AsyncSession = Depends(get_db),
):
    acc = await FinanceService.create_account(db, data)
    return AccountResponse.model_validate(acc)


@router.get("/accounts", response_model=List[AccountResponse])
async def list_accounts(
    org_id: str,
    current_user: User = Depends(require_permission("finance.view")),
    db: AsyncSession = Depends(get_db),
):
    accounts = await FinanceService.list_accounts(db, org_id)
    return [AccountResponse.model_validate(a) for a in accounts]


@router.post("/journal-entries", response_model=JournalEntryResponse, status_code=status.HTTP_201_CREATED)
async def post_journal_entry(
    data: JournalEntryCreate,
    current_user: User = Depends(require_permission("journal.post")),
    db: AsyncSession = Depends(get_db),
):
    """Post a double-entry journal entry with strict debit/credit balance verification."""
    entry = await FinanceService.post_journal_entry(db, data, user_id=current_user.id)
    return JournalEntryResponse.model_validate(entry)


@router.get("/journal-entries", response_model=List[JournalEntryResponse])
async def list_journal_entries(
    branch_id: str,
    current_user: User = Depends(require_permission("finance.view")),
    db: AsyncSession = Depends(get_db),
):
    entries = await FinanceService.list_journal_entries(db, branch_id)
    return [JournalEntryResponse.model_validate(e) for e in entries]


@router.get("/profit-and-loss", response_model=ProfitAndLossStatement)
async def get_profit_and_loss(
    org_id: str,
    branch_id: str,
    current_user: User = Depends(require_permission("finance.view")),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve real-time P&L Statement with revenue, COGS, gross margin, labor, and net profit."""
    pnl = await FinanceService.get_profit_and_loss(db, org_id, branch_id)
    return pnl


@router.post("/expenses", response_model=ExpenseClaimResponse, status_code=status.HTTP_201_CREATED)
async def record_expense(
    data: ExpenseClaimCreate,
    current_user: User = Depends(require_permission("finance.view")),
    db: AsyncSession = Depends(get_db),
):
    exp = await FinanceService.record_expense(db, data)
    return ExpenseClaimResponse.model_validate(exp)
