"""
Happy Hour & Dynamic Promotional Yield - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.dynamic_discounts.schemas import (
    DynamicDiscountsEntityCreate,
    DynamicDiscountsEntityResponse,
    DynamicDiscountsRecordCreate,
    DynamicDiscountsRecordResponse,
)
from app.domains.dynamic_discounts.services import DynamicDiscountsService

router = APIRouter(prefix="/dynamic-discounts", tags=["Happy Hour & Dynamic Promotional Yield"])


@router.post(
    "",
    response_model=DynamicDiscountsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Happy Hour & Dynamic Promotional Yield Entity",
)
async def create_entity(
    data: DynamicDiscountsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await DynamicDiscountsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=DynamicDiscountsEntityResponse,
    summary="Get Happy Hour & Dynamic Promotional Yield Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await DynamicDiscountsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[DynamicDiscountsEntityResponse],
    summary="List Happy Hour & Dynamic Promotional Yield Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await DynamicDiscountsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=DynamicDiscountsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Happy Hour & Dynamic Promotional Yield",
)
async def post_record(
    entity_id: str,
    data: DynamicDiscountsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await DynamicDiscountsService.record_transaction(db, data, user_id=current_user.id)
