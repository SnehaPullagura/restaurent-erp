from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Account(Base):
    __tablename__ = "accounts"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    code = Column(String(50), nullable=False, index=True)  # 1010, 4010, 5010
    name = Column(String(150), nullable=False)
    account_type = Column(String(30), nullable=False, index=True)  # ASSET, LIABILITY, EQUITY, REVENUE, EXPENSE
    current_balance = Column(Float, default=0.0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    journal_lines = relationship("JournalLine", back_populates="account")


class JournalEntry(Base):
    __tablename__ = "journal_entries"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    entry_number = Column(String(50), unique=True, nullable=False, index=True)  # JE-2026-0001
    entry_date = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    description = Column(String(255), nullable=False)
    reference_type = Column(String(50), nullable=True)  # SALES_SETTLEMENT, GRN_INVENTORY, PAYROLL_RUN, MANUAL
    reference_id = Column(String(50), nullable=True, index=True)
    total_amount = Column(Float, nullable=False)
    is_posted = Column(Boolean, default=True, nullable=False)
    created_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    lines = relationship("JournalLine", back_populates="journal_entry", cascade="all, delete-orphan")


class JournalLine(Base):
    __tablename__ = "journal_lines"

    journal_entry_id = Column(String(36), ForeignKey("journal_entries.id", ondelete="CASCADE"), nullable=False, index=True)
    account_id = Column(String(36), ForeignKey("accounts.id", ondelete="RESTRICT"), nullable=False, index=True)
    entry_type = Column(String(10), nullable=False)  # DEBIT, CREDIT
    amount = Column(Float, nullable=False)
    description = Column(String(255), nullable=True)

    journal_entry = relationship("JournalEntry", back_populates="lines")
    account = relationship("Account", back_populates="journal_lines", lazy="selectin")


class ExpenseClaim(Base):
    __tablename__ = "expense_claims"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    category = Column(String(100), nullable=False)  # Kitchen Supplies, Cleaning, Utilities, Repairs
    amount = Column(Float, nullable=False)
    description = Column(Text, nullable=True)
    receipt_url = Column(String(255), nullable=True)
    status = Column(String(30), default="APPROVED", nullable=False)  # PENDING_APPROVAL, APPROVED, REIMBURSED
    paid_by_employee_id = Column(String(36), ForeignKey("employees.id", ondelete="SET NULL"), nullable=True)
