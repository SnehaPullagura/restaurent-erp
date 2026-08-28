"""
Table Reservation & Guest Seating - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.table_reservation_engine.schemas import (
    TableReservationEngineEntityCreate,
    TableReservationEngineEntityResponse,
    TableReservationEngineRecordCreate,
    TableReservationEngineRecordResponse,
)
from app.domains.table_reservation_engine.services import TableReservationEngineService

router = APIRouter(prefix="/table-reservation-engine", tags=["Table Reservation & Guest Seating"])


@router.post(
    "",
    response_model=TableReservationEngineEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Table Reservation & Guest Seating Entity",
)
async def create_entity(
    data: TableReservationEngineEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await TableReservationEngineService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=TableReservationEngineEntityResponse,
    summary="Get Table Reservation & Guest Seating Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await TableReservationEngineService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[TableReservationEngineEntityResponse],
    summary="List Table Reservation & Guest Seating Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await TableReservationEngineService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=TableReservationEngineRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Table Reservation & Guest Seating",
)
async def post_record(
    entity_id: str,
    data: TableReservationEngineRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await TableReservationEngineService.record_transaction(db, data, user_id=current_user.id)
