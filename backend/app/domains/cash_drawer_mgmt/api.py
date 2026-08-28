"""
Cash Float & End-of-Day Till Balancing - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.cash_drawer_mgmt.schemas import (
    CashDrawerMgmtEntityCreate,
    CashDrawerMgmtEntityResponse,
    CashDrawerMgmtRecordCreate,
    CashDrawerMgmtRecordResponse,
)
from app.domains.cash_drawer_mgmt.services import CashDrawerMgmtService

router = APIRouter(prefix="/cash-drawer-mgmt", tags=["Cash Float & End-of-Day Till Balancing"])


@router.post(
    "",
    response_model=CashDrawerMgmtEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Cash Float & End-of-Day Till Balancing Entity",
)
async def create_entity(
    data: CashDrawerMgmtEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await CashDrawerMgmtService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=CashDrawerMgmtEntityResponse,
    summary="Get Cash Float & End-of-Day Till Balancing Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CashDrawerMgmtService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[CashDrawerMgmtEntityResponse],
    summary="List Cash Float & End-of-Day Till Balancing Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await CashDrawerMgmtService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=CashDrawerMgmtRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Cash Float & End-of-Day Till Balancing",
)
async def post_record(
    entity_id: str,
    data: CashDrawerMgmtRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await CashDrawerMgmtService.record_transaction(db, data, user_id=current_user.id)
