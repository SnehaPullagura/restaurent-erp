"""
Food Safety Hazard & Allergen Tracing - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.allergen_safety.schemas import (
    AllergenSafetyEntityCreate,
    AllergenSafetyEntityResponse,
    AllergenSafetyRecordCreate,
    AllergenSafetyRecordResponse,
)
from app.domains.allergen_safety.services import AllergenSafetyService

router = APIRouter(prefix="/allergen-safety", tags=["Food Safety Hazard & Allergen Tracing"])


@router.post(
    "",
    response_model=AllergenSafetyEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Food Safety Hazard & Allergen Tracing Entity",
)
async def create_entity(
    data: AllergenSafetyEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await AllergenSafetyService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=AllergenSafetyEntityResponse,
    summary="Get Food Safety Hazard & Allergen Tracing Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AllergenSafetyService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[AllergenSafetyEntityResponse],
    summary="List Food Safety Hazard & Allergen Tracing Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AllergenSafetyService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=AllergenSafetyRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Food Safety Hazard & Allergen Tracing",
)
async def post_record(
    entity_id: str,
    data: AllergenSafetyRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await AllergenSafetyService.record_transaction(db, data, user_id=current_user.id)
