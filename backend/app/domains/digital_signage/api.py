"""
Digital Menu Board & Signage Controller - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.digital_signage.schemas import (
    DigitalSignageEntityCreate,
    DigitalSignageEntityResponse,
    DigitalSignageRecordCreate,
    DigitalSignageRecordResponse,
)
from app.domains.digital_signage.services import DigitalSignageService

router = APIRouter(prefix="/digital-signage", tags=["Digital Menu Board & Signage Controller"])


@router.post(
    "",
    response_model=DigitalSignageEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Digital Menu Board & Signage Controller Entity",
)
async def create_entity(
    data: DigitalSignageEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await DigitalSignageService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=DigitalSignageEntityResponse,
    summary="Get Digital Menu Board & Signage Controller Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await DigitalSignageService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[DigitalSignageEntityResponse],
    summary="List Digital Menu Board & Signage Controller Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await DigitalSignageService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=DigitalSignageRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Digital Menu Board & Signage Controller",
)
async def post_record(
    entity_id: str,
    data: DigitalSignageRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await DigitalSignageService.record_transaction(db, data, user_id=current_user.id)
