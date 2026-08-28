"""
HQ Multi-Branch Commissary Supply - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.multibranch_hq.schemas import (
    MultibranchHqEntityCreate,
    MultibranchHqEntityResponse,
    MultibranchHqRecordCreate,
    MultibranchHqRecordResponse,
)
from app.domains.multibranch_hq.services import MultibranchHqService

router = APIRouter(prefix="/multibranch-hq", tags=["HQ Multi-Branch Commissary Supply"])


@router.post(
    "",
    response_model=MultibranchHqEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new HQ Multi-Branch Commissary Supply Entity",
)
async def create_entity(
    data: MultibranchHqEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await MultibranchHqService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=MultibranchHqEntityResponse,
    summary="Get HQ Multi-Branch Commissary Supply Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await MultibranchHqService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[MultibranchHqEntityResponse],
    summary="List HQ Multi-Branch Commissary Supply Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await MultibranchHqService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=MultibranchHqRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for HQ Multi-Branch Commissary Supply",
)
async def post_record(
    entity_id: str,
    data: MultibranchHqRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await MultibranchHqService.record_transaction(db, data, user_id=current_user.id)
