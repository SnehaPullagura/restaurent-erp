"""
Menu Engineering & Combo Pricing - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.menu_engineering.schemas import (
    MenuEngineeringEntityCreate,
    MenuEngineeringEntityResponse,
    MenuEngineeringRecordCreate,
    MenuEngineeringRecordResponse,
)
from app.domains.menu_engineering.services import MenuEngineeringService

router = APIRouter(prefix="/menu-engineering", tags=["Menu Engineering & Combo Pricing"])


@router.post(
    "",
    response_model=MenuEngineeringEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Menu Engineering & Combo Pricing Entity",
)
async def create_entity(
    data: MenuEngineeringEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await MenuEngineeringService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=MenuEngineeringEntityResponse,
    summary="Get Menu Engineering & Combo Pricing Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await MenuEngineeringService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[MenuEngineeringEntityResponse],
    summary="List Menu Engineering & Combo Pricing Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await MenuEngineeringService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=MenuEngineeringRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Menu Engineering & Combo Pricing",
)
async def post_record(
    entity_id: str,
    data: MenuEngineeringRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await MenuEngineeringService.record_transaction(db, data, user_id=current_user.id)
