from typing import List, Optional
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.orders.schemas import ApplyDiscountRequest, OrderCreate, OrderResponse
from app.domains.orders.services import OrderService

router = APIRouter(prefix="/orders", tags=["Order Lifecycle Management"])


@router.post("", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def create_order(
    data: OrderCreate,
    current_user: User = Depends(require_permission("order.create")),
    db: AsyncSession = Depends(get_db),
):
    order = await OrderService.create_order(db, data, user_id=current_user.id)
    return OrderResponse.model_validate(order)


@router.get("", response_model=List[OrderResponse])
async def list_orders(
    branch_id: str,
    status: Optional[str] = None,
    current_user: User = Depends(require_permission("order.create")),
    db: AsyncSession = Depends(get_db),
):
    orders = await OrderService.list_orders(db, branch_id=branch_id, status_filter=status)
    return [OrderResponse.model_validate(o) for o in orders]


@router.get("/{order_id}", response_model=OrderResponse)
async def get_order(
    order_id: str,
    current_user: User = Depends(require_permission("order.create")),
    db: AsyncSession = Depends(get_db),
):
    order = await OrderService.get_order(db, order_id)
    return OrderResponse.model_validate(order)


@router.patch("/{order_id}/status", response_model=OrderResponse)
async def update_order_status(
    order_id: str,
    new_status: str,
    current_user: User = Depends(require_permission("order.update")),
    db: AsyncSession = Depends(get_db),
):
    order = await OrderService.update_order_status(db, order_id, new_status, user_id=current_user.id)
    return OrderResponse.model_validate(order)


@router.post("/{order_id}/discount", response_model=OrderResponse)
async def apply_discount(
    order_id: str,
    data: ApplyDiscountRequest,
    current_user: User = Depends(require_permission("order.discount")),
    db: AsyncSession = Depends(get_db),
):
    order = await OrderService.apply_discount(db, order_id, data)
    return OrderResponse.model_validate(order)
