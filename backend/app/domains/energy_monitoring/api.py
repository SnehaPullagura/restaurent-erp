"""
Kitchen Energy & Walk-in Temp Monitoring - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.energy_monitoring.schemas import (
    EnergyMonitoringEntityCreate,
    EnergyMonitoringEntityResponse,
    EnergyMonitoringRecordCreate,
    EnergyMonitoringRecordResponse,
)
from app.domains.energy_monitoring.services import EnergyMonitoringService

router = APIRouter(prefix="/energy-monitoring", tags=["Kitchen Energy & Walk-in Temp Monitoring"])


@router.post(
    "",
    response_model=EnergyMonitoringEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Kitchen Energy & Walk-in Temp Monitoring Entity",
)
async def create_entity(
    data: EnergyMonitoringEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await EnergyMonitoringService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=EnergyMonitoringEntityResponse,
    summary="Get Kitchen Energy & Walk-in Temp Monitoring Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await EnergyMonitoringService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[EnergyMonitoringEntityResponse],
    summary="List Kitchen Energy & Walk-in Temp Monitoring Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await EnergyMonitoringService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=EnergyMonitoringRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Kitchen Energy & Walk-in Temp Monitoring",
)
async def post_record(
    entity_id: str,
    data: EnergyMonitoringRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await EnergyMonitoringService.record_transaction(db, data, user_id=current_user.id)
