"""
AI Demand Forecasting & Yield Analytics - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.ai_analytics.schemas import (
    AiAnalyticsEntityCreate,
    AiAnalyticsEntityResponse,
    AiAnalyticsRecordCreate,
    AiAnalyticsRecordResponse,
)
from app.domains.ai_analytics.services import AiAnalyticsService

router = APIRouter(prefix="/ai-analytics", tags=["AI Demand Forecasting & Yield Analytics"])


@router.post(
    "",
    response_model=AiAnalyticsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new AI Demand Forecasting & Yield Analytics Entity",
)
async def create_entity(
    data: AiAnalyticsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await AiAnalyticsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=AiAnalyticsEntityResponse,
    summary="Get AI Demand Forecasting & Yield Analytics Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AiAnalyticsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[AiAnalyticsEntityResponse],
    summary="List AI Demand Forecasting & Yield Analytics Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AiAnalyticsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=AiAnalyticsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for AI Demand Forecasting & Yield Analytics",
)
async def post_record(
    entity_id: str,
    data: AiAnalyticsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await AiAnalyticsService.record_transaction(db, data, user_id=current_user.id)
