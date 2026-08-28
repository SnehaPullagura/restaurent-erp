from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.procurement.schemas import (
    GrnCreate,
    GrnResponse,
    PurchaseOrderCreate,
    PurchaseOrderResponse,
    SupplierCreate,
    SupplierResponse,
)
from app.domains.procurement.services import ProcurementService

router = APIRouter(prefix="/procurement", tags=["Procurement & Suppliers"])


@router.post("/suppliers", response_model=SupplierResponse, status_code=status.HTTP_201_CREATED)
async def create_supplier(
    data: SupplierCreate,
    current_user: User = Depends(require_permission("supplier.manage")),
    db: AsyncSession = Depends(get_db),
):
    supplier = await ProcurementService.create_supplier(db, data)
    return SupplierResponse.model_validate(supplier)


@router.get("/suppliers", response_model=List[SupplierResponse])
async def list_suppliers(
    org_id: str,
    current_user: User = Depends(require_permission("supplier.manage")),
    db: AsyncSession = Depends(get_db),
):
    suppliers = await ProcurementService.list_suppliers(db, org_id)
    return [SupplierResponse.model_validate(s) for s in suppliers]


@router.post("/purchase-orders", response_model=PurchaseOrderResponse, status_code=status.HTTP_201_CREATED)
async def create_purchase_order(
    data: PurchaseOrderCreate,
    current_user: User = Depends(require_permission("purchase.create")),
    db: AsyncSession = Depends(get_db),
):
    po = await ProcurementService.create_purchase_order(db, data)
    return PurchaseOrderResponse.model_validate(po)


@router.get("/purchase-orders", response_model=List[PurchaseOrderResponse])
async def list_purchase_orders(
    branch_id: str,
    current_user: User = Depends(require_permission("purchase.create")),
    db: AsyncSession = Depends(get_db),
):
    pos = await ProcurementService.list_purchase_orders(db, branch_id)
    return [PurchaseOrderResponse.model_validate(p) for p in pos]


@router.post("/goods-receipt", response_model=GrnResponse, status_code=status.HTTP_201_CREATED)
async def process_goods_receipt(
    data: GrnCreate,
    current_user: User = Depends(require_permission("purchase.approve")),
    db: AsyncSession = Depends(get_db),
):
    grn = await ProcurementService.process_goods_receipt(db, data, user_id=current_user.id)
    return GrnResponse.model_validate(grn)
