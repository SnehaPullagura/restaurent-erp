"""
Accounting & General Ledger Engine - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.accounting_engine.schemas import (
    AccountingEngineEntityCreate,
    AccountingEngineEntityResponse,
    AccountingEngineRecordCreate,
    AccountingEngineRecordResponse,
)
from app.domains.accounting_engine.services import AccountingEngineService

router = APIRouter(prefix="/accounting-engine", tags=["Accounting & General Ledger Engine"])


@router.post(
    "",
    response_model=AccountingEngineEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Accounting & General Ledger Engine Entity",
)
async def create_entity(
    data: AccountingEngineEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await AccountingEngineService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=AccountingEngineEntityResponse,
    summary="Get Accounting & General Ledger Engine Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AccountingEngineService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[AccountingEngineEntityResponse],
    summary="List Accounting & General Ledger Engine Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AccountingEngineService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=AccountingEngineRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Accounting & General Ledger Engine",
)
async def post_record(
    entity_id: str,
    data: AccountingEngineRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await AccountingEngineService.record_transaction(db, data, user_id=current_user.id)
