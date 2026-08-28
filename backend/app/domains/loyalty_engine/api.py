"""
Gamified Loyalty & Points Redemption - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.loyalty_engine.schemas import (
    LoyaltyEngineEntityCreate,
    LoyaltyEngineEntityResponse,
    LoyaltyEngineRecordCreate,
    LoyaltyEngineRecordResponse,
)
from app.domains.loyalty_engine.services import LoyaltyEngineService

router = APIRouter(prefix="/loyalty-engine", tags=["Gamified Loyalty & Points Redemption"])


@router.post(
    "",
    response_model=LoyaltyEngineEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Gamified Loyalty & Points Redemption Entity",
)
async def create_entity(
    data: LoyaltyEngineEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await LoyaltyEngineService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=LoyaltyEngineEntityResponse,
    summary="Get Gamified Loyalty & Points Redemption Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await LoyaltyEngineService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[LoyaltyEngineEntityResponse],
    summary="List Gamified Loyalty & Points Redemption Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await LoyaltyEngineService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=LoyaltyEngineRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Gamified Loyalty & Points Redemption",
)
async def post_record(
    entity_id: str,
    data: LoyaltyEngineRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await LoyaltyEngineService.record_transaction(db, data, user_id=current_user.id)
