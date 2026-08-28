from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.tables.schemas import (
    FloorCreate,
    FloorResponse,
    SectionCreate,
    SectionResponse,
    TableCreate,
    TableResponse,
    TableUpdateStatus,
)
from app.domains.tables.services import TableService

router = APIRouter(prefix="/tables", tags=["Floor & Table Management"])


@router.post("/floors", response_model=FloorResponse, status_code=status.HTTP_201_CREATED)
async def create_floor(
    data: FloorCreate,
    current_user: User = Depends(require_permission("table.manage")),
    db: AsyncSession = Depends(get_db),
):
    floor = await TableService.create_floor(db, data)
    return FloorResponse.model_validate(floor)


@router.get("/floors", response_model=List[FloorResponse])
async def list_floors(
    branch_id: str,
    current_user: User = Depends(require_permission("table.view")),
    db: AsyncSession = Depends(get_db),
):
    floors = await TableService.list_floors(db, branch_id)
    return [FloorResponse.model_validate(f) for f in floors]


@router.post("/sections", response_model=SectionResponse, status_code=status.HTTP_201_CREATED)
async def create_section(
    data: SectionCreate,
    current_user: User = Depends(require_permission("table.manage")),
    db: AsyncSession = Depends(get_db),
):
    section = await TableService.create_section(db, data)
    return SectionResponse.model_validate(section)


@router.post("", response_model=TableResponse, status_code=status.HTTP_201_CREATED)
async def create_table(
    data: TableCreate,
    current_user: User = Depends(require_permission("table.manage")),
    db: AsyncSession = Depends(get_db),
):
    table = await TableService.create_table(db, data)
    return TableResponse.model_validate(table)


@router.patch("/{table_id}/status", response_model=TableResponse)
async def update_table_status(
    table_id: str,
    status_data: TableUpdateStatus,
    current_user: User = Depends(require_permission("table.view")),
    db: AsyncSession = Depends(get_db),
):
    table = await TableService.update_table_status(db, table_id, status_data)
    return TableResponse.model_validate(table)


@router.get("", response_model=List[TableResponse])
async def list_tables(
    branch_id: str,
    current_user: User = Depends(require_permission("table.view")),
    db: AsyncSession = Depends(get_db),
):
    tables = await TableService.list_tables(db, branch_id)
    return [TableResponse.model_validate(t) for t in tables]
