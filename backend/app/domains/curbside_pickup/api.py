"""
Drive-thru & Curbside Geofence Arrival - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.curbside_pickup.schemas import (
    CurbsidePickupEntityCreate,
    CurbsidePickupEntityResponse,
    CurbsidePickupRecordCreate,
    CurbsidePickupRecordResponse,
)
from app.domains.curbside_pickup.services import CurbsidePickupService

router = APIRouter(prefix="/curbside-pickup", tags=["Drive-thru & Curbside Geofence Arrival"])


@router.post(
    "",
    response_model=CurbsidePickupEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Drive-thru & Curbside Geofence Arrival Entity",
)
async def create_entity(
    data: CurbsidePickupEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await CurbsidePickupService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=CurbsidePickupEntityResponse,
    summary="Get Drive-thru & Curbside Geofence Arrival Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CurbsidePickupService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[CurbsidePickupEntityResponse],
    summary="List Drive-thru & Curbside Geofence Arrival Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CurbsidePickupService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=CurbsidePickupRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Drive-thru & Curbside Geofence Arrival",
)
async def post_record(
    entity_id: str,
    data: CurbsidePickupRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await CurbsidePickupService.record_transaction(db, data, user_id=current_user.id)
