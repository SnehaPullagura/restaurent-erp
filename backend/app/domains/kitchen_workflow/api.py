"""
KDS Routing & Prep Workflows - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.kitchen_workflow.schemas import (
    KitchenWorkflowEntityCreate,
    KitchenWorkflowEntityResponse,
    KitchenWorkflowRecordCreate,
    KitchenWorkflowRecordResponse,
)
from app.domains.kitchen_workflow.services import KitchenWorkflowService

router = APIRouter(prefix="/kitchen-workflow", tags=["KDS Routing & Prep Workflows"])


@router.post(
    "",
    response_model=KitchenWorkflowEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new KDS Routing & Prep Workflows Entity",
)
async def create_entity(
    data: KitchenWorkflowEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await KitchenWorkflowService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=KitchenWorkflowEntityResponse,
    summary="Get KDS Routing & Prep Workflows Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await KitchenWorkflowService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[KitchenWorkflowEntityResponse],
    summary="List KDS Routing & Prep Workflows Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await KitchenWorkflowService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=KitchenWorkflowRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for KDS Routing & Prep Workflows",
)
async def post_record(
    entity_id: str,
    data: KitchenWorkflowRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await KitchenWorkflowService.record_transaction(db, data, user_id=current_user.id)
