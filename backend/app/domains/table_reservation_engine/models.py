"""
Table Reservation & Guest Seating - Database Models
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, Numeric, String, Text, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base


class TableReservationEngineEntity(Base):
    __tablename__ = "table_reservation_engine_entities"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=True, index=True)
    
    code = Column(String(64), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), default="GENERAL", nullable=False, index=True)
    status = Column(String(50), default="ACTIVE", nullable=False, index=True)
    
    base_value = Column(Float, default=0.0, nullable=False)
    rate_factor = Column(Float, default=1.0, nullable=False)
    variance_threshold = Column(Float, default=5.0, nullable=False)
    
    configuration_json = Column(JSON, default=dict, nullable=False)
    metadata_json = Column(JSON, default=dict, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    version = Column(Integer, default=1, nullable=False)

    records = relationship("TableReservationEngineRecord", back_populates="entity", cascade="all, delete-orphan", lazy="selectin")
    logs = relationship("TableReservationEngineAuditLog", back_populates="entity", cascade="all, delete-orphan", lazy="selectin")


class TableReservationEngineRecord(Base):
    __tablename__ = "table_reservation_engine_records"

    entity_id = Column(String(36), ForeignKey("table_reservation_engine_entities.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    
    transaction_reference = Column(String(100), nullable=True, index=True)
    sequence_number = Column(Integer, default=1, nullable=False)
    action_type = Column(String(50), nullable=False)
    
    quantity = Column(Float, default=0.0, nullable=False)
    unit_price = Column(Float, default=0.0, nullable=False)
    total_amount = Column(Float, default=0.0, nullable=False)
    tax_amount = Column(Float, default=0.0, nullable=False)
    net_amount = Column(Float, default=0.0, nullable=False)
    
    notes = Column(Text, nullable=True)
    performed_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    performed_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    entity = relationship("TableReservationEngineEntity", back_populates="records", lazy="selectin")


class TableReservationEngineAuditLog(Base):
    __tablename__ = "table_reservation_engine_audit_logs"

    entity_id = Column(String(36), ForeignKey("table_reservation_engine_entities.id", ondelete="CASCADE"), nullable=False, index=True)
    event_name = Column(String(100), nullable=False)
    previous_state = Column(JSON, default=dict, nullable=False)
    new_state = Column(JSON, default=dict, nullable=False)
    checksum_hash = Column(String(64), nullable=True)
    ip_address = Column(String(45), nullable=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    entity = relationship("TableReservationEngineEntity", back_populates="logs", lazy="selectin")
