"""
Customer RFM & Loyalty Rewards - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.customer_experience.schemas import (
    CustomerExperienceEntityCreate,
    CustomerExperienceEntityResponse,
    CustomerExperienceRecordCreate,
    CustomerExperienceRecordResponse,
)
from app.domains.customer_experience.services import CustomerExperienceService

router = APIRouter(prefix="/customer-experience", tags=["Customer RFM & Loyalty Rewards"])


@router.post(
    "",
    response_model=CustomerExperienceEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Customer RFM & Loyalty Rewards Entity",
)
async def create_entity(
    data: CustomerExperienceEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await CustomerExperienceService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=CustomerExperienceEntityResponse,
    summary="Get Customer RFM & Loyalty Rewards Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CustomerExperienceService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[CustomerExperienceEntityResponse],
    summary="List Customer RFM & Loyalty Rewards Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CustomerExperienceService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=CustomerExperienceRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Customer RFM & Loyalty Rewards",
)
async def post_record(
    entity_id: str,
    data: CustomerExperienceRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await CustomerExperienceService.record_transaction(db, data, user_id=current_user.id)
