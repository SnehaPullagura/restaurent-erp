from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class KitchenStation(Base):
    __tablename__ = "kitchen_stations"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)  # Grill, Curry, Pizza, Bar, Fryer
    code = Column(String(30), nullable=False)
    description = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    tickets = relationship("KotTicket", back_populates="station", cascade="all, delete-orphan")


class KotTicket(Base):
    __tablename__ = "kot_tickets"

    order_id = Column(String(36), ForeignKey("orders.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    station_id = Column(String(36), ForeignKey("kitchen_stations.id", ondelete="SET NULL"), nullable=True, index=True)
    
    kot_number = Column(String(50), nullable=False, index=True)  # E.g. KOT-1042
    table_name = Column(String(50), nullable=True)
    server_name = Column(String(100), nullable=True)
    priority = Column(String(20), default="NORMAL", nullable=False)  # NORMAL, HIGH, RUSH
    status = Column(String(30), default="NEW", nullable=False, index=True)  # NEW, ACCEPTED, PREPARING, READY, SERVED, CANCELLED
    target_prep_time_minutes = Column(Integer, default=15, nullable=False)
    
    started_at = Column(DateTime(timezone=True), nullable=True)
    ready_at = Column(DateTime(timezone=True), nullable=True)
    served_at = Column(DateTime(timezone=True), nullable=True)

    station = relationship("KitchenStation", back_populates="tickets")
    items = relationship("KotItem", back_populates="ticket", cascade="all, delete-orphan")


class KotItem(Base):
    __tablename__ = "kot_items"

    kot_ticket_id = Column(String(36), ForeignKey("kot_tickets.id", ondelete="CASCADE"), nullable=False, index=True)
    order_item_id = Column(String(36), ForeignKey("order_items.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(150), nullable=False)
    quantity = Column(Integer, default=1, nullable=False)
    modifiers_text = Column(String(255), nullable=True)
    special_instructions = Column(Text, nullable=True)
    status = Column(String(30), default="PENDING", nullable=False)  # PENDING, PREPARING, READY

    ticket = relationship("KotTicket", back_populates="items")
