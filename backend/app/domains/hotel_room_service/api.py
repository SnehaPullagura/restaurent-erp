"""
Hotel In-Room Dining & Room Folio Sync - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.hotel_room_service.schemas import (
    HotelRoomServiceEntityCreate,
    HotelRoomServiceEntityResponse,
    HotelRoomServiceRecordCreate,
    HotelRoomServiceRecordResponse,
)
from app.domains.hotel_room_service.services import HotelRoomServiceService

router = APIRouter(prefix="/hotel-room-service", tags=["Hotel In-Room Dining & Room Folio Sync"])


@router.post(
    "",
    response_model=HotelRoomServiceEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Hotel In-Room Dining & Room Folio Sync Entity",
)
async def create_entity(
    data: HotelRoomServiceEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await HotelRoomServiceService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=HotelRoomServiceEntityResponse,
    summary="Get Hotel In-Room Dining & Room Folio Sync Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await HotelRoomServiceService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[HotelRoomServiceEntityResponse],
    summary="List Hotel In-Room Dining & Room Folio Sync Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await HotelRoomServiceService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=HotelRoomServiceRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Hotel In-Room Dining & Room Folio Sync",
)
async def post_record(
    entity_id: str,
    data: HotelRoomServiceRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await HotelRoomServiceService.record_transaction(db, data, user_id=current_user.id)
