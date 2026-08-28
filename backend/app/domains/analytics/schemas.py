from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel


class PmixItemMetric(BaseModel):
    item_id: str
    item_name: str
    category: str
    units_sold: int
    total_revenue: float
    unit_cost: float
    total_cost: float
    total_margin: float
    margin_percentage: float
    classification: str  # STAR, PLOWHORSE, PUZZLE, DOG


class PmixReportResponse(BaseModel):
    branch_id: str
    total_units_sold: int
    total_sales_revenue: float
    average_item_margin: float
    items: List[PmixItemMetric] = []


class HourlySalesMetric(BaseModel):
    hour: str  # "12:00 PM", "01:00 PM"
    sales_amount: float
    orders_count: int
    labor_cost_ratio: float


class HourlySalesResponse(BaseModel):
    branch_id: str
    peak_hour: str
    total_day_sales: float
    hourly_breakdown: List[HourlySalesMetric] = []


class TaxReportSummary(BaseModel):
    branch_id: str
    taxable_amount: float
    cgst_amount: float
    sgst_amount: float
    total_tax_collected: float
    invoice_count: int
