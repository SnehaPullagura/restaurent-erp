"""
Table Turn Time & Speed of Service - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.table_turn_analytics.schemas import (
    TableTurnAnalyticsEntityCreate,
    TableTurnAnalyticsEntityResponse,
    TableTurnAnalyticsRecordCreate,
    TableTurnAnalyticsRecordResponse,
)
from app.domains.table_turn_analytics.services import TableTurnAnalyticsService

router = APIRouter(prefix="/table-turn-analytics", tags=["Table Turn Time & Speed of Service"])


@router.post(
    "",
    response_model=TableTurnAnalyticsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Table Turn Time & Speed of Service Entity",
)
async def create_entity(
    data: TableTurnAnalyticsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await TableTurnAnalyticsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=TableTurnAnalyticsEntityResponse,
    summary="Get Table Turn Time & Speed of Service Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await TableTurnAnalyticsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[TableTurnAnalyticsEntityResponse],
    summary="List Table Turn Time & Speed of Service Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await TableTurnAnalyticsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=TableTurnAnalyticsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Table Turn Time & Speed of Service",
)
async def post_record(
    entity_id: str,
    data: TableTurnAnalyticsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await TableTurnAnalyticsService.record_transaction(db, data, user_id=current_user.id)
