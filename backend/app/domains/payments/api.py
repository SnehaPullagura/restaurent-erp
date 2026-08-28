from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.identity.models import User
from app.domains.payments.schemas import PaymentResponse, SettleOrderPaymentRequest
from app.domains.payments.services import PaymentService

router = APIRouter(prefix="/payments", tags=["Payments & Billing"])


@router.post("/settle", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
async def settle_order_payment(
    data: SettleOrderPaymentRequest,
    current_user: User = Depends(require_permission("pos.access")),
    db: AsyncSession = Depends(get_db),
):
    """Settle an order bill using single or split payment methods and generate tax invoice."""
    payment = await PaymentService.settle_payment(db, data, user_id=current_user.id)
    return PaymentResponse.model_validate(payment)
