"""
Kitchen Equipment Preventive Maintenance - Business Intelligence & Executive Analytics Report Generator
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class ExecutiveKpiReport:
    report_title: str
    generated_at: datetime
    organization_id: str
    branch_id: Optional[str]
    total_entities: int
    gross_volume: float
    average_unit_rate: float
    efficiency_index: float
    trend_direction: str
    period_breakdown: List[Dict[str, Any]]


class AssetMaintenanceReportingEngine:
    """Generates analytical reports, trend projections, and management summaries for Kitchen Equipment Preventive Maintenance."""

    @staticmethod
    def generate_executive_summary(
        organization_id: str,
        branch_id: Optional[str],
        entities: List[Dict[str, Any]],
        historical_records: List[Dict[str, Any]],
    ) -> ExecutiveKpiReport:
        total_count = len(entities)
        gross_vol = sum(e.get("base_value", 0.0) for e in entities)
        avg_rate = (sum(e.get("rate_factor", 1.0) for e in entities) / total_count) if total_count > 0 else 1.0
        
        # Calculate periodic distribution
        period_data: Dict[str, float] = {}
        for rec in historical_records:
            date_str = rec.get("performed_at", datetime.now(timezone.utc).isoformat())[:10]
            period_data[date_str] = period_data.get(date_str, 0.0) + rec.get("total_amount", 0.0)

        breakdown_list = [{"date": k, "volume": round(v, 2)} for k, v in sorted(period_data.items())]

        return ExecutiveKpiReport(
            report_title="Kitchen Equipment Preventive Maintenance Executive Summary",
            generated_at=datetime.now(timezone.utc),
            organization_id=organization_id,
            branch_id=branch_id,
            total_entities=total_count,
            gross_volume=round(gross_vol, 2),
            average_unit_rate=round(avg_rate, 3),
            efficiency_index=round(min(100.0, avg_rate * 92.5), 1),
            trend_direction="GROWTH" if avg_rate >= 1.0 else "STABLE",
            period_breakdown=breakdown_list,
        )
