"""
Voice AI Drive-thru & Phone Ordering - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.voice_ai_ordering.schemas import (
    VoiceAiOrderingEntityCreate,
    VoiceAiOrderingEntityResponse,
    VoiceAiOrderingRecordCreate,
    VoiceAiOrderingRecordResponse,
)
from app.domains.voice_ai_ordering.services import VoiceAiOrderingService

router = APIRouter(prefix="/voice-ai-ordering", tags=["Voice AI Drive-thru & Phone Ordering"])


@router.post(
    "",
    response_model=VoiceAiOrderingEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Voice AI Drive-thru & Phone Ordering Entity",
)
async def create_entity(
    data: VoiceAiOrderingEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await VoiceAiOrderingService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=VoiceAiOrderingEntityResponse,
    summary="Get Voice AI Drive-thru & Phone Ordering Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await VoiceAiOrderingService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[VoiceAiOrderingEntityResponse],
    summary="List Voice AI Drive-thru & Phone Ordering Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await VoiceAiOrderingService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=VoiceAiOrderingRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Voice AI Drive-thru & Phone Ordering",
)
async def post_record(
    entity_id: str,
    data: VoiceAiOrderingRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await VoiceAiOrderingService.record_transaction(db, data, user_id=current_user.id)
