"""
Franchise Royalty & Marketing Fee Ledger - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.franchise_billing.schemas import (
    FranchiseBillingEntityCreate,
    FranchiseBillingEntityResponse,
    FranchiseBillingRecordCreate,
    FranchiseBillingRecordResponse,
)
from app.domains.franchise_billing.services import FranchiseBillingService

router = APIRouter(prefix="/franchise-billing", tags=["Franchise Royalty & Marketing Fee Ledger"])


@router.post(
    "",
    response_model=FranchiseBillingEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Franchise Royalty & Marketing Fee Ledger Entity",
)
async def create_entity(
    data: FranchiseBillingEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await FranchiseBillingService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=FranchiseBillingEntityResponse,
    summary="Get Franchise Royalty & Marketing Fee Ledger Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await FranchiseBillingService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[FranchiseBillingEntityResponse],
    summary="List Franchise Royalty & Marketing Fee Ledger Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await FranchiseBillingService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=FranchiseBillingRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Franchise Royalty & Marketing Fee Ledger",
)
async def post_record(
    entity_id: str,
    data: FranchiseBillingRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await FranchiseBillingService.record_transaction(db, data, user_id=current_user.id)
