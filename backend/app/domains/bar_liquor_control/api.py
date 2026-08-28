"""
Bar & High-Value Liquor Control - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.bar_liquor_control.schemas import (
    BarLiquorControlEntityCreate,
    BarLiquorControlEntityResponse,
    BarLiquorControlRecordCreate,
    BarLiquorControlRecordResponse,
)
from app.domains.bar_liquor_control.services import BarLiquorControlService

router = APIRouter(prefix="/bar-liquor-control", tags=["Bar & High-Value Liquor Control"])


@router.post(
    "",
    response_model=BarLiquorControlEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Bar & High-Value Liquor Control Entity",
)
async def create_entity(
    data: BarLiquorControlEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await BarLiquorControlService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=BarLiquorControlEntityResponse,
    summary="Get Bar & High-Value Liquor Control Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await BarLiquorControlService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[BarLiquorControlEntityResponse],
    summary="List Bar & High-Value Liquor Control Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await BarLiquorControlService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=BarLiquorControlRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Bar & High-Value Liquor Control",
)
async def post_record(
    entity_id: str,
    data: BarLiquorControlRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await BarLiquorControlService.record_transaction(db, data, user_id=current_user.id)
