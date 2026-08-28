"""
Physical & Digital Stored Value Gift Cards - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.gift_cards.schemas import (
    GiftCardsEntityCreate,
    GiftCardsEntityResponse,
    GiftCardsRecordCreate,
    GiftCardsRecordResponse,
)
from app.domains.gift_cards.services import GiftCardsService

router = APIRouter(prefix="/gift-cards", tags=["Physical & Digital Stored Value Gift Cards"])


@router.post(
    "",
    response_model=GiftCardsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Physical & Digital Stored Value Gift Cards Entity",
)
async def create_entity(
    data: GiftCardsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await GiftCardsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=GiftCardsEntityResponse,
    summary="Get Physical & Digital Stored Value Gift Cards Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await GiftCardsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[GiftCardsEntityResponse],
    summary="List Physical & Digital Stored Value Gift Cards Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await GiftCardsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=GiftCardsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Physical & Digital Stored Value Gift Cards",
)
async def post_record(
    entity_id: str,
    data: GiftCardsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await GiftCardsService.record_transaction(db, data, user_id=current_user.id)
