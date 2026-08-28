from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


# Account
class AccountBase(BaseModel):
    code: str
    name: str
    account_type: str  # ASSET, LIABILITY, EQUITY, REVENUE, EXPENSE
    current_balance: float = 0.0
    is_active: bool = True


class AccountCreate(AccountBase):
    organization_id: str


class AccountResponse(AccountBase):
    id: str
    organization_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Journal Line
class JournalLineCreate(BaseModel):
    account_id: str
    entry_type: str  # DEBIT, CREDIT
    amount: float
    description: Optional[str] = None


class JournalLineResponse(BaseModel):
    id: str
    account_id: str
    entry_type: str
    amount: float
    description: Optional[str] = None
    account: Optional[AccountResponse] = None

    class Config:
        from_attributes = True


# Journal Entry
class JournalEntryCreate(BaseModel):
    organization_id: str
    branch_id: str
    description: str
    reference_type: Optional[str] = "MANUAL"
    reference_id: Optional[str] = None
    lines: List[JournalLineCreate] = []


class JournalEntryResponse(BaseModel):
    id: str
    organization_id: str
    branch_id: str
    entry_number: str
    entry_date: datetime
    description: str
    reference_type: Optional[str] = None
    reference_id: Optional[str] = None
    total_amount: float
    is_posted: bool
    lines: List[JournalLineResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Profit & Loss Statement
class ProfitAndLossStatement(BaseModel):
    organization_id: str
    branch_id: str
    total_revenue: float
    cost_of_goods_sold: float
    gross_profit: float
    gross_margin_percentage: float
    labor_payroll_expenses: float
    operational_expenses: float
    net_operating_profit: float
    net_profit_percentage: float


# Expense
class ExpenseClaimCreate(BaseModel):
    branch_id: str
    category: str
    amount: float
    description: Optional[str] = None
    paid_by_employee_id: Optional[str] = None


class ExpenseClaimResponse(BaseModel):
    id: str
    branch_id: str
    category: str
    amount: float
    description: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
