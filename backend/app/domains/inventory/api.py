from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.inventory.schemas import (
    StockBalanceResponse,
    StockLedgerEntryResponse,
    WarehouseCreate,
    WarehouseResponse,
    WastageRecordCreate,
    WastageRecordResponse,
)
from app.domains.inventory.services import InventoryService

router = APIRouter(prefix="/inventory", tags=["Inventory & Wastage"])


@router.post("/warehouses", response_model=WarehouseResponse, status_code=status.HTTP_201_CREATED)
async def create_warehouse(
    data: WarehouseCreate,
    current_user: User = Depends(require_permission("inventory.view")),
    db: AsyncSession = Depends(get_db),
):
    wh = await InventoryService.create_warehouse(db, data)
    return WarehouseResponse.model_validate(wh)


@router.get("/warehouses", response_model=List[WarehouseResponse])
async def list_warehouses(
    branch_id: str,
    current_user: User = Depends(require_permission("inventory.view")),
    db: AsyncSession = Depends(get_db),
):
    warehouses = await InventoryService.list_warehouses(db, branch_id)
    return [WarehouseResponse.model_validate(w) for w in warehouses]


@router.get("/balances", response_model=List[StockBalanceResponse])
async def list_stock_balances(
    branch_id: str,
    current_user: User = Depends(require_permission("inventory.view")),
    db: AsyncSession = Depends(get_db),
):
    balances = await InventoryService.list_stock_balances(db, branch_id)
    return [StockBalanceResponse.model_validate(b) for b in balances]


@router.get("/ledger", response_model=List[StockLedgerEntryResponse])
async def list_stock_ledger(
    branch_id: str,
    current_user: User = Depends(require_permission("inventory.view")),
    db: AsyncSession = Depends(get_db),
):
    entries = await InventoryService.list_ledger_entries(db, branch_id)
    return [StockLedgerEntryResponse.model_validate(e) for e in entries]


@router.post("/wastage", response_model=WastageRecordResponse, status_code=status.HTTP_201_CREATED)
async def record_wastage(
    data: WastageRecordCreate,
    current_user: User = Depends(require_permission("inventory.adjust")),
    db: AsyncSession = Depends(get_db),
):
    wastage = await InventoryService.record_wastage(db, data, user_id=current_user.id)
    return WastageRecordResponse.model_validate(wastage)
