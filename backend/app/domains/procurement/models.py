from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(150), nullable=False, index=True)
    code = Column(String(50), nullable=False, index=True)
    contact_person = Column(String(100), nullable=True)
    phone = Column(String(30), nullable=True)
    email = Column(String(255), nullable=True)
    tax_identifier = Column(String(50), nullable=True)
    payment_terms_days = Column(Integer, default=30, nullable=False)
    rating = Column(Float, default=4.5, nullable=False)  # 1.0 - 5.0
    is_active = Column(Boolean, default=True, nullable=False)

    purchase_orders = relationship("PurchaseOrder", back_populates="supplier")


class PurchaseRequest(Base):
    __tablename__ = "purchase_requests"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    requester_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    approver_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    request_number = Column(String(50), unique=True, nullable=False, index=True)
    status = Column(String(30), default="PENDING_APPROVAL", nullable=False, index=True)  # DRAFT, PENDING_APPROVAL, APPROVED, REJECTED
    total_estimated_amount = Column(Float, default=0.0, nullable=False)
    priority = Column(String(20), default="NORMAL", nullable=False)
    notes = Column(Text, nullable=True)


class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    supplier_id = Column(String(36), ForeignKey("suppliers.id", ondelete="RESTRICT"), nullable=False, index=True)
    purchase_request_id = Column(String(36), ForeignKey("purchase_requests.id", ondelete="SET NULL"), nullable=True)
    po_number = Column(String(50), unique=True, nullable=False, index=True)
    status = Column(String(30), default="ISSUED", nullable=False, index=True)  # ISSUED, PARTIALLY_RECEIVED, COMPLETED, CANCELLED
    expected_delivery_date = Column(DateTime(timezone=True), nullable=True)
    subtotal_amount = Column(Float, default=0.0, nullable=False)
    tax_amount = Column(Float, default=0.0, nullable=False)
    total_amount = Column(Float, default=0.0, nullable=False)
    notes = Column(Text, nullable=True)

    supplier = relationship("Supplier", back_populates="purchase_orders")
    items = relationship("PurchaseOrderItem", back_populates="purchase_order", cascade="all, delete-orphan")
    goods_receipts = relationship("GoodsReceiptNote", back_populates="purchase_order", cascade="all, delete-orphan")


class PurchaseOrderItem(Base):
    __tablename__ = "purchase_order_items"

    purchase_order_id = Column(String(36), ForeignKey("purchase_orders.id", ondelete="CASCADE"), nullable=False, index=True)
    ingredient_id = Column(String(36), ForeignKey("ingredients.id", ondelete="RESTRICT"), nullable=False, index=True)
    quantity = Column(Float, nullable=False)
    unit = Column(String(20), nullable=False)
    unit_price = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    received_quantity = Column(Float, default=0.0, nullable=False)

    purchase_order = relationship("PurchaseOrder", back_populates="items")
    ingredient = relationship("app.domains.recipes.models.Ingredient", lazy="selectin")


class GoodsReceiptNote(Base):
    __tablename__ = "goods_receipt_notes"

    purchase_order_id = Column(String(36), ForeignKey("purchase_orders.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    warehouse_id = Column(String(36), ForeignKey("warehouses.id", ondelete="CASCADE"), nullable=False, index=True)
    grn_number = Column(String(50), unique=True, nullable=False, index=True)
    received_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    received_date = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    total_received_value = Column(Float, default=0.0, nullable=False)
    supplier_invoice_number = Column(String(100), nullable=True)
    status = Column(String(30), default="VERIFIED", nullable=False)

    purchase_order = relationship("PurchaseOrder", back_populates="goods_receipts")
