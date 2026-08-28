from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr
from app.domains.recipes.schemas import IngredientResponse


# Supplier
class SupplierBase(BaseModel):
    name: str
    code: str
    contact_person: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    tax_identifier: Optional[str] = None
    payment_terms_days: int = 30
    rating: float = 4.5
    is_active: bool = True


class SupplierCreate(SupplierBase):
    organization_id: str


class SupplierResponse(SupplierBase):
    id: str
    organization_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# Purchase Order Item
class PoItemCreate(BaseModel):
    ingredient_id: str
    quantity: float
    unit: str
    unit_price: float


class PoItemResponse(BaseModel):
    id: str
    ingredient_id: str
    quantity: float
    unit: str
    unit_price: float
    total_amount: float
    received_quantity: float
    ingredient: Optional[IngredientResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Purchase Order
class PurchaseOrderCreate(BaseModel):
    organization_id: str
    branch_id: str
    supplier_id: str
    purchase_request_id: Optional[str] = None
    notes: Optional[str] = None
    items: List[PoItemCreate] = []


class PurchaseOrderResponse(BaseModel):
    id: str
    organization_id: str
    branch_id: str
    supplier_id: str
    po_number: str
    status: str
    subtotal_amount: float
    tax_amount: float
    total_amount: float
    notes: Optional[str] = None
    items: List[PoItemResponse] = []
    supplier: Optional[SupplierResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Goods Receipt Note
class GrnCreate(BaseModel):
    purchase_order_id: str
    branch_id: str
    warehouse_id: str
    supplier_invoice_number: Optional[str] = None


class GrnResponse(BaseModel):
    id: str
    purchase_order_id: str
    branch_id: str
    warehouse_id: str
    grn_number: str
    total_received_value: float
    supplier_invoice_number: Optional[str] = None
    status: str
    received_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True
