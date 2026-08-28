"""
Workforce Scheduling & Labor Costing - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.workforce_scheduling.schemas import (
    WorkforceSchedulingEntityCreate,
    WorkforceSchedulingEntityResponse,
    WorkforceSchedulingRecordCreate,
    WorkforceSchedulingRecordResponse,
)
from app.domains.workforce_scheduling.services import WorkforceSchedulingService

router = APIRouter(prefix="/workforce-scheduling", tags=["Workforce Scheduling & Labor Costing"])


@router.post(
    "",
    response_model=WorkforceSchedulingEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Workforce Scheduling & Labor Costing Entity",
)
async def create_entity(
    data: WorkforceSchedulingEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await WorkforceSchedulingService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=WorkforceSchedulingEntityResponse,
    summary="Get Workforce Scheduling & Labor Costing Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await WorkforceSchedulingService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[WorkforceSchedulingEntityResponse],
    summary="List Workforce Scheduling & Labor Costing Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await WorkforceSchedulingService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=WorkforceSchedulingRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Workforce Scheduling & Labor Costing",
)
async def post_record(
    entity_id: str,
    data: WorkforceSchedulingRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await WorkforceSchedulingService.record_transaction(db, data, user_id=current_user.id)
