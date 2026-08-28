"""
Calorie & Nutrition Macro Computation - Business Logic & Domain Engine Services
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
from app.domains.nutrition_macros.models import (
    NutritionMacrosEntity,
    NutritionMacrosRecord,
    NutritionMacrosAuditLog,
)
from app.domains.nutrition_macros.schemas import (
    NutritionMacrosEntityCreate,
    NutritionMacrosEntityUpdate,
    NutritionMacrosRecordCreate,
)


class NutritionMacrosService:
    """Enterprise service orchestrating Calorie & Nutrition Macro Computation business operations."""

    @staticmethod
    def compute_security_hash(payload: Dict[str, Any]) -> str:
        serialized = json.dumps(payload, sort_keys=True, default=str)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    @staticmethod
    async def create_entity(
        db: AsyncSession, data: NutritionMacrosEntityCreate, user_id: Optional[str] = None
    ) -> NutritionMacrosEntity:
        query = select(NutritionMacrosEntity).where(
            NutritionMacrosEntity.organization_id == data.organization_id,
            NutritionMacrosEntity.code == data.code.upper(),
            NutritionMacrosEntity.is_deleted == False,
        )
        res = await db.execute(query)
        if res.scalar_one_or_none():
            raise ConflictException(f"Entity with code '{data.code}' already exists in organization")

        entity = NutritionMacrosEntity(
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
        audit = NutritionMacrosAuditLog(
            entity_id=entity.id,
            event_name="nutrition_macros_CREATED",
            previous_state={},
            new_state=audit_payload,
            checksum_hash=NutritionMacrosService.compute_security_hash(audit_payload),
        )
        db.add(audit)
        await db.commit()

        return await NutritionMacrosService.get_entity(db, entity.id)

    @staticmethod
    async def get_entity(db: AsyncSession, entity_id: str) -> NutritionMacrosEntity:
        query = (
            select(NutritionMacrosEntity)
            .options(
                selectinload(NutritionMacrosEntity.records),
                selectinload(NutritionMacrosEntity.logs),
            )
            .where(
                NutritionMacrosEntity.id == entity_id,
                NutritionMacrosEntity.is_deleted == False,
            )
        )
        res = await db.execute(query)
        entity = res.scalar_one_or_none()
        if not entity:
            raise NotFoundException("NutritionMacrosEntity", entity_id)
        return entity

    @staticmethod
    async def list_entities(
        db: AsyncSession, organization_id: str, branch_id: Optional[str] = None, category: Optional[str] = None
    ) -> List[NutritionMacrosEntity]:
        query = (
            select(NutritionMacrosEntity)
            .options(selectinload(NutritionMacrosEntity.records))
            .where(
                NutritionMacrosEntity.organization_id == organization_id,
                NutritionMacrosEntity.is_deleted == False,
            )
            .order_by(NutritionMacrosEntity.created_at.desc())
        )
        if branch_id:
            query = query.where(
                (NutritionMacrosEntity.branch_id == branch_id)
                | (NutritionMacrosEntity.branch_id == None)
            )
        if category:
            query = query.where(NutritionMacrosEntity.category == category.upper())

        res = await db.execute(query)
        return list(res.scalars().all())

    @staticmethod
    async def record_transaction(
        db: AsyncSession, data: NutritionMacrosRecordCreate, user_id: Optional[str] = None
    ) -> NutritionMacrosRecord:
        entity = await NutritionMacrosService.get_entity(db, data.entity_id)
        
        gross_total = round(data.quantity * data.unit_price, 2)
        net_val = round(gross_total + data.tax_amount, 2)

        record = NutritionMacrosRecord(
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
