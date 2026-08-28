"""
Advanced Bill Splitting & Multi-Payer - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.split_billing_calc.schemas import (
    SplitBillingCalcEntityCreate,
    SplitBillingCalcEntityResponse,
    SplitBillingCalcRecordCreate,
    SplitBillingCalcRecordResponse,
)
from app.domains.split_billing_calc.services import SplitBillingCalcService

router = APIRouter(prefix="/split-billing-calc", tags=["Advanced Bill Splitting & Multi-Payer"])


@router.post(
    "",
    response_model=SplitBillingCalcEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Advanced Bill Splitting & Multi-Payer Entity",
)
async def create_entity(
    data: SplitBillingCalcEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await SplitBillingCalcService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=SplitBillingCalcEntityResponse,
    summary="Get Advanced Bill Splitting & Multi-Payer Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await SplitBillingCalcService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[SplitBillingCalcEntityResponse],
    summary="List Advanced Bill Splitting & Multi-Payer Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await SplitBillingCalcService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=SplitBillingCalcRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Advanced Bill Splitting & Multi-Payer",
)
async def post_record(
    entity_id: str,
    data: SplitBillingCalcRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await SplitBillingCalcService.record_transaction(db, data, user_id=current_user.id)
