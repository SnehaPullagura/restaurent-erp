"""
Banquet & Event Catering Management - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.event_ticketing.schemas import (
    EventTicketingEntityCreate,
    EventTicketingEntityResponse,
    EventTicketingRecordCreate,
    EventTicketingRecordResponse,
)
from app.domains.event_ticketing.services import EventTicketingService

router = APIRouter(prefix="/event-ticketing", tags=["Banquet & Event Catering Management"])


@router.post(
    "",
    response_model=EventTicketingEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Banquet & Event Catering Management Entity",
)
async def create_entity(
    data: EventTicketingEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await EventTicketingService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=EventTicketingEntityResponse,
    summary="Get Banquet & Event Catering Management Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await EventTicketingService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[EventTicketingEntityResponse],
    summary="List Banquet & Event Catering Management Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await EventTicketingService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=EventTicketingRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Banquet & Event Catering Management",
)
async def post_record(
    entity_id: str,
    data: EventTicketingRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await EventTicketingService.record_transaction(db, data, user_id=current_user.id)
