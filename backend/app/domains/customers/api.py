from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.customers.schemas import (
    CustomerCreate,
    CustomerResponse,
    ReservationCreate,
    ReservationResponse,
)
from app.domains.customers.services import CustomerService
from app.domains.identity.models import User

router = APIRouter(prefix="/customers", tags=["Customer CRM & Loyalty"])


@router.post("", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
async def create_customer(
    data: CustomerCreate,
    current_user: User = Depends(require_permission("customer.manage")),
    db: AsyncSession = Depends(get_db),
):
    customer = await CustomerService.create_customer(db, data)
    return CustomerResponse.model_validate(customer)


@router.get("", response_model=List[CustomerResponse])
async def list_customers(
    org_id: str,
    current_user: User = Depends(require_permission("customer.view")),
    db: AsyncSession = Depends(get_db),
):
    customers = await CustomerService.list_customers(db, org_id)
    return [CustomerResponse.model_validate(c) for c in customers]


# Reservations Sub-router
reservations_router = APIRouter(prefix="/reservations", tags=["Table Reservations"])


@reservations_router.post("", response_model=ReservationResponse, status_code=status.HTTP_201_CREATED)
async def create_reservation(
    data: ReservationCreate,
    current_user: User = Depends(require_permission("table.view")),
    db: AsyncSession = Depends(get_db),
):
    res = await CustomerService.create_reservation(db, data)
    return ReservationResponse.model_validate(res)


@reservations_router.get("", response_model=List[ReservationResponse])
async def list_reservations(
    branch_id: str,
    current_user: User = Depends(require_permission("table.view")),
    db: AsyncSession = Depends(get_db),
):
    reservations = await CustomerService.list_reservations(db, branch_id)
    return [ReservationResponse.model_validate(r) for r in reservations]
