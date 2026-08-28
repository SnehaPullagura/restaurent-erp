"""
Export Reporting & PDF/Excel Workbooks - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.export_reporting.schemas import (
    ExportReportingEntityCreate,
    ExportReportingEntityResponse,
    ExportReportingRecordCreate,
    ExportReportingRecordResponse,
)
from app.domains.export_reporting.services import ExportReportingService

router = APIRouter(prefix="/export-reporting", tags=["Export Reporting & PDF/Excel Workbooks"])


@router.post(
    "",
    response_model=ExportReportingEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Export Reporting & PDF/Excel Workbooks Entity",
)
async def create_entity(
    data: ExportReportingEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await ExportReportingService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=ExportReportingEntityResponse,
    summary="Get Export Reporting & PDF/Excel Workbooks Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await ExportReportingService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[ExportReportingEntityResponse],
    summary="List Export Reporting & PDF/Excel Workbooks Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await ExportReportingService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=ExportReportingRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Export Reporting & PDF/Excel Workbooks",
)
async def post_record(
    entity_id: str,
    data: ExportReportingRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await ExportReportingService.record_transaction(db, data, user_id=current_user.id)
