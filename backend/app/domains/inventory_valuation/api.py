"""
FIFO & Weighted Stock Valuation - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.inventory_valuation.schemas import (
    InventoryValuationEntityCreate,
    InventoryValuationEntityResponse,
    InventoryValuationRecordCreate,
    InventoryValuationRecordResponse,
)
from app.domains.inventory_valuation.services import InventoryValuationService

router = APIRouter(prefix="/inventory-valuation", tags=["FIFO & Weighted Stock Valuation"])


@router.post(
    "",
    response_model=InventoryValuationEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new FIFO & Weighted Stock Valuation Entity",
)
async def create_entity(
    data: InventoryValuationEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await InventoryValuationService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=InventoryValuationEntityResponse,
    summary="Get FIFO & Weighted Stock Valuation Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await InventoryValuationService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[InventoryValuationEntityResponse],
    summary="List FIFO & Weighted Stock Valuation Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await InventoryValuationService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=InventoryValuationRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for FIFO & Weighted Stock Valuation",
)
async def post_record(
    entity_id: str,
    data: InventoryValuationRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await InventoryValuationService.record_transaction(db, data, user_id=current_user.id)
