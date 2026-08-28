from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rbac import get_current_user, require_permission
from app.domains.analytics.schemas import (
    HourlySalesResponse,
    PmixReportResponse,
    TaxReportSummary,
)
from app.domains.analytics.services import AnalyticsService
from app.domains.identity.models import User

router = APIRouter(prefix="/analytics", tags=["Business Intelligence & Reports"])


@router.get("/pmix", response_model=PmixReportResponse)
async def get_pmix_report(
    branch_id: str,
    current_user: User = Depends(require_permission("reports.view")),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve Product Mix (PMIX) menu engineering matrix."""
    report = await AnalyticsService.get_pmix_report(db, branch_id)
    return report


@router.get("/hourly-sales", response_model=HourlySalesResponse)
async def get_hourly_sales(
    branch_id: str,
    current_user: User = Depends(require_permission("reports.view")),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve hourly sales velocity and labor productivity."""
    report = await AnalyticsService.get_hourly_sales(db, branch_id)
    return report


@router.get("/tax-summary", response_model=TaxReportSummary)
async def get_tax_summary(
    branch_id: str,
    current_user: User = Depends(require_permission("reports.view")),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve tax reconciliation summary (CGST / SGST breakdown)."""
    summary = await AnalyticsService.get_tax_summary(db, branch_id)
    return summary
