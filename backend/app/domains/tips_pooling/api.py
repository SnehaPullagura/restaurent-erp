"""
Fair Tip Pooling & Tronc Distribution - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.tips_pooling.schemas import (
    TipsPoolingEntityCreate,
    TipsPoolingEntityResponse,
    TipsPoolingRecordCreate,
    TipsPoolingRecordResponse,
)
from app.domains.tips_pooling.services import TipsPoolingService

router = APIRouter(prefix="/tips-pooling", tags=["Fair Tip Pooling & Tronc Distribution"])


@router.post(
    "",
    response_model=TipsPoolingEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Fair Tip Pooling & Tronc Distribution Entity",
)
async def create_entity(
    data: TipsPoolingEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await TipsPoolingService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=TipsPoolingEntityResponse,
    summary="Get Fair Tip Pooling & Tronc Distribution Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await TipsPoolingService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[TipsPoolingEntityResponse],
    summary="List Fair Tip Pooling & Tronc Distribution Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await TipsPoolingService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=TipsPoolingRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Fair Tip Pooling & Tronc Distribution",
)
async def post_record(
    entity_id: str,
    data: TipsPoolingRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await TipsPoolingService.record_transaction(db, data, user_id=current_user.id)
