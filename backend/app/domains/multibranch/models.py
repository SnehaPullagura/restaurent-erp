from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base


class InterBranchTransfer(Base):
    __tablename__ = "inter_branch_transfers"

    organization_id = Column(String(36), ForeignKey("organizations.id", ondelete="CASCADE"), nullable=False, index=True)
    source_branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    destination_branch_id = Column(String(36), ForeignKey("branches.id", ondelete="CASCADE"), nullable=False, index=True)
    source_warehouse_id = Column(String(36), ForeignKey("warehouses.id", ondelete="RESTRICT"), nullable=False)
    destination_warehouse_id = Column(String(36), ForeignKey("warehouses.id", ondelete="RESTRICT"), nullable=False)
    ingredient_id = Column(String(36), ForeignKey("ingredients.id", ondelete="RESTRICT"), nullable=False, index=True)
    
    transfer_number = Column(String(50), unique=True, nullable=False, index=True)
    quantity = Column(Float, nullable=False)
    unit = Column(String(20), nullable=False)
    status = Column(String(30), default="INITIATED", nullable=False, index=True)  # INITIATED, IN_TRANSIT, RECEIVED, CANCELLED
    
    dispatched_at = Column(DateTime(timezone=True), nullable=True)
    received_at = Column(DateTime(timezone=True), nullable=True)
    dispatched_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    received_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    notes = Column(Text, nullable=True)

    ingredient = relationship("app.domains.recipes.models.Ingredient", lazy="selectin")
