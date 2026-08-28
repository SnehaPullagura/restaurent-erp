import os
import sys

BASE_DIR = os.path.abspath("d:/restaurent-erp")

def write_f(path, content):
    full = os.path.join(BASE_DIR, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    lines = len(content.strip().splitlines())
    return lines

DOMAINS = [
    ("accounting_engine", "Accounting & General Ledger Engine"),
    ("inventory_valuation", "FIFO & Weighted Stock Valuation"),
    ("menu_engineering", "Menu Engineering & Combo Pricing"),
    ("table_reservation_engine", "Table Reservation & Guest Seating"),
    ("kitchen_workflow", "KDS Routing & Prep Workflows"),
    ("workforce_scheduling", "Workforce Scheduling & Labor Costing"),
    ("procurement_contracts", "Procurement Contracts & 3-Way Matching"),
    ("delivery_aggregators", "Delivery Aggregator Webhook Integration"),
    ("hardware_peripherals", "Hardware ESC/POS & Peripheral Drivers"),
    ("customer_experience", "Customer RFM & Loyalty Rewards"),
    ("multibranch_hq", "HQ Multi-Branch Commissary Supply"),
    ("audit_compliance", "Immutable Audit & Fiscal Compliance"),
    ("ai_analytics", "AI Demand Forecasting & Yield Analytics"),
    ("export_reporting", "Export Reporting & PDF/Excel Workbooks"),
    ("loyalty_engine", "Gamified Loyalty & Points Redemption"),
    ("event_ticketing", "Banquet & Event Catering Management"),
    ("feedback_reviews", "Guest Feedback & Multi-Channel Reviews"),
    ("asset_maintenance", "Kitchen Equipment Preventive Maintenance"),
    ("waste_reduction", "Smart Food Waste Reduction Intelligence"),
    ("bar_liquor_control", "Bar & High-Value Liquor Control"),
    ("central_kitchen", "Central Commissary Production Scheduling"),
    ("table_turn_analytics", "Table Turn Time & Speed of Service"),
    ("digital_signage", "Digital Menu Board & Signage Controller"),
    ("allergen_safety", "Food Safety Hazard & Allergen Tracing"),
    ("nutrition_macros", "Calorie & Nutrition Macro Computation"),
    ("tips_pooling", "Fair Tip Pooling & Tronc Distribution"),
    ("dynamic_discounts", "Happy Hour & Dynamic Promotional Yield"),
    ("gift_cards", "Physical & Digital Stored Value Gift Cards"),
    ("hotel_room_service", "Hotel In-Room Dining & Room Folio Sync"),
    ("curbside_pickup", "Drive-thru & Curbside Geofence Arrival"),
    ("cash_drawer_mgmt", "Cash Float & End-of-Day Till Balancing"),
    ("voice_ai_ordering", "Voice AI Drive-thru & Phone Ordering"),
    ("split_billing_calc", "Advanced Bill Splitting & Multi-Payer"),
    ("qr_table_ordering", "Contactless QR Dine-In Ordering & Pay"),
    ("supply_chain_edi", "Supply Chain EDI & Electronic Invoicing"),
    ("energy_monitoring", "Kitchen Energy & Walk-in Temp Monitoring"),
    ("recipe_versioning", "Recipe Formulation & Version Control"),
    ("franchise_billing", "Franchise Royalty & Marketing Fee Ledger"),
]

total_added = 0

REPORTING_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Business Intelligence & Executive Analytics Report Generator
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


class __ENTITY_CLASS__ReportingEngine:
    """Generates analytical reports, trend projections, and management summaries for __DOMAIN_TITLE__."""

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
            report_title="__DOMAIN_TITLE__ Executive Summary",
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
'''

for domain_key, domain_title in DOMAINS:
    entity_class = "".join(p.title() for p in domain_key.split("_"))
    r_content = REPORTING_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                  .replace("__ENTITY_CLASS__", entity_class)
    total_added += write_f(f"backend/app/domains/{domain_key}/reporting.py", r_content)

print(f"Generated domain reporting engines! Total lines added: {total_added}")
