from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Customer(Base):
    __tablename__ = "customers"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    phone = Column(String(30), nullable=False, index=True)
    email = Column(String(255), nullable=True, index=True)
    dietary_preferences = Column(String(255), nullable=True)  # E.g. "Vegetarian, Nut Allergy"
    total_visits = Column(Integer, default=0, nullable=False)
    total_spent = Column(Float, default=0.0, nullable=False)
    average_check_size = Column(Float, default=0.0, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    loyalty_account = relationship("LoyaltyAccount", back_populates="customer", uselist=False, cascade="all, delete-orphan")
    reservations = relationship("Reservation", back_populates="customer", cascade="all, delete-orphan")


class LoyaltyAccount(Base):
    __tablename__ = "loyalty_accounts"

    customer_id = Column(String(36), ForeignKey("customers.id", ondelete="CASCADE"), nullable=False, unique=True, index=True)
    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    tier = Column(String(20), default="SILVER", nullable=False)  # SILVER, GOLD, PLATINUM
    total_points_earned = Column(Integer, default=0, nullable=False)
    current_points_balance = Column(Integer, default=0, nullable=False)
    total_points_redeemed = Column(Integer, default=0, nullable=False)

    customer = relationship("Customer", back_populates="loyalty_account")
    transactions = relationship("LoyaltyTransaction", back_populates="account", cascade="all, delete-orphan")


class LoyaltyTransaction(Base):
    __tablename__ = "loyalty_transactions"

    loyalty_account_id = Column(String(36), ForeignKey("loyalty_accounts.id", ondelete="CASCADE"), nullable=False, index=True)
    transaction_type = Column(String(20), nullable=False)  # EARN, REDEEM, EXPIRE, BONUS
    points = Column(Integer, nullable=False)  # +/- points
    balance_after = Column(Integer, nullable=False)
    reference_type = Column(String(50), nullable=True)  # ORDER
    reference_id = Column(String(50), nullable=True)
    notes = Column(String(255), nullable=True)

    account = relationship("LoyaltyAccount", back_populates="transactions")


class Reservation(Base):
    __tablename__ = "reservations"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    customer_id = Column(String(36), ForeignKey("customers.id", ondelete="SET NULL"), nullable=True, index=True)
    table_id = Column(String(36), ForeignKey("dining_tables.id", ondelete="SET NULL"), nullable=True, index=True)
    guest_name = Column(String(150), nullable=False)
    guest_phone = Column(String(30), nullable=False)
    party_size = Column(Integer, default=2, nullable=False)
    reservation_time = Column(DateTime(timezone=True), nullable=False, index=True)
    duration_minutes = Column(Integer, default=90, nullable=False)
    special_requests = Column(Text, nullable=True)
    status = Column(String(30), default="CONFIRMED", nullable=False, index=True)  # CONFIRMED, SEATED, CANCELLED, NO_SHOW

    customer = relationship("Customer", back_populates="reservations")
