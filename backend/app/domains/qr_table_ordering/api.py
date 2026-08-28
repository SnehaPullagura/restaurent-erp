"""
Contactless QR Dine-In Ordering & Pay - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.qr_table_ordering.schemas import (
    QrTableOrderingEntityCreate,
    QrTableOrderingEntityResponse,
    QrTableOrderingRecordCreate,
    QrTableOrderingRecordResponse,
)
from app.domains.qr_table_ordering.services import QrTableOrderingService

router = APIRouter(prefix="/qr-table-ordering", tags=["Contactless QR Dine-In Ordering & Pay"])


@router.post(
    "",
    response_model=QrTableOrderingEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Contactless QR Dine-In Ordering & Pay Entity",
)
async def create_entity(
    data: QrTableOrderingEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await QrTableOrderingService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=QrTableOrderingEntityResponse,
    summary="Get Contactless QR Dine-In Ordering & Pay Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await QrTableOrderingService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[QrTableOrderingEntityResponse],
    summary="List Contactless QR Dine-In Ordering & Pay Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await QrTableOrderingService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=QrTableOrderingRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Contactless QR Dine-In Ordering & Pay",
)
async def post_record(
    entity_id: str,
    data: QrTableOrderingRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await QrTableOrderingService.record_transaction(db, data, user_id=current_user.id)
