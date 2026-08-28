from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import NotFoundException
from app.domains.tables.models import DiningTable, Floor, Section, TableSession
from app.domains.tables.schemas import FloorCreate, SectionCreate, TableCreate, TableUpdateStatus


class TableService:
    @staticmethod
    async def create_floor(db: AsyncSession, data: FloorCreate) -> Floor:
        floor = Floor(branch_id=data.branch_id, name=data.name, level_number=data.level_number, is_active=data.is_active)
        db.add(floor)
        await db.commit()
        await db.refresh(floor)
        return floor

    @staticmethod
    async def list_floors(db: AsyncSession, branch_id: str) -> List[Floor]:
        query = (
            select(Floor)
            .options(selectinload(Floor.sections).selectinload(Section.tables))
            .where(Floor.branch_id == branch_id, Floor.is_deleted == False)
            .order_by(Floor.level_number)
        )
        result = await db.execute(query)
        return list(result.scalars().all())

    @staticmethod
    async def create_section(db: AsyncSession, data: SectionCreate) -> Section:
        section = Section(
            floor_id=data.floor_id,
            name=data.name,
            is_outdoor=data.is_outdoor,
            is_smoking=data.is_smoking,
            is_active=data.is_active,
        )
        db.add(section)
        await db.commit()
        await db.refresh(section)
        return section

    @staticmethod
    async def create_table(db: AsyncSession, data: TableCreate) -> DiningTable:
        table = DiningTable(
            branch_id=data.branch_id,
            section_id=data.section_id,
            table_number=data.table_number,
            capacity=data.capacity,
            min_capacity=data.min_capacity,
            shape=data.shape,
            position_x=data.position_x,
            position_y=data.position_y,
            status=data.status,
            is_active=data.is_active,
            qr_code_url=f"/qr/table/{data.table_number}",
        )
        db.add(table)
        await db.commit()
        await db.refresh(table)
        return table

    @staticmethod
    async def update_table_status(db: AsyncSession, table_id: str, status_data: TableUpdateStatus) -> DiningTable:
        query = select(DiningTable).where(DiningTable.id == table_id, DiningTable.is_deleted == False)
        result = await db.execute(query)
        table = result.scalar_one_or_none()
        if not table:
            raise NotFoundException("DiningTable", table_id)

        table.status = status_data.status
        await db.commit()
        await db.refresh(table)
        return table

    @staticmethod
    async def list_tables(db: AsyncSession, branch_id: str) -> List[DiningTable]:
        query = select(DiningTable).where(DiningTable.branch_id == branch_id, DiningTable.is_deleted == False)
        result = await db.execute(query)
        return list(result.scalars().all())
