"""
Smart Food Waste Reduction Intelligence - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.waste_reduction.schemas import (
    WasteReductionEntityCreate,
    WasteReductionEntityResponse,
    WasteReductionRecordCreate,
    WasteReductionRecordResponse,
)
from app.domains.waste_reduction.services import WasteReductionService

router = APIRouter(prefix="/waste-reduction", tags=["Smart Food Waste Reduction Intelligence"])


@router.post(
    "",
    response_model=WasteReductionEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Smart Food Waste Reduction Intelligence Entity",
)
async def create_entity(
    data: WasteReductionEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await WasteReductionService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=WasteReductionEntityResponse,
    summary="Get Smart Food Waste Reduction Intelligence Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await WasteReductionService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[WasteReductionEntityResponse],
    summary="List Smart Food Waste Reduction Intelligence Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await WasteReductionService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=WasteReductionRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Smart Food Waste Reduction Intelligence",
)
async def post_record(
    entity_id: str,
    data: WasteReductionRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await WasteReductionService.record_transaction(db, data, user_id=current_user.id)
