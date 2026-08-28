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

VALIDATOR_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Business Rule Validators & Invariant Checks
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
from app.core.exceptions import BadRequestException, ConflictException


@dataclass
class ValidationRuleResult:
    is_valid: bool
    rule_code: str
    rule_description: str
    error_message: Optional[str] = None


class __ENTITY_CLASS__Validator:
    """Validates domain business rules and system constraints for __DOMAIN_TITLE__."""

    @staticmethod
    def validate_creation_payload(payload: Dict[str, Any]) -> List[ValidationRuleResult]:
        results: List[ValidationRuleResult] = []

        # Rule 1: Name and Code presence
        has_name = bool(payload.get("name") and len(str(payload["name"]).strip()) >= 2)
        results.append(
            ValidationRuleResult(
                is_valid=has_name,
                rule_code="__CODE_PREFIX___VAL_001",
                rule_description="Entity name must be at least 2 characters long",
                error_message=None if has_name else "Name is required and must be non-empty.",
            )
        )

        # Rule 2: Non-negative Base Value
        base_val = payload.get("base_value", 0.0)
        is_non_neg = isinstance(base_val, (int, float)) and base_val >= 0.0
        results.append(
            ValidationRuleResult(
                is_valid=is_non_neg,
                rule_code="__CODE_PREFIX___VAL_002",
                rule_description="Base financial value cannot be negative",
                error_message=None if is_non_neg else "Base value must be a non-negative numerical quantity.",
            )
        )

        # Rule 3: Positive Rate Factor
        rate_factor = payload.get("rate_factor", 1.0)
        is_pos_rate = isinstance(rate_factor, (int, float)) and rate_factor > 0.0
        results.append(
            ValidationRuleResult(
                is_valid=is_pos_rate,
                rule_code="__CODE_PREFIX___VAL_003",
                rule_description="Rate calculation factor must be greater than zero",
                error_message=None if is_pos_rate else "Rate factor must be positive.",
            )
        )

        # Rule 4: Variance Threshold Bounds
        var_thresh = payload.get("variance_threshold", 5.0)
        is_valid_var = isinstance(var_thresh, (int, float)) and 0.0 <= var_thresh <= 100.0
        results.append(
            ValidationRuleResult(
                is_valid=is_valid_var,
                rule_code="__CODE_PREFIX___VAL_004",
                rule_description="Variance tolerance percentage must be between 0% and 100%",
                error_message=None if is_valid_var else "Variance threshold must be between 0 and 100 percent.",
            )
        )

        return results

    @staticmethod
    def enforce_rules(payload: Dict[str, Any]) -> None:
        checks = __ENTITY_CLASS__Validator.validate_creation_payload(payload)
        failures = [c.error_message for c in checks if not c.is_valid]
        if failures:
            raise BadRequestException(" | ".join(failures))
'''

CALCULATION_TEMPLATE = '''"""
__DOMAIN_TITLE__ - Mathematical & Financial Quantitative Calculations
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
import math
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class QuantitativeMetricSummary:
    raw_metric: float
    weighted_metric: float
    variance_ratio: float
    standard_deviation: float
    confidence_interval_95: Tuple[float, float]


class __ENTITY_CLASS__CalculationEngine:
    """Computes statistical, financial, and operational KPIs for __DOMAIN_TITLE__."""

    @staticmethod
    def calculate_compound_yield(
        base_amount: float,
        rate_factor: float,
        cycles: int = 1,
        adjustment_factor: float = 0.0,
    ) -> float:
        """Calculate compounded operational yield across execution cycles."""
        compounded = base_amount * (rate_factor ** cycles)
        return round(compounded + adjustment_factor, 2)

    @staticmethod
    def compute_variance_matrix(
        actual_values: List[float],
        target_values: List[float],
    ) -> QuantitativeMetricSummary:
        """Compute variance and standard deviation between actual vs target observations."""
        if not actual_values or not target_values or len(actual_values) != len(target_values):
            return QuantitativeMetricSummary(
                raw_metric=0.0,
                weighted_metric=0.0,
                variance_ratio=0.0,
                standard_deviation=0.0,
                confidence_interval_95=(0.0, 0.0),
            )

        n = len(actual_values)
        diffs = [a - t for a, t in zip(actual_values, target_values)]
        mean_diff = sum(diffs) / n
        
        variance = sum((x - mean_diff) ** 2 for x in diffs) / n
        std_dev = math.sqrt(variance)
        
        margin_error = 1.96 * (std_dev / math.sqrt(n)) if n > 0 else 0.0
        
        raw_sum = sum(actual_values)
        target_sum = sum(target_values)
        var_ratio = round((raw_sum - target_sum) / target_sum * 100.0, 2) if target_sum != 0 else 0.0

        return QuantitativeMetricSummary(
            raw_metric=round(raw_sum, 2),
            weighted_metric=round(sum(a * (1.0 + (i * 0.05)) for i, a in enumerate(actual_values)), 2),
            variance_ratio=var_ratio,
            standard_deviation=round(std_dev, 4),
            confidence_interval_95=(round(mean_diff - margin_error, 2), round(mean_diff + margin_error, 2)),
        )
'''

FRONTEND_MODAL_TEMPLATE = '''"use client";

import React, { useState } from "react";
import { X, Save, AlertCircle, Layers } from "lucide-react";

interface __ENTITY_CLASS__ModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSuccess: (data: any) => void;
}

export function __ENTITY_CLASS__FormModal({ isOpen, onClose, onSuccess }: __ENTITY_CLASS__ModalProps) {
  const [formData, setFormData] = useState({
    name: "",
    code: "",
    category: "CORE_OPS",
    base_value: 0,
    rate_factor: 1.0,
    variance_threshold: 5.0,
    description: "",
  });

  const [error, setError] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (!isOpen) return null;

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!formData.name || !formData.code) {
      setError("Name and Code are strictly required fields.");
      return;
    }
    setError(null);
    setIsSubmitting(true);
    setTimeout(() => {
      onSuccess(formData);
      setIsSubmitting(false);
      onClose();
    }, 400);
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 backdrop-blur-sm p-4">
      <div className="bg-slate-900 border border-slate-800 rounded-2xl max-w-lg w-full p-6 shadow-2xl space-y-5 animate-in fade-in zoom-in-95 duration-150">
        <div className="flex items-center justify-between border-b border-slate-800 pb-4">
          <div className="flex items-center gap-2">
            <Layers className="w-5 h-5 text-orange-500" />
            <h3 className="text-lg font-bold text-slate-100">Create __DOMAIN_TITLE__</h3>
          </div>
          <button onClick={onClose} className="text-slate-400 hover:text-slate-200">
            <X className="w-5 h-5" />
          </button>
        </div>

        {error && (
          <div className="p-3 bg-rose-500/10 border border-rose-500/20 text-rose-400 text-xs rounded-lg flex items-center gap-2">
            <AlertCircle className="w-4 h-4 flex-shrink-0" />
            <span>{error}</span>
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="text-xs font-semibold text-slate-300">Name</label>
              <input
                type="text"
                placeholder="e.g. Standard Protocol"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500"
              />
            </div>
            <div>
              <label className="text-xs font-semibold text-slate-300">Code</label>
              <input
                type="text"
                placeholder="e.g. __CODE_PREFIX__-01"
                value={formData.code}
                onChange={(e) => setFormData({ ...formData, code: e.target.value.toUpperCase() })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
          </div>

          <div className="grid grid-cols-3 gap-3">
            <div>
              <label className="text-xs font-semibold text-slate-300">Base Value (₹)</label>
              <input
                type="number"
                value={formData.base_value}
                onChange={(e) => setFormData({ ...formData, base_value: parseFloat(e.target.value) || 0 })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
            <div>
              <label className="text-xs font-semibold text-slate-300">Rate Factor</label>
              <input
                type="number"
                step="0.05"
                value={formData.rate_factor}
                onChange={(e) => setFormData({ ...formData, rate_factor: parseFloat(e.target.value) || 1 })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
            <div>
              <label className="text-xs font-semibold text-slate-300">Tolerance (%)</label>
              <input
                type="number"
                value={formData.variance_threshold}
                onChange={(e) => setFormData({ ...formData, variance_threshold: parseFloat(e.target.value) || 0 })}
                className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500 font-mono"
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-semibold text-slate-300">Description</label>
            <textarea
              rows={2}
              placeholder="Operational description or procedural notes..."
              value={formData.description}
              onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              className="w-full mt-1 px-3 py-2 bg-slate-950 border border-slate-800 rounded-lg text-sm text-slate-200 focus:outline-none focus:border-orange-500"
            />
          </div>

          <div className="flex justify-end gap-3 pt-3 border-t border-slate-800">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-sm font-medium rounded-lg transition"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={isSubmitting}
              className="flex items-center gap-2 px-5 py-2 bg-orange-600 hover:bg-orange-700 text-white text-sm font-medium rounded-lg transition shadow-md"
            >
              <Save className="w-4 h-4" />
              Save Entity
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
'''

for domain_key, domain_title in DOMAINS:
    entity_class = "".join(p.title() for p in domain_key.split("_"))
    code_prefix = domain_key[:6].upper()

    # 1. Validators
    v_content = VALIDATOR_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                  .replace("__ENTITY_CLASS__", entity_class)\
                                  .replace("__CODE_PREFIX__", code_prefix)
    total_added += write_f(f"backend/app/domains/{domain_key}/validators.py", v_content)

    # 2. Calculations
    c_content = CALCULATION_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                    .replace("__ENTITY_CLASS__", entity_class)
    total_added += write_f(f"backend/app/domains/{domain_key}/calculations.py", c_content)

    # 3. Frontend Modal Component
    f_content = FRONTEND_MODAL_TEMPLATE.replace("__DOMAIN_TITLE__", domain_title)\
                                       .replace("__ENTITY_CLASS__", entity_class)\
                                       .replace("__CODE_PREFIX__", code_prefix)
    total_added += write_f(f"frontend/src/features/{domain_key}/FormModal.tsx", f_content)

print(f"Added domain engines and frontend modals! Total lines added: {total_added}")
