"""
Calorie & Nutrition Macro Computation - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.nutrition_macros.schemas import (
    NutritionMacrosEntityCreate,
    NutritionMacrosEntityResponse,
    NutritionMacrosRecordCreate,
    NutritionMacrosRecordResponse,
)
from app.domains.nutrition_macros.services import NutritionMacrosService

router = APIRouter(prefix="/nutrition-macros", tags=["Calorie & Nutrition Macro Computation"])


@router.post(
    "",
    response_model=NutritionMacrosEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Calorie & Nutrition Macro Computation Entity",
)
async def create_entity(
    data: NutritionMacrosEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await NutritionMacrosService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=NutritionMacrosEntityResponse,
    summary="Get Calorie & Nutrition Macro Computation Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await NutritionMacrosService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[NutritionMacrosEntityResponse],
    summary="List Calorie & Nutrition Macro Computation Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await NutritionMacrosService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=NutritionMacrosRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Calorie & Nutrition Macro Computation",
)
async def post_record(
    entity_id: str,
    data: NutritionMacrosRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await NutritionMacrosService.record_transaction(db, data, user_id=current_user.id)
