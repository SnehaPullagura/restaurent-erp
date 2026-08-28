"""
Procurement Contracts & 3-Way Matching - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.procurement_contracts.schemas import (
    ProcurementContractsEntityCreate,
    ProcurementContractsEntityResponse,
    ProcurementContractsRecordCreate,
    ProcurementContractsRecordResponse,
)
from app.domains.procurement_contracts.services import ProcurementContractsService

router = APIRouter(prefix="/procurement-contracts", tags=["Procurement Contracts & 3-Way Matching"])


@router.post(
    "",
    response_model=ProcurementContractsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Procurement Contracts & 3-Way Matching Entity",
)
async def create_entity(
    data: ProcurementContractsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await ProcurementContractsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=ProcurementContractsEntityResponse,
    summary="Get Procurement Contracts & 3-Way Matching Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await ProcurementContractsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[ProcurementContractsEntityResponse],
    summary="List Procurement Contracts & 3-Way Matching Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await ProcurementContractsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=ProcurementContractsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Procurement Contracts & 3-Way Matching",
)
async def post_record(
    entity_id: str,
    data: ProcurementContractsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await ProcurementContractsService.record_transaction(db, data, user_id=current_user.id)
