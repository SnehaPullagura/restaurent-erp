"""
Central Commissary Production Scheduling - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.central_kitchen.schemas import (
    CentralKitchenEntityCreate,
    CentralKitchenEntityResponse,
    CentralKitchenRecordCreate,
    CentralKitchenRecordResponse,
)
from app.domains.central_kitchen.services import CentralKitchenService

router = APIRouter(prefix="/central-kitchen", tags=["Central Commissary Production Scheduling"])


@router.post(
    "",
    response_model=CentralKitchenEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Central Commissary Production Scheduling Entity",
)
async def create_entity(
    data: CentralKitchenEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await CentralKitchenService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=CentralKitchenEntityResponse,
    summary="Get Central Commissary Production Scheduling Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CentralKitchenService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[CentralKitchenEntityResponse],
    summary="List Central Commissary Production Scheduling Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CentralKitchenService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=CentralKitchenRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Central Commissary Production Scheduling",
)
async def post_record(
    entity_id: str,
    data: CentralKitchenRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await CentralKitchenService.record_transaction(db, data, user_id=current_user.id)
