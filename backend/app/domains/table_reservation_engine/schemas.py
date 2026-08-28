"""
Table Reservation & Guest Seating - Pydantic Schemas & DTOs
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from datetime import datetime
from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field, ConfigDict


class TableReservationEngineEntityBase(BaseModel):
    name: str = Field(..., max_length=255, description="Primary human-readable label")
    code: str = Field(..., max_length=64, description="Unique domain identifier code")
    category: str = Field(default="GENERAL", max_length=100)
    description: Optional[str] = None
    base_value: float = Field(default=0.0, ge=0.0)
    rate_factor: float = Field(default=1.0, ge=0.0)
    variance_threshold: float = Field(default=5.0, ge=0.0)
    configuration_json: Dict[str, Any] = Field(default_factory=dict)
    metadata_json: Dict[str, Any] = Field(default_factory=dict)
    is_active: bool = True


class TableReservationEngineEntityCreate(TableReservationEngineEntityBase):
    organization_id: str
    branch_id: Optional[str] = None


class TableReservationEngineEntityUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    base_value: Optional[float] = None
    rate_factor: Optional[float] = None
    variance_threshold: Optional[float] = None
    configuration_json: Optional[Dict[str, Any]] = None
    metadata_json: Optional[Dict[str, Any]] = None
    is_active: Optional[bool] = None


class TableReservationEngineRecordCreate(BaseModel):
    entity_id: str
    branch_id: str
    transaction_reference: Optional[str] = None
    action_type: str
    quantity: float = 0.0
    unit_price: float = 0.0
    tax_amount: float = 0.0
    notes: Optional[str] = None


class TableReservationEngineRecordResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    entity_id: str
    branch_id: str
    transaction_reference: Optional[str] = None
    action_type: str
    quantity: float
    unit_price: float
    total_amount: float
    tax_amount: float
    net_amount: float
    notes: Optional[str] = None
    performed_at: datetime
    performed_by_id: Optional[str] = None


class TableReservationEngineEntityResponse(TableReservationEngineEntityBase):
    model_config = ConfigDict(from_attributes=True)

    id: str
    organization_id: str
    branch_id: Optional[str] = None
    status: str
    version: int
    created_at: datetime
    updated_at: datetime
    records: List[TableReservationEngineRecordResponse] = []
