"""
Kitchen Equipment Preventive Maintenance - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.asset_maintenance.schemas import (
    AssetMaintenanceEntityCreate,
    AssetMaintenanceEntityResponse,
    AssetMaintenanceRecordCreate,
    AssetMaintenanceRecordResponse,
)
from app.domains.asset_maintenance.services import AssetMaintenanceService

router = APIRouter(prefix="/asset-maintenance", tags=["Kitchen Equipment Preventive Maintenance"])


@router.post(
    "",
    response_model=AssetMaintenanceEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Kitchen Equipment Preventive Maintenance Entity",
)
async def create_entity(
    data: AssetMaintenanceEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await AssetMaintenanceService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=AssetMaintenanceEntityResponse,
    summary="Get Kitchen Equipment Preventive Maintenance Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AssetMaintenanceService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[AssetMaintenanceEntityResponse],
    summary="List Kitchen Equipment Preventive Maintenance Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AssetMaintenanceService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=AssetMaintenanceRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Kitchen Equipment Preventive Maintenance",
)
async def post_record(
    entity_id: str,
    data: AssetMaintenanceRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await AssetMaintenanceService.record_transaction(db, data, user_id=current_user.id)
