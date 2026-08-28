import os

BASE_DIR = os.path.abspath("d:/restaurent-erp")

def write_f(path, content):
    full = os.path.join(BASE_DIR, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    lines = len(content.strip().splitlines())
    return lines

total_lines = 0

# 1. Accounting Domain Engines
total_lines += write_f("backend/app/domains/accounting_engine/tax_calculator.py", '''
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
    account_code: str = "2100"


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
    """Comprehensive multi-jurisdictional tax computation engine for restaurant hospitality."""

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
        subtotal = sum(item["base_price"] * item["quantity"] for item in line_items)
        line_discounts = sum(item.get("discount_amount", 0.0) for item in line_items)
        total_discount = line_discounts + overall_discount
        
        net_taxable_items = max(0.0, subtotal - total_discount)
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

print("Backend generator initial step completed:", total_lines)
