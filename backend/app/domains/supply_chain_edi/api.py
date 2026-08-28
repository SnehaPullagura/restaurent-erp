"""
Supply Chain EDI & Electronic Invoicing - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.supply_chain_edi.schemas import (
    SupplyChainEdiEntityCreate,
    SupplyChainEdiEntityResponse,
    SupplyChainEdiRecordCreate,
    SupplyChainEdiRecordResponse,
)
from app.domains.supply_chain_edi.services import SupplyChainEdiService

router = APIRouter(prefix="/supply-chain-edi", tags=["Supply Chain EDI & Electronic Invoicing"])


@router.post(
    "",
    response_model=SupplyChainEdiEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Supply Chain EDI & Electronic Invoicing Entity",
)
async def create_entity(
    data: SupplyChainEdiEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await SupplyChainEdiService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=SupplyChainEdiEntityResponse,
    summary="Get Supply Chain EDI & Electronic Invoicing Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await SupplyChainEdiService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[SupplyChainEdiEntityResponse],
    summary="List Supply Chain EDI & Electronic Invoicing Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await SupplyChainEdiService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=SupplyChainEdiRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Supply Chain EDI & Electronic Invoicing",
)
async def post_record(
    entity_id: str,
    data: SupplyChainEdiRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await SupplyChainEdiService.record_transaction(db, data, user_id=current_user.id)
