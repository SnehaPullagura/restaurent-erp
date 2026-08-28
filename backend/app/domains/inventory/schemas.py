from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
from app.domains.recipes.schemas import IngredientResponse


# Warehouse
class WarehouseBase(BaseModel):
    name: str
    code: str
    is_primary: bool = False
    is_active: bool = True


class WarehouseCreate(WarehouseBase):
    branch_id: str


class WarehouseResponse(WarehouseBase):
    id: str
    branch_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Stock Balance
class StockBalanceResponse(BaseModel):
    id: str
    warehouse_id: str
    ingredient_id: str
    current_quantity: float
    reserved_quantity: float
    unit: str
    total_valuation_amount: float
    ingredient: Optional[IngredientResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Stock Ledger Entry
class StockLedgerEntryResponse(BaseModel):
    id: str
    warehouse_id: str
    ingredient_id: str
    movement_type: str
    quantity_change: float
    balance_after: float
    unit_cost: float
    total_cost: float
    reference_type: Optional[str] = None
    reference_id: Optional[str] = None
    notes: Optional[str] = None
    ingredient: Optional[IngredientResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Manual Adjustment Request
class StockAdjustmentRequest(BaseModel):
    warehouse_id: str
    ingredient_id: str
    adjusted_quantity: float
    unit: str
    reason: str
    notes: Optional[str] = None


# Wastage Record
class WastageRecordCreate(BaseModel):
    branch_id: str
    warehouse_id: str
    ingredient_id: str
    quantity: float
    unit: str
    reason: str  # SPOILAGE, EXPIRY, OVER_PRODUCTION, PREPARATION_WASTE, DAMAGED, COOKING_ERROR, CUSTOMER_RETURN
    investigation_notes: Optional[str] = None


class WastageRecordResponse(BaseModel):
    id: str
    branch_id: str
    warehouse_id: str
    ingredient_id: str
    quantity: float
    unit: str
    total_cost: float
    reason: str
    status: str
    investigation_notes: Optional[str] = None
    ingredient: Optional[IngredientResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True
