from typing import Dict, List, Optional
from pydantic import BaseModel


class DishProfitAnalysis(BaseModel):
    menu_item_id: str
    dish_name: str
    category: str
    selling_price: float
    ingredient_bom_cost: float
    packaging_cost: float
    payment_gateway_fee: float
    allocated_labor_cost: float
    allocated_opex_cost: float
    total_effective_cost: float
    net_contribution_margin: float
    contribution_margin_percentage: float
    ai_recommendation: str


class FoodCostVarianceItem(BaseModel):
    ingredient_id: str
    ingredient_name: str
    unit: str
    theoretical_consumption: float
    actual_consumption: float
    variance_quantity: float
    variance_cost_impact: float
    variance_percentage: float
    likely_cause: str  # OVER_PORTIONING, SPOILAGE, THEFT_SHRINKAGE, PREP_TRIM_WASTE


class DemandForecastItem(BaseModel):
    menu_item_id: str
    dish_name: str
    category: str
    current_daily_average: int
    predicted_next_7_days_units: List[int]
    total_forecasted_units: int
    recommended_raw_material_orders: List[Dict[str, str]]


class AiAssistantQueryRequest(BaseModel):
    branch_id: str
    query: str


class AiAssistantQueryResponse(BaseModel):
    query: str
    insight: str
    supporting_metrics: Dict[str, str]
    suggested_actions: List[str]
