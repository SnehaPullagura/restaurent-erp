"""
Smart Food Waste Reduction Intelligence - Mathematical & Financial Quantitative Calculations
Part of RestaurantOS ERP Enterprise Modular Monolith.
"""
import math
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class QuantitativeMetricSummary:
    raw_metric: float
    weighted_metric: float
    variance_ratio: float
    standard_deviation: float
    confidence_interval_95: Tuple[float, float]


class WasteReductionCalculationEngine:
    """Computes statistical, financial, and operational KPIs for Smart Food Waste Reduction Intelligence."""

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

    @staticmethod
    def calculate_waste_metrics(
        waste_logs: List[Dict[str, Any]],
        total_food_cost: float = 0.0,
        total_sales: float = 0.0,
    ) -> Dict[str, Any]:
        """
        Calculate total food waste cost, waste-to-food-cost percentage, and reason category distribution.
        """
        total_waste_cost = 0.0
        by_reason: Dict[str, float] = {}

        for entry in waste_logs:
            cost = float(entry.get("cost", 0.0))
            reason = str(entry.get("reason", "OTHER")).upper()

            total_waste_cost += cost
            by_reason[reason] = round(by_reason.get(reason, 0.0) + cost, 2)

        waste_to_cost_pct = (total_waste_cost / total_food_cost * 100.0) if total_food_cost > 0 else 0.0
        waste_to_sales_pct = (total_waste_cost / total_sales * 100.0) if total_sales > 0 else 0.0

        return {
            "total_waste_cost": round(total_waste_cost, 2),
            "waste_to_cost_percent": round(waste_to_cost_pct, 2),
            "waste_to_sales_percent": round(waste_to_sales_pct, 2),
            "waste_by_reason": by_reason,
            "log_count": len(waste_logs),
        }

    @staticmethod
    def identify_high_waste_items(
        waste_logs: List[Dict[str, Any]],
        top_n: int = 5,
    ) -> List[Dict[str, Any]]:
        """
        Aggregate wastage costs and quantities by item name and return top N waste offenders.
        """
        item_agg: Dict[str, Dict[str, Any]] = {}
        for entry in waste_logs:
            name = entry.get("item_name", "Unknown Item")
            qty = float(entry.get("quantity", 0.0))
            cost = float(entry.get("cost", 0.0))
            unit = entry.get("unit", "kg")

            if name not in item_agg:
                item_agg[name] = {"item_name": name, "total_quantity": 0.0, "total_cost": 0.0, "unit": unit}

            item_agg[name]["total_quantity"] = round(item_agg[name]["total_quantity"] + qty, 2)
            item_agg[name]["total_cost"] = round(item_agg[name]["total_cost"] + cost, 2)

        sorted_items = sorted(item_agg.values(), key=lambda x: x["total_cost"], reverse=True)
        return sorted_items[:top_n]
