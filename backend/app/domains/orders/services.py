import random
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.events import DomainEvent, event_bus
from app.core.exceptions import BadRequestException, NotFoundException
from app.domains.orders.models import Order, OrderItem, OrderItemModifier, OrderTimeline
from app.domains.orders.schemas import ApplyDiscountRequest, OrderCreate
from app.domains.tables.models import DiningTable


@dataclass
class OrderCreatedEvent(DomainEvent):
    order_id: str = ""
    branch_id: str = ""
    table_id: Optional[str] = None


@dataclass
class OrderCompletedEvent(DomainEvent):
    order_id: str = ""
    branch_id: str = ""
    total_payable: float = 0.0


class OrderService:
    @staticmethod
    def _generate_order_number() -> str:
        date_str = datetime.now(timezone.utc).strftime("%Y%m%d")
        rand_num = random.randint(1000, 9999)
        return f"ORD-{date_str}-{rand_num}"

    @staticmethod
    async def create_order(db: AsyncSession, data: OrderCreate, user_id: Optional[str] = None) -> Order:
        order_number = OrderService._generate_order_number()

        # Compute monetary sums
        subtotal_sum = 0.0
        tax_sum = 0.0

        order = Order(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            table_id=data.table_id,
            customer_id=data.customer_id,
            waiter_id=data.waiter_id,
            cashier_id=user_id,
            order_number=order_number,
            service_type=data.service_type,
            status="CONFIRMED" if data.table_id or data.items else "DRAFT",
            guest_count=data.guest_count,
            notes=data.notes,
        )
        db.add(order)
        await db.flush()

        for item_data in data.items:
            # Line item subtotal
            base_item_subtotal = item_data.unit_price * item_data.quantity
            mod_subtotal = sum(m.unit_price * m.quantity for m in item_data.modifiers)
            line_subtotal = base_item_subtotal + mod_subtotal
            
            # Tax calculation (5% standard)
            tax_rate = 5.0
            line_tax = round((line_subtotal * tax_rate) / 100.0, 2)
            line_total = line_subtotal + line_tax

            subtotal_sum += line_subtotal
            tax_sum += line_tax

            order_item = OrderItem(
                order_id=order.id,
                menu_item_id=item_data.menu_item_id,
                variant_id=item_data.variant_id,
                name=item_data.name,
                unit_price=item_data.unit_price,
                quantity=item_data.quantity,
                subtotal=line_subtotal,
                tax_rate_percentage=tax_rate,
                tax_amount=line_tax,
                total_amount=line_total,
                course_sequence=item_data.course_sequence,
                special_instructions=item_data.special_instructions,
                status="KITCHEN_SENT" if order.status == "CONFIRMED" else "PENDING",
            )
            db.add(order_item)
            await db.flush()

            for mod_data in item_data.modifiers:
                mod_record = OrderItemModifier(
                    order_item_id=order_item.id,
                    modifier_id=mod_data.modifier_id,
                    name=mod_data.name,
                    unit_price=mod_data.unit_price,
                    quantity=mod_data.quantity,
                    total_price=mod_data.unit_price * mod_data.quantity,
                )
                db.add(mod_record)

        # Set final totals
        order.subtotal_amount = round(subtotal_sum, 2)
        order.tax_amount = round(tax_sum, 2)
        order.total_payable = round(subtotal_sum + tax_sum, 2)

        # Add timeline entry
        timeline = OrderTimeline(
            order_id=order.id,
            status=order.status,
            triggered_by_id=user_id,
            notes="Order initiated via POS Terminal",
        )
        db.add(timeline)

        # If table is assigned, mark table as OCCUPIED
        if data.table_id:
            table_stmt = select(DiningTable).where(DiningTable.id == data.table_id)
            table_res = await db.execute(table_stmt)
            table = table_res.scalar_one_or_none()
            if table:
                table.status = "OCCUPIED"

        await db.commit()

        # Publish event
        await event_bus.publish(OrderCreatedEvent(order_id=order.id, branch_id=order.branch_id, table_id=order.table_id))

        query = (
            select(Order)
            .options(
                selectinload(Order.items).selectinload(OrderItem.modifiers),
                selectinload(Order.timeline),
            )
            .where(Order.id == order.id)
        )
        res = await db.execute(query)
        return res.scalar_one()

    @staticmethod
    async def get_order(db: AsyncSession, order_id: str) -> Order:
        query = (
            select(Order)
            .options(
                selectinload(Order.items).selectinload(OrderItem.modifiers),
                selectinload(Order.timeline),
                selectinload(Order.payments),
            )
            .where(Order.id == order_id, Order.is_deleted == False)
        )
        res = await db.execute(query)
        order = res.scalar_one_or_none()
        if not order:
            raise NotFoundException("Order", order_id)
        return order

    @staticmethod
    async def list_orders(db: AsyncSession, branch_id: str, status_filter: Optional[str] = None) -> List[Order]:
        query = (
            select(Order)
            .options(
                selectinload(Order.items).selectinload(OrderItem.modifiers),
                selectinload(Order.timeline),
            )
            .where(Order.branch_id == branch_id, Order.is_deleted == False)
            .order_by(Order.created_at.desc())
        )
        if status_filter:
            query = query.where(Order.status == status_filter)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def update_order_status(db: AsyncSession, order_id: str, new_status: str, user_id: Optional[str] = None) -> Order:
        order = await OrderService.get_order(db, order_id)
        order.status = new_status

        if new_status == "COMPLETED":
            order.completed_at = datetime.now(timezone.utc)
            if order.table_id:
                t_stmt = select(DiningTable).where(DiningTable.id == order.table_id)
                t_res = await db.execute(t_stmt)
                tbl = t_res.scalar_one_or_none()
                if tbl:
                    tbl.status = "CLEANING"

        timeline = OrderTimeline(order_id=order.id, status=new_status, triggered_by_id=user_id)
        db.add(timeline)
        await db.commit()

        if new_status == "COMPLETED":
            await event_bus.publish(OrderCompletedEvent(order_id=order.id, branch_id=order.branch_id, total_payable=order.total_payable))

        return order

    @staticmethod
    async def apply_discount(db: AsyncSession, order_id: str, data: ApplyDiscountRequest) -> Order:
        order = await OrderService.get_order(db, order_id)
        if order.status in ["COMPLETED", "CANCELLED"]:
            raise BadRequestException("Cannot apply discount to closed order")

        order.discount_amount = round(data.discount_amount, 2)
        order.discount_reason = data.discount_reason
        order.total_payable = max(0.0, round(order.subtotal_amount - order.discount_amount + order.tax_amount, 2))

        await db.commit()
        return order
