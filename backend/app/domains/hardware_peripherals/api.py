"""
Hardware ESC/POS & Peripheral Drivers - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.hardware_peripherals.schemas import (
    HardwarePeripheralsEntityCreate,
    HardwarePeripheralsEntityResponse,
    HardwarePeripheralsRecordCreate,
    HardwarePeripheralsRecordResponse,
)
from app.domains.hardware_peripherals.services import HardwarePeripheralsService

router = APIRouter(prefix="/hardware-peripherals", tags=["Hardware ESC/POS & Peripheral Drivers"])


@router.post(
    "",
    response_model=HardwarePeripheralsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Hardware ESC/POS & Peripheral Drivers Entity",
)
async def create_entity(
    data: HardwarePeripheralsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await HardwarePeripheralsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=HardwarePeripheralsEntityResponse,
    summary="Get Hardware ESC/POS & Peripheral Drivers Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await HardwarePeripheralsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[HardwarePeripheralsEntityResponse],
    summary="List Hardware ESC/POS & Peripheral Drivers Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await HardwarePeripheralsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=HardwarePeripheralsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Hardware ESC/POS & Peripheral Drivers",
)
async def post_record(
    entity_id: str,
    data: HardwarePeripheralsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await HardwarePeripheralsService.record_transaction(db, data, user_id=current_user.id)
