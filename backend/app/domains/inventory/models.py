from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Warehouse(Base):
    __tablename__ = "warehouses"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)  # E.g. Main Kitchen Pantry, Cold Storage Walk-in, Bar Store
    code = Column(String(30), nullable=False, index=True)
    is_primary = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    balances = relationship("StockBalance", back_populates="warehouse", cascade="all, delete-orphan")
    ledger_entries = relationship("StockLedgerEntry", back_populates="warehouse", cascade="all, delete-orphan")


class StockBalance(Base):
    __tablename__ = "stock_balances"

    warehouse_id = Column(String(36), ForeignKey("warehouses.id", ondelete="CASCADE"), nullable=False, index=True)
    ingredient_id = Column(String(36), ForeignKey("ingredients.id", ondelete="CASCADE"), nullable=False, index=True)
    current_quantity = Column(Float, default=0.0, nullable=False)
    reserved_quantity = Column(Float, default=0.0, nullable=False)
    unit = Column(String(20), nullable=False)
    valuation_method = Column(String(20), default="FIFO", nullable=False)
    total_valuation_amount = Column(Float, default=0.0, nullable=False)

    warehouse = relationship("Warehouse", back_populates="balances")
    ingredient = relationship("app.domains.recipes.models.Ingredient", lazy="selectin")


class StockLedgerEntry(Base):
    __tablename__ = "stock_ledger_entries"

    warehouse_id = Column(String(36), ForeignKey("warehouses.id", ondelete="CASCADE"), nullable=False, index=True)
    ingredient_id = Column(String(36), ForeignKey("ingredients.id", ondelete="CASCADE"), nullable=False, index=True)
    movement_type = Column(String(40), nullable=False, index=True)  # PURCHASE_RECEIPT, RECIPE_CONSUMPTION, WASTAGE, TRANSFER_IN, TRANSFER_OUT, PHYSICAL_ADJUSTMENT
    quantity_change = Column(Float, nullable=False)
    balance_after = Column(Float, nullable=False)
    unit_cost = Column(Float, default=0.0, nullable=False)
    total_cost = Column(Float, default=0.0, nullable=False)
    reference_type = Column(String(50), nullable=True)  # ORDER, GRN, WASTAGE_RECORD, TRANSFER
    reference_id = Column(String(50), nullable=True, index=True)
    recorded_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    notes = Column(String(255), nullable=True)

    warehouse = relationship("Warehouse", back_populates="ledger_entries")
    ingredient = relationship("app.domains.recipes.models.Ingredient", lazy="selectin")


class WastageRecord(Base):
    __tablename__ = "wastage_records"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    warehouse_id = Column(String(36), ForeignKey("warehouses.id", ondelete="CASCADE"), nullable=False, index=True)
    ingredient_id = Column(String(36), ForeignKey("ingredients.id", ondelete="CASCADE"), nullable=False, index=True)
    quantity = Column(Float, nullable=False)
    unit = Column(String(20), nullable=False)
    total_cost = Column(Float, default=0.0, nullable=False)
    reason = Column(String(50), nullable=False)  # SPOILAGE, EXPIRY, OVER_PRODUCTION, PREPARATION_WASTE, DAMAGED, COOKING_ERROR, CUSTOMER_RETURN
    reported_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    approved_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    investigation_notes = Column(Text, nullable=True)
    status = Column(String(30), default="APPROVED", nullable=False)  # PENDING_APPROVAL, APPROVED, REJECTED

    ingredient = relationship("app.domains.recipes.models.Ingredient", lazy="selectin")
