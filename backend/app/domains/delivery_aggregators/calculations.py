"""
Delivery Aggregator Webhook Integration - Mathematical & Financial Quantitative Calculations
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


class DeliveryAggregatorsCalculationEngine:
    """Computes statistical, financial, and operational KPIs for Delivery Aggregator Webhook Integration."""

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
