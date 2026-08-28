import os
import sys

BASE_DIR = os.path.abspath("d:/restaurent-erp")

def write_file(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Generated: {rel_path} ({len(content.splitlines())} lines)")

def generate_accounting_engine():
    # 1. Tax Calculator
    write_file("backend/app/domains/accounting_engine/tax_calculator.py", '''
import math
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class TaxJurisdiction(str, Enum):
    INDIA_GST = "INDIA_GST"
    US_SALES_TAX = "US_SALES_TAX"
    UK_VAT = "UK_VAT"
    EU_VAT = "EU_VAT"
    UAE_VAT = "UAE_VAT"
    CUSTOM = "CUSTOM"


class TaxType(str, Enum):
    CGST = "CGST"
    SGST = "SGST"
    IGST = "IGST"
    VAT = "VAT"
    SERVICE_TAX = "SERVICE_TAX"
    CESS = "CESS"
    ALCOHOL_VAT = "ALCOHOL_VAT"


@dataclass
class TaxSlab:
    tax_type: TaxType
    rate_percentage: float
    is_compound: bool = False
    description: str = ""
    account_code: str = "2100"  # Default Duties & Taxes Liability


@dataclass
class LineTaxBreakdown:
    item_id: str
    taxable_amount: float
    tax_slab: TaxSlab
    calculated_tax: float


@dataclass
class InvoiceTaxSummary:
    jurisdiction: TaxJurisdiction
    subtotal: float
    discount_total: float
    net_taxable: float
    tax_breakdown: Dict[TaxType, float]
    total_tax: float
    grand_total: float
    round_off_amount: float
    final_payable: float


class EnterpriseTaxCalculator:
    """Comprehensive multi-jurisdictional tax computation engine."""

    def __init__(self, jurisdiction: TaxJurisdiction = TaxJurisdiction.INDIA_GST):
        self.jurisdiction = jurisdiction
        self._default_slabs: Dict[str, List[TaxSlab]] = {
            "FOOD_RESTAURANT_STANDARD": [
                TaxSlab(tax_type=TaxType.CGST, rate_percentage=2.5, description="Central GST on Restaurant Services"),
                TaxSlab(tax_type=TaxType.SGST, rate_percentage=2.5, description="State GST on Restaurant Services"),
            ],
            "FOOD_AC_LUXURY": [
                TaxSlab(tax_type=TaxType.CGST, rate_percentage=9.0, description="Central GST Hotel/Luxury Outlet"),
                TaxSlab(tax_type=TaxType.SGST, rate_percentage=9.0, description="State GST Hotel/Luxury Outlet"),
            ],
            "ALCOHOL_BEVERAGE": [
                TaxSlab(tax_type=TaxType.ALCOHOL_VAT, rate_percentage=18.0, description="State Liquor VAT"),
            ],
            "INTERSTATE_CATERING": [
                TaxSlab(tax_type=TaxType.IGST, rate_percentage=5.0, description="Integrated GST"),
            ],
            "UK_STANDARD_VAT": [
                TaxSlab(tax_type=TaxType.VAT, rate_percentage=20.0, description="UK Standard VAT"),
            ],
            "UAE_STANDARD_VAT": [
                TaxSlab(tax_type=TaxType.VAT, rate_percentage=5.0, description="UAE Standard VAT"),
            ],
        }

    def compute_line_tax(
        self,
        base_price: float,
        quantity: float,
        discount_amount: float = 0.0,
        tax_category: str = "FOOD_RESTAURANT_STANDARD",
        is_interstate: bool = False,
    ) -> Tuple[float, float, List[LineTaxBreakdown]]:
        """Compute taxes for a single order/invoice line item."""
        taxable_base = max(0.0, (base_price * quantity) - discount_amount)
        slabs = self._get_slabs(tax_category, is_interstate)
        
        breakdowns: List[LineTaxBreakdown] = []
        total_line_tax = 0.0

        for slab in slabs:
            tax_val = round((taxable_base * slab.rate_percentage) / 100.0, 2)
            breakdowns.append(
                LineTaxBreakdown(
                    item_id="line_item",
                    taxable_amount=taxable_base,
                    tax_slab=slab,
                    calculated_tax=tax_val,
                )
            )
            total_line_tax += tax_val

        return taxable_base, total_line_tax, breakdowns

    def compute_invoice_tax(
        self,
        line_items: List[Dict[str, any]],
        service_charge_percentage: float = 0.0,
        packaging_charge: float = 0.0,
        delivery_fee: float = 0.0,
        overall_discount: float = 0.0,
        is_interstate: bool = False,
    ) -> InvoiceTaxSummary:
        """Compute complete tax breakdown for an invoice."""
        subtotal = sum(item["base_price"] * item["quantity"] for item in line_items)
        line_discounts = sum(item.get("discount_amount", 0.0) for item in line_items)
        total_discount = line_discounts + overall_discount
        
        net_taxable_items = max(0.0, subtotal - total_discount)
        
        # Calculate Service Charge & Additional Fees
        service_charge_val = round((net_taxable_items * service_charge_percentage) / 100.0, 2)
        total_taxable = net_taxable_items + service_charge_val + packaging_charge + delivery_fee

        tax_totals: Dict[TaxType, float] = {}
        total_calculated_tax = 0.0

        for item in line_items:
            category = item.get("tax_category", "FOOD_RESTAURANT_STANDARD")
            slabs = self._get_slabs(category, is_interstate)
            item_taxable = max(0.0, (item["base_price"] * item["quantity"]) - item.get("discount_amount", 0.0))
            
            for slab in slabs:
                val = round((item_taxable * slab.rate_percentage) / 100.0, 2)
                tax_totals[slab.tax_type] = tax_totals.get(slab.tax_type, 0.0) + val
                total_calculated_tax += val

        # Tax on Service Charge & Packaging if applicable (at standard rate)
        if service_charge_val > 0 or packaging_charge > 0:
            std_slabs = self._get_slabs("FOOD_RESTAURANT_STANDARD", is_interstate)
            extra_taxable = service_charge_val + packaging_charge
            for slab in std_slabs:
                val = round((extra_taxable * slab.rate_percentage) / 100.0, 2)
                tax_totals[slab.tax_type] = tax_totals.get(slab.tax_type, 0.0) + val
                total_calculated_tax += val

        raw_grand_total = total_taxable + total_calculated_tax
        final_payable = round(raw_grand_total)
        round_off = round(final_payable - raw_grand_total, 2)

        return InvoiceTaxSummary(
            jurisdiction=self.jurisdiction,
            subtotal=round(subtotal, 2),
            discount_total=round(total_discount, 2),
            net_taxable=round(total_taxable, 2),
            tax_breakdown={k: round(v, 2) for k, v in tax_totals.items()},
            total_tax=round(total_calculated_tax, 2),
            grand_total=round(raw_grand_total, 2),
            round_off_amount=round_off,
            final_payable=final_payable,
        )

    def _get_slabs(self, category: str, is_interstate: bool) -> List[TaxSlab]:
        if is_interstate and self.jurisdiction == TaxJurisdiction.INDIA_GST:
            return self._default_slabs.get("INTERSTATE_CATERING", [])
        return self._default_slabs.get(category, self._default_slabs["FOOD_RESTAURANT_STANDARD"])
''')

    # 2. Fiscal Period & Period Closing
    write_file("backend/app/domains/accounting_engine/fiscal_period.py", '''
import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum


class FiscalPeriodStatus(str, Enum):
    OPEN = "OPEN"
    CLOSING_IN_PROGRESS = "CLOSING_IN_PROGRESS"
    CLOSED = "CLOSED"
    LOCKED = "LOCKED"


@dataclass
class FiscalPeriod:
    period_id: str
    organization_id: str
    fiscal_year: int
    period_number: int  # 1 to 12
    period_name: str    # e.g., "April 2026", "Q1-M1"
    start_date: datetime.date
    end_date: datetime.date
    status: FiscalPeriodStatus
    closed_at: Optional[datetime.datetime] = None
    closed_by_user_id: Optional[str] = None


class FiscalPeriodManager:
    """Manages accounting fiscal periods, calendar generation, and monthly/annual books closing."""

    def __init__(self, organization_id: str, fiscal_year_start_month: int = 4):
        self.organization_id = organization_id
        self.fiscal_year_start_month = fiscal_year_start_month  # 4 = April for India/UK, 1 = January for US/EU

    def generate_fiscal_calendar(self, start_year: int) -> List[FiscalPeriod]:
        """Generate 12 standard monthly accounting periods for a fiscal year."""
        periods: List[FiscalPeriod] = []
        month_names = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]

        current_month = self.fiscal_year_start_month
        current_year = start_year

        for i in range(1, 13):
            # Calculate start and end date for the month
            start_date = datetime.date(current_year, current_month, 1)
            next_month = current_month % 12 + 1
            next_year = current_year if current_month < 12 else current_year + 1
            end_date = datetime.date(next_year, next_month, 1) - datetime.timedelta(days=1)

            period = FiscalPeriod(
                period_id=f"FP-{start_year}-{i:02d}",
                organization_id=self.organization_id,
                fiscal_year=start_year,
                period_number=i,
                period_name=f"{month_names[current_month - 1]} {current_year}",
                start_date=start_date,
                end_date=end_date,
                status=FiscalPeriodStatus.OPEN,
            )
            periods.append(period)

            current_month = next_month
            current_year = next_year

        return periods

    def validate_transaction_date(self, trans_date: datetime.date, active_periods: List[FiscalPeriod]) -> bool:
        """Ensure transactions can only be posted into OPEN fiscal periods."""
        for period in active_periods:
            if period.start_date <= trans_date <= period.end_date:
                return period.status == FiscalPeriodStatus.OPEN
        return False

    def close_period(
        self,
        period: FiscalPeriod,
        user_id: str,
        unposted_entries_count: int,
        unreconciled_bank_transactions: int,
    ) -> Dict[str, any]:
        """Perform end-of-month financial closing checks and freeze journal postings."""
        if unposted_entries_count > 0:
            return {
                "success": False,
                "error": f"Cannot close period. {unposted_entries_count} draft journal entries remain unposted."
            }
        
        if unreconciled_bank_transactions > 0:
            return {
                "success": False,
                "error": f"Cannot close period. {unreconciled_bank_transactions} bank transactions remain unreconciled."
            }

        period.status = FiscalPeriodStatus.CLOSED
        period.closed_at = datetime.datetime.now(datetime.timezone.utc)
        period.closed_by_user_id = user_id

        return {
            "success": True,
            "period_id": period.period_id,
            "period_name": period.period_name,
            "status": period.status.value,
            "closed_at": period.closed_at.isoformat(),
        }
''')

    # 3. Depreciation Schedules
    write_file("backend/app/domains/accounting_engine/depreciation.py", '''
import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum


class DepreciationMethod(str, Enum):
    STRAIGHT_LINE = "STRAIGHT_LINE"
    WRITTEN_DOWN_VALUE = "WRITTEN_DOWN_VALUE"  # Reducing Balance Method
    SUM_OF_YEARS_DIGITS = "SUM_OF_YEARS_DIGITS"


@dataclass
class FixedAsset:
    asset_id: str
    asset_code: str
    name: str  # e.g., "Espresso Machine - Commercial 3 Group", "Combi Oven 10-Tray"
    category: str  # "Kitchen Equipment", "Furniture & Fixtures", "POS Hardware"
    purchase_date: datetime.date
    acquisition_cost: float
    salvage_value: float
    useful_life_years: int
    depreciation_method: DepreciationMethod
    current_book_value: float
    accumulated_depreciation: float = 0.0
    asset_account_code: str = "1500"
    depreciation_expense_account: str = "6200"
    accumulated_depreciation_account: str = "1590"


@dataclass
class DepreciationScheduleEntry:
    year: int
    period_number: int
    beginning_book_value: float
    depreciation_amount: float
    accumulated_depreciation: float
    ending_book_value: float


class FixedAssetDepreciationEngine:
    """Computes automated fixed asset depreciation schedules for commercial kitchen equipment and fitouts."""

    @staticmethod
    def calculate_straight_line_schedule(asset: FixedAsset) -> List[DepreciationScheduleEntry]:
        """Straight-Line Depreciation: (Cost - Salvage) / Useful Life."""
        depreciable_amount = asset.acquisition_cost - asset.salvage_value
        annual_depreciation = depreciable_amount / asset.useful_life_years
        
        schedule: List[DepreciationScheduleEntry] = []
        current_book_value = asset.acquisition_cost
        accumulated = 0.0

        for year in range(1, asset.useful_life_years + 1):
            dep = min(annual_depreciation, current_book_value - asset.salvage_value)
            accumulated += dep
            ending_val = current_book_value - dep

            schedule.append(
                DepreciationScheduleEntry(
                    year=year,
                    period_number=year,
                    beginning_book_value=round(current_book_value, 2),
                    depreciation_amount=round(dep, 2),
                    accumulated_depreciation=round(accumulated, 2),
                    ending_book_value=round(ending_val, 2),
                )
            )
            current_book_value = ending_val

        return schedule

    @staticmethod
    def calculate_wdv_schedule(asset: FixedAsset, annual_rate_percentage: float = 25.0) -> List[DepreciationScheduleEntry]:
        """Written-Down Value (Reducing Balance) Depreciation."""
        schedule: List[DepreciationScheduleEntry] = []
        current_book_value = asset.acquisition_cost
        accumulated = 0.0

        for year in range(1, asset.useful_life_years + 1):
            dep = round((current_book_value * annual_rate_percentage) / 100.0, 2)
            if current_book_value - dep < asset.salvage_value:
                dep = max(0.0, round(current_book_value - asset.salvage_value, 2))

            accumulated += dep
            ending_val = round(current_book_value - dep, 2)

            schedule.append(
                DepreciationScheduleEntry(
                    year=year,
                    period_number=year,
                    beginning_book_value=current_book_value,
                    depreciation_amount=dep,
                    accumulated_depreciation=round(accumulated, 2),
                    ending_book_value=ending_val,
                )
            )
            current_book_value = ending_val

        return schedule
''')

    # 4. Bank & Payment Gateway Reconciliation
    write_file("backend/app/domains/accounting_engine/reconciliation.py", '''
import datetime
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


class ReconciliationStatus(str, Enum):
    MATCHED = "MATCHED"
    UNMATCHED = "UNMATCHED"
    DISCREPANCY = "DISCREPANCY"
    IGNORED = "IGNORED"


@dataclass
class GatewayStatementLine:
    statement_id: str
    payout_date: datetime.date
    gateway_name: str  # Razorpay, Stripe, PineLabs, Paytm, PhonePe
    external_reference: str
    gross_amount: float
    gateway_fee: float
    tax_on_fee: float
    net_payout: float
    currency: str = "INR"


@dataclass
class InternalPaymentRecord:
    payment_id: str
    order_id: str
    settled_at: datetime.datetime
    method: str
    transaction_reference: Optional[str]
    amount: float


@dataclass
class ReconciliationResult:
    total_internal_settled: float
    total_gateway_gross: float
    total_gateway_fees: float
    total_gateway_taxes: float
    total_net_payout_expected: float
    matched_count: int
    unmatched_count: int
    discrepancy_count: int
    discrepancies: List[Dict[str, any]]


class PaymentReconciliationEngine:
    """Automated reconciliation engine matching POS settlement transactions against merchant gateway bank statements."""

    @staticmethod
    def reconcile(
        internal_payments: List[InternalPaymentRecord],
        gateway_statements: List[GatewayStatementLine],
        tolerance_amount: float = 1.0,
    ) -> ReconciliationResult:
        internal_by_ref = {p.transaction_reference: p for p in internal_payments if p.transaction_reference}
        matched_records = []
        unmatched_records = []
        discrepancies = []

        total_int_sum = sum(p.amount for p in internal_payments)
        total_gw_gross = sum(g.gross_amount for g in gateway_statements)
        total_gw_fees = sum(g.gateway_fee for g in gateway_statements)
        total_gw_taxes = sum(g.tax_on_fee for g in gateway_statements)
        total_net_payout = sum(g.net_payout for g in gateway_statements)

        for stmt in gateway_statements:
            ref = stmt.external_reference
            if ref in internal_by_ref:
                internal_txn = internal_by_ref[ref]
                diff = abs(internal_txn.amount - stmt.gross_amount)
                if diff <= tolerance_amount:
                    matched_records.append((internal_txn, stmt))
                else:
                    discrepancies.append({
                        "reference": ref,
                        "internal_amount": internal_txn.amount,
                        "gateway_amount": stmt.gross_amount,
                        "difference": diff,
                        "reason": "Amount mismatch between POS ticket and Payment Gateway batch",
                    })
            else:
                unmatched_records.append(stmt)

        return ReconciliationResult(
            total_internal_settled=round(total_int_sum, 2),
            total_gateway_gross=round(total_gw_gross, 2),
            total_gateway_fees=round(total_gw_fees, 2),
            total_gateway_taxes=round(total_gw_taxes, 2),
            total_net_payout_expected=round(total_net_payout, 2),
            matched_count=len(matched_records),
            unmatched_count=len(unmatched_records),
            discrepancy_count=len(discrepancies),
            discrepancies=discrepancies,
        )
''')

print("Defined accounting engine generator.")
