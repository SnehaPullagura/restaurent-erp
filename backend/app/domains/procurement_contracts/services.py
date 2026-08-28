"""
Procurement Contracts & 3-Way Matching - Business Logic & Domain Engine Services
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
import hashlib
import json
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple, Any
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.exceptions import BadRequestException, ConflictException, NotFoundException
from app.domains.procurement_contracts.models import (
    ProcurementContractsEntity,
    ProcurementContractsRecord,
    ProcurementContractsAuditLog,
)
from app.domains.procurement_contracts.schemas import (
    ProcurementContractsEntityCreate,
    ProcurementContractsEntityUpdate,
    ProcurementContractsRecordCreate,
)


class ProcurementContractsService:
    """Enterprise service orchestrating Procurement Contracts & 3-Way Matching business operations."""

    @staticmethod
    def compute_security_hash(payload: Dict[str, Any]) -> str:
        serialized = json.dumps(payload, sort_keys=True, default=str)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    @staticmethod
    async def create_entity(
        db: AsyncSession, data: ProcurementContractsEntityCreate, user_id: Optional[str] = None
    ) -> ProcurementContractsEntity:
        query = select(ProcurementContractsEntity).where(
            ProcurementContractsEntity.organization_id == data.organization_id,
            ProcurementContractsEntity.code == data.code.upper(),
            ProcurementContractsEntity.is_deleted == False,
        )
        res = await db.execute(query)
        if res.scalar_one_or_none():
            raise ConflictException(f"Entity with code '{data.code}' already exists in organization")

        entity = ProcurementContractsEntity(
            organization_id=data.organization_id,
            branch_id=data.branch_id,
            code=data.code.upper(),
            name=data.name,
            description=data.description,
            category=data.category.upper(),
            base_value=data.base_value,
            rate_factor=data.rate_factor,
            variance_threshold=data.variance_threshold,
            configuration_json=data.configuration_json,
            metadata_json=data.metadata_json,
            is_active=data.is_active,
            status="ACTIVE",
        )
        db.add(entity)
        await db.flush()

        audit_payload = {
            "action": "CREATE",
            "entity_id": entity.id,
            "code": entity.code,
            "name": entity.name,
            "created_by": user_id,
        }
        audit = ProcurementContractsAuditLog(
            entity_id=entity.id,
            event_name="procurement_contracts_CREATED",
            previous_state={},
            new_state=audit_payload,
            checksum_hash=ProcurementContractsService.compute_security_hash(audit_payload),
        )
        db.add(audit)
        await db.commit()

        return await ProcurementContractsService.get_entity(db, entity.id)

    @staticmethod
    async def get_entity(db: AsyncSession, entity_id: str) -> ProcurementContractsEntity:
        query = (
            select(ProcurementContractsEntity)
            .options(
                selectinload(ProcurementContractsEntity.records),
                selectinload(ProcurementContractsEntity.logs),
            )
            .where(
                ProcurementContractsEntity.id == entity_id,
                ProcurementContractsEntity.is_deleted == False,
            )
        )
        res = await db.execute(query)
        entity = res.scalar_one_or_none()
        if not entity:
            raise NotFoundException("ProcurementContractsEntity", entity_id)
        return entity

    @staticmethod
    async def list_entities(
        db: AsyncSession, organization_id: str, branch_id: Optional[str] = None, category: Optional[str] = None
    ) -> List[ProcurementContractsEntity]:
        query = (
            select(ProcurementContractsEntity)
            .options(selectinload(ProcurementContractsEntity.records))
            .where(
                ProcurementContractsEntity.organization_id == organization_id,
                ProcurementContractsEntity.is_deleted == False,
            )
            .order_by(ProcurementContractsEntity.created_at.desc())
        )
        if branch_id:
            query = query.where(
                (ProcurementContractsEntity.branch_id == branch_id)
                | (ProcurementContractsEntity.branch_id == None)
            )
        if category:
            query = query.where(ProcurementContractsEntity.category == category.upper())

        res = await db.execute(query)
        return list(res.scalars().all())

    @staticmethod
    async def record_transaction(
        db: AsyncSession, data: ProcurementContractsRecordCreate, user_id: Optional[str] = None
    ) -> ProcurementContractsRecord:
        entity = await ProcurementContractsService.get_entity(db, data.entity_id)
        
        gross_total = round(data.quantity * data.unit_price, 2)
        net_val = round(gross_total + data.tax_amount, 2)

        record = ProcurementContractsRecord(
            entity_id=entity.id,
            branch_id=data.branch_id,
            transaction_reference=data.transaction_reference,
            action_type=data.action_type.upper(),
            quantity=data.quantity,
            unit_price=data.unit_price,
            total_amount=gross_total,
            tax_amount=data.tax_amount,
            net_amount=net_val,
            notes=data.notes,
            performed_by_id=user_id,
        )
        db.add(record)
        
        entity.version += 1
        entity.base_value = round(entity.base_value + net_val, 2)

        await db.commit()
        await db.refresh(record)
        return record
