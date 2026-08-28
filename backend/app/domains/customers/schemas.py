from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr


# Loyalty
class LoyaltyTransactionResponse(BaseModel):
    id: str
    transaction_type: str
    points: int
    balance_after: int
    reference_type: Optional[str] = None
    reference_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class LoyaltyAccountResponse(BaseModel):
    id: str
    tier: str
    total_points_earned: int
    current_points_balance: int
    total_points_redeemed: int

    class Config:
        from_attributes = True


# Customer
class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    phone: str
    email: Optional[EmailStr] = None
    dietary_preferences: Optional[str] = None
    is_active: bool = True


class CustomerCreate(CustomerBase):
    organization_id: str


class CustomerResponse(CustomerBase):
    id: str
    organization_id: str
    total_visits: int
    total_spent: float
    average_check_size: float
    loyalty_account: Optional[LoyaltyAccountResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Reservation
class ReservationBase(BaseModel):
    guest_name: str
    guest_phone: str
    party_size: int = 2
    reservation_time: datetime
    duration_minutes: int = 90
    special_requests: Optional[str] = None
    table_id: Optional[str] = None
    status: str = "CONFIRMED"


class ReservationCreate(ReservationBase):
    branch_id: str
    customer_id: Optional[str] = None


class ReservationResponse(ReservationBase):
    id: str
    branch_id: str
    customer_id: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
