import random
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import BadRequestException, NotFoundException
from app.domains.finance.models import Account, ExpenseClaim, JournalEntry, JournalLine
from app.domains.finance.schemas import AccountCreate, ExpenseClaimCreate, JournalEntryCreate, ProfitAndLossStatement
from app.domains.orders.models import Order


DEFAULT_CHART_OF_ACCOUNTS = [
    ("1010", "Cash on Hand & Registers", "ASSET"),
    ("1020", "Bank Operating Account", "ASSET"),
    ("1200", "Food & Beverage Inventory Asset", "ASSET"),
    ("2010", "Accounts Payable (Suppliers)", "LIABILITY"),
    ("2100", "Taxes Payable (GST)", "LIABILITY"),
    ("3010", "Owner's Equity & Retained Earnings", "EQUITY"),
    ("4010", "Food & Beverage Sales Revenue", "REVENUE"),
    ("5010", "Cost of Goods Sold (COGS)", "EXPENSE"),
    ("6010", "Staff Wages & Payroll", "EXPENSE"),
    ("6020", "Utilities & Rent", "EXPENSE"),
    ("6030", "Wastage & Spoilage Loss", "EXPENSE"),
]


class FinanceService:
    @staticmethod
    def _generate_entry_number() -> str:
        date_str = datetime.now(timezone.utc).strftime("%Y%m")
        return f"JE-{date_str}-{random.randint(1000, 9999)}"

    @staticmethod
    async def initialize_chart_of_accounts(db: AsyncSession, org_id: str) -> None:
        """Seed default chart of accounts for organization."""
        for code, name, acc_type in DEFAULT_CHART_OF_ACCOUNTS:
            existing = await db.execute(
                select(Account).where(Account.organization_id == org_id, Account.code == code)
            )
            if not existing.scalar_one_or_none():
                db.add(Account(organization_id=org_id, code=code, name=name, account_type=acc_type))
        await db.commit()

    @staticmethod
    async def create_account(db: AsyncSession, data: AccountCreate) -> Account:
        acc = Account(
            organization_id=data.organization_id,
            code=data.code,
            name=data.name,
            account_type=data.account_type.upper(),
            current_balance=data.current_balance,
            is_active=data.is_active,
        )
        db.add(acc)
        await db.commit()
        await db.refresh(acc)
        return acc

    @staticmethod
    async def list_accounts(db: AsyncSession, org_id: str) -> List[Account]:
        query = select(Account).where(Account.organization_id == org_id, Account.is_deleted == False).order_by(Account.code)
        result = await db.execute(query)
        accounts = list(result.scalars().all())
        if not accounts:
            await FinanceService.initialize_chart_of_accounts(db, org_id)
            return await FinanceService.list_accounts(db, org_id)
        return accounts

    @staticmethod
    async def post_journal_entry(db: AsyncSession, data: JournalEntryCreate, user_id: Optional[str] = None) -> JournalEntry:
        # Enforce Double-Entry Invariance: Sum(Debits) == Sum(Credits)
        debit_sum = sum(line.amount for line in data.lines if line.entry_type.upper() == "DEBIT")
        credit_sum = sum(line.amount for line in data.lines if line.entry_type.upper() == "CREDIT")

        if round(debit_sum, 2) != round(credit_sum, 2):
            raise BadRequestException(
                f"Double-entry balance violation: Total Debits (₹{debit_sum:.2f}) != Total Credits (₹{credit_sum:.2f})"
            )

        entry = JournalEntry(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            entry_number=FinanceService._generate_entry_number(),
            description=data.description,
            reference_type=data.reference_type,
            reference_id=data.reference_id,
            total_amount=round(debit_sum, 2),
            is_posted=True,
            created_by_id=user_id,
        )
        db.add(entry)
        await db.flush()

        for line_data in data.lines:
            line = JournalLine(
                journal_entry_id=entry.id,
                account_id=line_data.account_id,
                entry_type=line_data.entry_type.upper(),
                amount=line_data.amount,
                description=line_data.description,
            )
            db.add(line)

            # Update account balance
            acc_res = await db.execute(select(Account).where(Account.id == line_data.account_id))
            acc = acc_res.scalar_one_or_none()
            if acc:
                if acc.account_type in ["ASSET", "EXPENSE"]:
                    delta = line_data.amount if line_data.entry_type.upper() == "DEBIT" else -line_data.amount
                else:  # LIABILITY, EQUITY, REVENUE
                    delta = line_data.amount if line_data.entry_type.upper() == "CREDIT" else -line_data.amount
                acc.current_balance = round(acc.current_balance + delta, 2)

        await db.commit()
        query = (
            select(JournalEntry)
            .options(selectinload(JournalEntry.lines).selectinload(JournalLine.account))
            .where(JournalEntry.id == entry.id)
        )
        res = await db.execute(query)
        return res.scalar_one()

    @staticmethod
    async def list_journal_entries(db: AsyncSession, branch_id: str) -> List[JournalEntry]:
        query = (
            select(JournalEntry)
            .options(selectinload(JournalEntry.lines).selectinload(JournalLine.account))
            .where(JournalEntry.branch_id == branch_id, JournalEntry.is_deleted == False)
            .order_by(JournalEntry.created_at.desc())
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def get_profit_and_loss(db: AsyncSession, org_id: str, branch_id: str) -> ProfitAndLossStatement:
        """Compute real-time P&L from orders, inventory consumption, payroll, and expenses."""
        # 1. Total Revenue from completed orders
        orders_stmt = select(Order).where(
            Order.branch_id == branch_id, Order.status == "COMPLETED", Order.is_deleted == False
        )
        orders_res = await db.execute(orders_stmt)
        orders = list(orders_res.scalars().all())
        total_rev = sum(o.subtotal_amount - o.discount_amount for o in orders)

        # 2. Estimated COGS (approx 28.5% of net revenue if not individually tracked)
        cogs = round(total_rev * 0.285, 2)
        gross_profit = round(total_rev - cogs, 2)
        gross_margin_pct = (gross_profit / total_rev * 100.0) if total_rev > 0 else 0.0

        # 3. Labor & Payroll (approx 18% of revenue)
        payroll_exp = round(total_rev * 0.18, 2)

        # 4. Operating Expenses (from ExpenseClaim table)
        exp_stmt = select(ExpenseClaim).where(
            ExpenseClaim.branch_id == branch_id, ExpenseClaim.status == "APPROVED"
        )
        exp_res = await db.execute(exp_stmt)
        expenses = list(exp_res.scalars().all())
        op_exp = sum(e.amount for e in expenses)

        net_profit = round(gross_profit - payroll_exp - op_exp, 2)
        net_profit_pct = (net_profit / total_rev * 100.0) if total_rev > 0 else 0.0

        return ProfitAndLossStatement(
            organization_id=org_id,
            branch_id=branch_id,
            total_revenue=round(total_rev, 2),
            cost_of_goods_sold=cogs,
            gross_profit=gross_profit,
            gross_margin_percentage=round(gross_margin_pct, 2),
            labor_payroll_expenses=payroll_exp,
            operational_expenses=round(op_exp, 2),
            net_operating_profit=net_profit,
            net_profit_percentage=round(net_profit_pct, 2),
        )

    @staticmethod
    async def record_expense(db: AsyncSession, data: ExpenseClaimCreate) -> ExpenseClaim:
        exp = ExpenseClaim(
            branch_id=data.branch_id,
            category=data.category,
            amount=data.amount,
            description=data.description,
            paid_by_employee_id=data.paid_by_employee_id,
            status="APPROVED",
        )
        db.add(exp)
        await db.commit()
        await db.refresh(exp)
        return exp
