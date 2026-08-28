"""
Immutable Audit & Fiscal Compliance - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.audit_compliance.schemas import (
    AuditComplianceEntityCreate,
    AuditComplianceEntityResponse,
    AuditComplianceRecordCreate,
    AuditComplianceRecordResponse,
)
from app.domains.audit_compliance.services import AuditComplianceService

router = APIRouter(prefix="/audit-compliance", tags=["Immutable Audit & Fiscal Compliance"])


@router.post(
    "",
    response_model=AuditComplianceEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Immutable Audit & Fiscal Compliance Entity",
)
async def create_entity(
    data: AuditComplianceEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await AuditComplianceService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=AuditComplianceEntityResponse,
    summary="Get Immutable Audit & Fiscal Compliance Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AuditComplianceService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[AuditComplianceEntityResponse],
    summary="List Immutable Audit & Fiscal Compliance Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await AuditComplianceService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=AuditComplianceRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Immutable Audit & Fiscal Compliance",
)
async def post_record(
    entity_id: str,
    data: AuditComplianceRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await AuditComplianceService.record_transaction(db, data, user_id=current_user.id)
