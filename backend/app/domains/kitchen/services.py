import random
from datetime import datetime, timezone
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import NotFoundException
from app.domains.kitchen.models import KitchenStation, KotItem, KotTicket
from app.domains.kitchen.schemas import BumpTicketRequest, KitchenStationCreate, KotTicketCreate


class KitchenService:
    @staticmethod
    def _generate_kot_number() -> str:
        return f"KOT-{random.randint(1000, 9999)}"

    @staticmethod
    async def create_station(db: AsyncSession, data: KitchenStationCreate) -> KitchenStation:
        station = KitchenStation(
            branch_id=data.branch_id,
            name=data.name,
            code=data.code.upper(),
            description=data.description,
            is_active=data.is_active,
        )
        db.add(station)
        await db.commit()
        await db.refresh(station)
        return station

    @staticmethod
    async def list_stations(db: AsyncSession, branch_id: str) -> List[KitchenStation]:
        query = select(KitchenStation).where(KitchenStation.branch_id == branch_id, KitchenStation.is_deleted == False)
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_kot_ticket(db: AsyncSession, data: KotTicketCreate) -> KotTicket:
        kot = KotTicket(
            order_id=data.order_id,
            branch_id=data.branch_id,
            station_id=data.station_id,
            kot_number=KitchenService._generate_kot_number(),
            table_name=data.table_name,
            server_name=data.server_name,
            priority=data.priority,
            status="NEW",
            target_prep_time_minutes=data.target_prep_time_minutes,
        )
        db.add(kot)
        await db.flush()

        for item_data in data.items:
            kot_item = KotItem(
                kot_ticket_id=kot.id,
                order_item_id=item_data.order_item_id,
                name=item_data.name,
                quantity=item_data.quantity,
                modifiers_text=item_data.modifiers_text,
                special_instructions=item_data.special_instructions,
                status="PENDING",
            )
            db.add(kot_item)

        await db.commit()
        query = select(KotTicket).options(selectinload(KotTicket.items)).where(KotTicket.id == kot.id)
        res = await db.execute(query)
        return res.scalar_one()

    @staticmethod
    async def bump_ticket(db: AsyncSession, ticket_id: str, data: BumpTicketRequest) -> KotTicket:
        query = select(KotTicket).options(selectinload(KotTicket.items)).where(KotTicket.id == ticket_id)
        res = await db.execute(query)
        ticket = res.scalar_one_or_none()
        if not ticket:
            raise NotFoundException("KotTicket", ticket_id)

        ticket.status = data.new_status

        now = datetime.now(timezone.utc)
        if data.new_status == "PREPARING" and not ticket.started_at:
            ticket.started_at = now
            for item in ticket.items:
                item.status = "PREPARING"
        elif data.new_status == "READY":
            ticket.ready_at = now
            for item in ticket.items:
                item.status = "READY"
        elif data.new_status == "SERVED":
            ticket.served_at = now

        await db.commit()
        await db.refresh(ticket)
        return ticket

    @staticmethod
    async def list_kds_queue(db: AsyncSession, branch_id: str, station_id: Optional[str] = None) -> List[KotTicket]:
        query = (
            select(KotTicket)
            .options(selectinload(KotTicket.items), selectinload(KotTicket.station))
            .where(
                KotTicket.branch_id == branch_id,
                KotTicket.status.in_(["NEW", "ACCEPTED", "PREPARING", "READY"]),
                KotTicket.is_deleted == False,
            )
            .order_by(KotTicket.created_at.asc())
        )
        if station_id:
            query = query.where(KotTicket.station_id == station_id)

        result = await db.execute(query)
        return list(result.scalars().all())
