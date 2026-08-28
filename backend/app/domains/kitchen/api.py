from typing import List, Optional
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.kitchen.schemas import (
    BumpTicketRequest,
    KitchenStationCreate,
    KitchenStationResponse,
    KotTicketCreate,
    KotTicketResponse,
)
from app.domains.kitchen.services import KitchenService

router = APIRouter(prefix="/kitchen", tags=["Kitchen & KDS"])


@router.post("/stations", response_model=KitchenStationResponse, status_code=status.HTTP_201_CREATED)
async def create_station(
    data: KitchenStationCreate,
    current_user: User = Depends(require_permission("kot.view")),
    db: AsyncSession = Depends(get_db),
):
    station = await KitchenService.create_station(db, data)
    return KitchenStationResponse.model_validate(station)


@router.get("/stations", response_model=List[KitchenStationResponse])
async def list_stations(
    branch_id: str,
    current_user: User = Depends(require_permission("kot.view")),
    db: AsyncSession = Depends(get_db),
):
    stations = await KitchenService.list_stations(db, branch_id)
    return [KitchenStationResponse.model_validate(s) for s in stations]


@router.post("/kot", response_model=KotTicketResponse, status_code=status.HTTP_201_CREATED)
async def create_kot_ticket(
    data: KotTicketCreate,
    current_user: User = Depends(require_permission("order.create")),
    db: AsyncSession = Depends(get_db),
):
    ticket = await KitchenService.create_kot_ticket(db, data)
    return KotTicketResponse.model_validate(ticket)


@router.get("/kds/queue", response_model=List[KotTicketResponse])
async def list_kds_queue(
    branch_id: str,
    station_id: Optional[str] = None,
    current_user: User = Depends(require_permission("kot.view")),
    db: AsyncSession = Depends(get_db),
):
    queue = await KitchenService.list_kds_queue(db, branch_id, station_id=station_id)
    return [KotTicketResponse.model_validate(t) for t in queue]


@router.post("/kds/tickets/{ticket_id}/bump", response_model=KotTicketResponse)
async def bump_ticket(
    ticket_id: str,
    data: BumpTicketRequest,
    current_user: User = Depends(require_permission("kot.bump")),
    db: AsyncSession = Depends(get_db),
):
    ticket = await KitchenService.bump_ticket(db, ticket_id, data)
    return KotTicketResponse.model_validate(ticket)
