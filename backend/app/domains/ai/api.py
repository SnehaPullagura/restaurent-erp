from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.ai.schemas import (
    AiAssistantQueryRequest,
    AiAssistantQueryResponse,
    DemandForecastItem,
    DishProfitAnalysis,
    FoodCostVarianceItem,
)
from app.domains.ai.services import AiEngineService
from app.domains.identity.models import User

router = APIRouter(prefix="/ai", tags=["AI Restaurant Engines"])


@router.get("/profit-engine/margins", response_model=List[DishProfitAnalysis])
async def get_profit_engine_margins(
    branch_id: str,
    current_user: User = Depends(require_permission("ai.query")),
    db: AsyncSession = Depends(get_db),
):
    """Compute exact menu contribution margins after full operational cost allocation."""
    margins = await AiEngineService.get_profit_engine_margins(db, branch_id)
    return margins


@router.get("/food-cost/variance", response_model=List[FoodCostVarianceItem])
async def get_food_cost_variance(
    branch_id: str,
    current_user: User = Depends(require_permission("ai.query")),
    db: AsyncSession = Depends(get_db),
):
    """Detect theoretical vs physical consumption variance and isolate waste / over-portioning."""
    variances = await AiEngineService.get_food_cost_variance(db, branch_id)
    return variances


@router.get("/forecast/demand", response_model=List[DemandForecastItem])
async def get_demand_forecast(
    branch_id: str,
    current_user: User = Depends(require_permission("ai.query")),
    db: AsyncSession = Depends(get_db),
):
    """Predict dish quantities and recommended raw material purchase requirements for next 7 days."""
    forecasts = await AiEngineService.get_demand_forecast(db, branch_id)
    return forecasts


@router.post("/assistant/query", response_model=AiAssistantQueryResponse)
async def query_ai_assistant(
    data: AiAssistantQueryRequest,
    current_user: User = Depends(require_permission("ai.query")),
    db: AsyncSession = Depends(get_db),
):
    """Ask the AI Operations Assistant natural language questions about profitability, waste, and operations."""
    response = await AiEngineService.process_assistant_query(db, data)
    return response
