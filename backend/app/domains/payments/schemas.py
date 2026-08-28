from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class PaymentTransactionCreate(BaseModel):
    method: str  # CASH, CARD, UPI, WALLET, ONLINE
    amount: float
    transaction_reference: Optional[str] = None


class SettleOrderPaymentRequest(BaseModel):
    order_id: str
    branch_id: str
    transactions: List[PaymentTransactionCreate]
    tip_amount: float = 0.0


class PaymentTransactionResponse(BaseModel):
    id: str
    method: str
    amount: float
    currency: str
    transaction_reference: Optional[str] = None
    is_success: bool
    created_at: datetime

    class Config:
        from_attributes = True


class PaymentResponse(BaseModel):
    id: str
    order_id: str
    branch_id: str
    total_amount: float
    tip_amount: float
    status: str
    transactions: List[PaymentTransactionResponse] = []
    settled_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True
