from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import ConflictException, NotFoundException
from app.domains.customers.models import Customer, LoyaltyAccount, LoyaltyTransaction, Reservation
from app.domains.customers.schemas import CustomerCreate, ReservationCreate


class CustomerService:
    @staticmethod
    async def create_customer(db: AsyncSession, data: CustomerCreate) -> Customer:
        # Check unique phone
        existing = await db.execute(
            select(Customer).where(
                Customer.organization_id == data.organization_id,
                Customer.phone == data.phone,
                Customer.is_deleted == False,
            )
        )
        if existing.scalar_one_or_none():
            raise ConflictException(f"Customer with phone '{data.phone}' already exists")

        customer = Customer(
            organization_id=data.organization_id,
            first_name=data.first_name,
            last_name=data.last_name,
            phone=data.phone,
            email=data.email,
            dietary_preferences=data.dietary_preferences,
            is_active=data.is_active,
        )
        db.add(customer)
        await db.flush()

        # Initialize loyalty account (SILVER tier with 50 welcome points)
        loyalty = LoyaltyAccount(
            customer_id=customer.id,
            organization_id=data.organization_id,
            tier="SILVER",
            total_points_earned=50,
            current_points_balance=50,
            total_points_redeemed=0,
        )
        db.add(loyalty)
        await db.flush()

        txn = LoyaltyTransaction(
            loyalty_account_id=loyalty.id,
            transaction_type="BONUS",
            points=50,
            balance_after=50,
            notes="Welcome bonus points upon registration",
        )
        db.add(txn)

        await db.commit()
        query = (
            select(Customer)
            .options(selectinload(Customer.loyalty_account))
            .where(Customer.id == customer.id)
        )
        res = await db.execute(query)
        return res.scalar_one()

    @staticmethod
    async def list_customers(db: AsyncSession, org_id: str) -> List[Customer]:
        query = (
            select(Customer)
            .options(selectinload(Customer.loyalty_account))
            .where(Customer.organization_id == org_id, Customer.is_deleted == False)
            .order_by(Customer.total_spent.desc())
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_reservation(db: AsyncSession, data: ReservationCreate) -> Reservation:
        reservation = Reservation(
            branch_id=data.branch_id,
            customer_id=data.customer_id,
            table_id=data.table_id,
            guest_name=data.guest_name,
            guest_phone=data.guest_phone,
            party_size=data.party_size,
            reservation_time=data.reservation_time,
            duration_minutes=data.duration_minutes,
            special_requests=data.special_requests,
            status=data.status,
        )
        db.add(reservation)
        await db.commit()
        await db.refresh(reservation)
        return reservation

    @staticmethod
    async def list_reservations(db: AsyncSession, branch_id: str) -> List[Reservation]:
        query = (
            select(Reservation)
            .where(Reservation.branch_id == branch_id, Reservation.is_deleted == False)
            .order_by(Reservation.reservation_time.asc())
        )
        result = await db.execute(query)
        return list(result.scalars().all())
