"""
Delivery Aggregator Webhook Integration - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.delivery_aggregators.schemas import (
    DeliveryAggregatorsEntityCreate,
    DeliveryAggregatorsEntityResponse,
    DeliveryAggregatorsRecordCreate,
    DeliveryAggregatorsRecordResponse,
)
from app.domains.delivery_aggregators.services import DeliveryAggregatorsService

router = APIRouter(prefix="/delivery-aggregators", tags=["Delivery Aggregator Webhook Integration"])


@router.post(
    "",
    response_model=DeliveryAggregatorsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Delivery Aggregator Webhook Integration Entity",
)
async def create_entity(
    data: DeliveryAggregatorsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await DeliveryAggregatorsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=DeliveryAggregatorsEntityResponse,
    summary="Get Delivery Aggregator Webhook Integration Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await DeliveryAggregatorsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[DeliveryAggregatorsEntityResponse],
    summary="List Delivery Aggregator Webhook Integration Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await DeliveryAggregatorsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=DeliveryAggregatorsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Delivery Aggregator Webhook Integration",
)
async def post_record(
    entity_id: str,
    data: DeliveryAggregatorsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await DeliveryAggregatorsService.record_transaction(db, data, user_id=current_user.id)
