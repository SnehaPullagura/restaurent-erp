from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class Floor(Base):
    __tablename__ = "floors"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    level_number = Column(Integer, default=1, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    sections = relationship("Section", back_populates="floor", cascade="all, delete-orphan", lazy="selectin")


class Section(Base):
    __tablename__ = "sections"

    floor_id = Column(String(36), ForeignKey("floors.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    is_outdoor = Column(Boolean, default=False, nullable=False)
    is_smoking = Column(Boolean, default=False, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)

    floor = relationship("Floor", back_populates="sections", lazy="selectin")
    tables = relationship("DiningTable", back_populates="section", cascade="all, delete-orphan", lazy="selectin")


class DiningTable(Base):
    __tablename__ = "dining_tables"

    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    section_id = Column(String(36), ForeignKey("sections.id", ondelete="CASCADE"), nullable=False, index=True)
    table_number = Column(String(50), nullable=False, index=True)
    capacity = Column(Integer, default=4, nullable=False)
    min_capacity = Column(Integer, default=1, nullable=False)
    shape = Column(String(20), default="RECTANGLE", nullable=False)  # RECTANGLE, ROUND, SQUARE
    position_x = Column(Float, default=0.0, nullable=False)
    position_y = Column(Float, default=0.0, nullable=False)
    status = Column(String(30), default="AVAILABLE", nullable=False, index=True)  # AVAILABLE, OCCUPIED, RESERVED, CLEANING, OUT_OF_SERVICE
    qr_code_url = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    section = relationship("Section", back_populates="tables", lazy="selectin")
    sessions = relationship("TableSession", back_populates="dining_table", cascade="all, delete-orphan", lazy="selectin")


class TableSession(Base):
    __tablename__ = "table_sessions"

    dining_table_id = Column(String(36), ForeignKey("dining_tables.id", ondelete="CASCADE"), nullable=False, index=True)
    branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    guest_count = Column(Integer, default=2, nullable=False)
    waiter_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    started_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    closed_at = Column(DateTime(timezone=True), nullable=True)
    status = Column(String(20), default="ACTIVE", nullable=False, index=True)  # ACTIVE, CLOSED

    dining_table = relationship("DiningTable", back_populates="sessions", lazy="selectin")
