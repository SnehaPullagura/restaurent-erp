from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Order(Base):
    __tablename__ = "orders"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    table_id = Column(String(36), ForeignKey("dining_tables.id", ondelete="SET NULL"), nullable=True, index=True)
    customer_id = Column(String(36), ForeignKey("customers.id", ondelete="SET NULL"), nullable=True, index=True)
    waiter_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    cashier_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    
    order_number = Column(String(50), unique=True, nullable=False, index=True)  # E.g. ORD-2026-00101
    service_type = Column(String(30), default="DINE_IN", nullable=False, index=True)  # DINE_IN, TAKEAWAY, DELIVERY, QUICK_SALE
    status = Column(String(30), default="DRAFT", nullable=False, index=True)  # DRAFT, CONFIRMED, PREPARING, READY, SERVED, COMPLETED, CANCELLED, REFUNDED
    
    guest_count = Column(Integer, default=1, nullable=False)
    subtotal_amount = Column(Float, default=0.0, nullable=False)
    discount_amount = Column(Float, default=0.0, nullable=False)
    discount_reason = Column(String(255), nullable=True)
    tax_amount = Column(Float, default=0.0, nullable=False)
    service_charge_amount = Column(Float, default=0.0, nullable=False)
    packaging_charge_amount = Column(Float, default=0.0, nullable=False)
    total_payable = Column(Float, default=0.0, nullable=False)
    notes = Column(Text, nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)

    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan", lazy="selectin")
    timeline = relationship("OrderTimeline", back_populates="order", cascade="all, delete-orphan", lazy="selectin")
    payments = relationship("Payment", back_populates="order", cascade="all, delete-orphan", lazy="selectin")
    invoices = relationship("Invoice", back_populates="order", cascade="all, delete-orphan", lazy="selectin")


class OrderItem(Base):
    __tablename__ = "order_items"

    order_id = Column(String(36), ForeignKey("orders.id", ondelete="CASCADE"), nullable=False, index=True)
    menu_item_id = Column(String(36), ForeignKey("menu_items.id", ondelete="RESTRICT"), nullable=False, index=True)
    variant_id = Column(String(36), ForeignKey("menu_item_variants.id", ondelete="SET NULL"), nullable=True)
    name = Column(String(150), nullable=False)
    unit_price = Column(Float, nullable=False)
    quantity = Column(Integer, default=1, nullable=False)
    subtotal = Column(Float, nullable=False)
    discount_amount = Column(Float, default=0.0, nullable=False)
    tax_rate_percentage = Column(Float, default=5.0, nullable=False)
    tax_amount = Column(Float, default=0.0, nullable=False)
    total_amount = Column(Float, nullable=False)
    course_sequence = Column(Integer, default=1, nullable=False)  # 1: Starter, 2: Main, 3: Dessert
    special_instructions = Column(Text, nullable=True)
    status = Column(String(30), default="PENDING", nullable=False)  # PENDING, KITCHEN_SENT, PREPARING, READY, SERVED, CANCELLED

    order = relationship("Order", back_populates="items", lazy="selectin")
    modifiers = relationship("OrderItemModifier", back_populates="order_item", cascade="all, delete-orphan", lazy="selectin")


class OrderItemModifier(Base):
    __tablename__ = "order_item_modifiers"

    order_item_id = Column(String(36), ForeignKey("order_items.id", ondelete="CASCADE"), nullable=False, index=True)
    modifier_id = Column(String(36), ForeignKey("modifiers.id", ondelete="SET NULL"), nullable=True)
    name = Column(String(100), nullable=False)
    unit_price = Column(Float, default=0.0, nullable=False)
    quantity = Column(Integer, default=1, nullable=False)
    total_price = Column(Float, default=0.0, nullable=False)

    order_item = relationship("OrderItem", back_populates="modifiers", lazy="selectin")


class OrderTimeline(Base):
    __tablename__ = "order_timelines"

    order_id = Column(String(36), ForeignKey("orders.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(String(30), nullable=False)
    triggered_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    notes = Column(String(255), nullable=True)

    order = relationship("Order", back_populates="timeline", lazy="selectin")
