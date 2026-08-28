from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class OrderItemModifierCreate(BaseModel):
    modifier_id: Optional[str] = None
    name: str
    unit_price: float = 0.0
    quantity: int = 1


class OrderItemCreate(BaseModel):
    menu_item_id: str
    variant_id: Optional[str] = None
    name: str
    unit_price: float
    quantity: int = 1
    course_sequence: int = 1
    special_instructions: Optional[str] = None
    modifiers: List[OrderItemModifierCreate] = []


class OrderCreate(BaseModel):
    organization_id: str
    branch_id: str
    table_id: Optional[str] = None
    customer_id: Optional[str] = None
    waiter_id: Optional[str] = None
    service_type: str = "DINE_IN"  # DINE_IN, TAKEAWAY, DELIVERY, QUICK_SALE
    guest_count: int = 1
    notes: Optional[str] = None
    items: List[OrderItemCreate] = []


class OrderItemModifierResponse(BaseModel):
    id: str
    name: str
    unit_price: float
    quantity: int
    total_price: float

    class Config:
        from_attributes = True


class OrderItemResponse(BaseModel):
    id: str
    menu_item_id: str
    variant_id: Optional[str] = None
    name: str
    unit_price: float
    quantity: int
    subtotal: float
    discount_amount: float
    tax_rate_percentage: float
    tax_amount: float
    total_amount: float
    course_sequence: int
    special_instructions: Optional[str] = None
    status: str
    modifiers: List[OrderItemModifierResponse] = []

    class Config:
        from_attributes = True


class OrderTimelineResponse(BaseModel):
    id: str
    status: str
    triggered_by_id: Optional[str] = None
    notes: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: str
    organization_id: str
    branch_id: str
    table_id: Optional[str] = None
    customer_id: Optional[str] = None
    waiter_id: Optional[str] = None
    order_number: str
    service_type: str
    status: str
    guest_count: int
    subtotal_amount: float
    discount_amount: float
    tax_amount: float
    service_charge_amount: float
    packaging_charge_amount: float
    total_payable: float
    notes: Optional[str] = None
    items: List[OrderItemResponse] = []
    timeline: List[OrderTimelineResponse] = []
    created_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ApplyDiscountRequest(BaseModel):
    discount_amount: float
    discount_reason: Optional[str] = None
