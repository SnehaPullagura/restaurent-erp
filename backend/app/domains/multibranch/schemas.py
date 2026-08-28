from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel
from app.domains.recipes.schemas import IngredientResponse


class InterBranchTransferCreate(BaseModel):
    organization_id: str
    source_branch_id: str
    destination_branch_id: str
    source_warehouse_id: str
    destination_warehouse_id: str
    ingredient_id: str
    quantity: float
    unit: str
    notes: Optional[str] = None


class InterBranchTransferResponse(BaseModel):
    id: str
    organization_id: str
    source_branch_id: str
    destination_branch_id: str
    source_warehouse_id: str
    destination_warehouse_id: str
    ingredient_id: str
    transfer_number: str
    quantity: float
    unit: str
    status: str
    dispatched_at: Optional[datetime] = None
    received_at: Optional[datetime] = None
    notes: Optional[str] = None
    ingredient: Optional[IngredientResponse] = None
    created_at: datetime

    class Config:
        from_attributes = True


class BranchComparisonMetric(BaseModel):
    branch_id: str
    branch_name: str
    branch_code: str
    daily_revenue: float
    order_count: int
    food_cost_percentage: float
    wastage_cost: float
    labor_cost_percentage: float
    table_occupancy_percentage: float


class HqComparisonResponse(BaseModel):
    organization_id: str
    total_network_revenue: float
    total_network_orders: int
    branches: List[BranchComparisonMetric] = []
