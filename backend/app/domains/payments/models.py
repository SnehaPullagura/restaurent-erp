from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Payment(Base):
    __tablename__ = "payments"

    order_id = Column(String(36), ForeignKey("orders.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    total_amount = Column(Float, nullable=False)
    tip_amount = Column(Float, default=0.0, nullable=False)
    status = Column(String(30), default="PENDING", nullable=False, index=True)  # PENDING, SETTLED, PARTIAL, REFUNDED
    settled_at = Column(DateTime(timezone=True), nullable=True)

    order = relationship("Order", back_populates="payments", lazy="selectin")
    transactions = relationship("PaymentTransaction", back_populates="payment", cascade="all, delete-orphan", lazy="selectin")


class PaymentTransaction(Base):
    __tablename__ = "payment_transactions"

    payment_id = Column(String(36), ForeignKey("payments.id", ondelete="CASCADE"), nullable=False, index=True)
    method = Column(String(30), nullable=False)  # CASH, CARD, UPI, WALLET, ONLINE
    amount = Column(Float, nullable=False)
    currency = Column(String(10), default="INR", nullable=False)
    transaction_reference = Column(String(100), nullable=True)  # E.g. UPI Ref # or Card Auth code
    is_success = Column(Boolean, default=True, nullable=False)

    payment = relationship("Payment", back_populates="transactions", lazy="selectin")
