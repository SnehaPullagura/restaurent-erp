from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class KitchenStationBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    is_active: bool = True


class KitchenStationCreate(KitchenStationBase):
    branch_id: str


class KitchenStationResponse(KitchenStationBase):
    id: str
    branch_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class KotItemBase(BaseModel):
    order_item_id: str
    name: str
    quantity: int = 1
    modifiers_text: Optional[str] = None
    special_instructions: Optional[str] = None
    status: str = "PENDING"


class KotItemResponse(KotItemBase):
    id: str
    kot_ticket_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class KotTicketCreate(BaseModel):
    order_id: str
    branch_id: str
    station_id: Optional[str] = None
    table_name: Optional[str] = None
    server_name: Optional[str] = None
    priority: str = "NORMAL"
    target_prep_time_minutes: int = 15
    items: List[KotItemBase] = []


class KotTicketResponse(BaseModel):
    id: str
    order_id: str
    branch_id: str
    station_id: Optional[str] = None
    kot_number: str
    table_name: Optional[str] = None
    server_name: Optional[str] = None
    priority: str
    status: str
    target_prep_time_minutes: int
    started_at: Optional[datetime] = None
    ready_at: Optional[datetime] = None
    served_at: Optional[datetime] = None
    items: List[KotItemResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


class BumpTicketRequest(BaseModel):
    new_status: str  # PREPARING, READY, SERVED, CANCELLED
