"""
Guest Feedback & Multi-Channel Reviews - REST API Endpoints
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import require_permission
from app.domains.identity.models import User
from app.domains.feedback_reviews.schemas import (
    FeedbackReviewsEntityCreate,
    FeedbackReviewsEntityResponse,
    FeedbackReviewsRecordCreate,
    FeedbackReviewsRecordResponse,
)
from app.domains.feedback_reviews.services import FeedbackReviewsService

router = APIRouter(prefix="/feedback-reviews", tags=["Guest Feedback & Multi-Channel Reviews"])


@router.post(
    "",
    response_model=FeedbackReviewsEntityResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new Guest Feedback & Multi-Channel Reviews Entity",
)
async def create_entity(
    data: FeedbackReviewsEntityCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.manage")),
):
    return await FeedbackReviewsService.create_entity(db, data, user_id=current_user.id)


@router.get(
    "/{entity_id}",
    response_model=FeedbackReviewsEntityResponse,
    summary="Get Guest Feedback & Multi-Channel Reviews Entity by ID",
)
async def get_entity(
    entity_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await FeedbackReviewsService.get_entity(db, entity_id)


@router.get(
    "",
    response_model=List[FeedbackReviewsEntityResponse],
    summary="List Guest Feedback & Multi-Channel Reviews Entities",
)
async def list_entities(
    organization_id: str = Query(...),
    branch_id: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("org.view")),
):
    return await FeedbackReviewsService.list_entities(
        db, organization_id=organization_id, branch_id=branch_id, category=category
    )


@router.post(
    "/{entity_id}/records",
    response_model=FeedbackReviewsRecordResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Post transactional record for Guest Feedback & Multi-Channel Reviews",
)
async def post_record(
    entity_id: str,
    data: FeedbackReviewsRecordCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_permission("order.update")),
):
    data.entity_id = entity_id
    return await FeedbackReviewsService.record_transaction(db, data, user_id=current_user.id)
