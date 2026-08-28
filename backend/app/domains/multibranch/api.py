from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.multibranch.schemas import (
    HqComparisonResponse,
    InterBranchTransferCreate,
    InterBranchTransferResponse,
)
from app.domains.multibranch.services import MultiBranchService

router = APIRouter(prefix="/multibranch", tags=["Multi-Branch Chain Management"])


@router.post("/transfers", response_model=InterBranchTransferResponse, status_code=status.HTTP_201_CREATED)
async def create_transfer(
    data: InterBranchTransferCreate,
    current_user: User = Depends(require_permission("inventory.transfer")),
    db: AsyncSession = Depends(get_db),
):
    transfer = await MultiBranchService.create_transfer(db, data, user_id=current_user.id)
    return InterBranchTransferResponse.model_validate(transfer)


@router.post("/transfers/{transfer_id}/dispatch", response_model=InterBranchTransferResponse)
async def dispatch_transfer(
    transfer_id: str,
    current_user: User = Depends(require_permission("inventory.transfer")),
    db: AsyncSession = Depends(get_db),
):
    transfer = await MultiBranchService.dispatch_transfer(db, transfer_id, user_id=current_user.id)
    return InterBranchTransferResponse.model_validate(transfer)


@router.post("/transfers/{transfer_id}/receive", response_model=InterBranchTransferResponse)
async def receive_transfer(
    transfer_id: str,
    current_user: User = Depends(require_permission("inventory.transfer")),
    db: AsyncSession = Depends(get_db),
):
    transfer = await MultiBranchService.receive_transfer(db, transfer_id, user_id=current_user.id)
    return InterBranchTransferResponse.model_validate(transfer)


@router.get("/transfers", response_model=List[InterBranchTransferResponse])
async def list_transfers(
    org_id: str,
    current_user: User = Depends(require_permission("inventory.transfer")),
    db: AsyncSession = Depends(get_db),
):
    transfers = await MultiBranchService.list_transfers(db, org_id)
    return [InterBranchTransferResponse.model_validate(t) for t in transfers]


@router.get("/analytics/comparison", response_model=HqComparisonResponse)
async def get_hq_comparison(
    org_id: str,
    current_user: User = Depends(require_permission("reports.view")),
    db: AsyncSession = Depends(get_db),
):
    comparison = await MultiBranchService.get_hq_comparison(db, org_id)
    return comparison
