"""
Table Turn Time & Speed of Service - Mathematical & Financial Quantitative Calculations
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


class TableTurnAnalyticsCalculationEngine:
    """Computes statistical, financial, and operational KPIs for Table Turn Time & Speed of Service."""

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
    def calculate_revpash(
        total_revenue: float,
        total_seats: int,
        operating_hours: float,
    ) -> Dict[str, Any]:
        """
        Calculate Revenue Per Available Seat Hour (RevPASH).
        RevPASH = Total Revenue / (Total Seats * Operating Hours)
        """
        if total_seats <= 0 or operating_hours <= 0:
            return {
                "total_revenue": total_revenue,
                "total_seats": total_seats,
                "operating_hours": operating_hours,
                "seat_hours": 0.0,
                "revpash": 0.0,
            }

        seat_hours = total_seats * operating_hours
        revpash = total_revenue / seat_hours
        return {
            "total_revenue": round(total_revenue, 2),
            "total_seats": total_seats,
            "operating_hours": round(operating_hours, 2),
            "seat_hours": round(seat_hours, 2),
            "revpash": round(revpash, 2),
        }

    @staticmethod
    def analyze_turn_times(
        dining_durations_minutes: List[float],
        target_turn_time_minutes: float = 60.0,
    ) -> Dict[str, Any]:
        """
        Analyze dining session durations to measure table speed of service and compliance.
        """
        if not dining_durations_minutes:
            return {
                "sample_size": 0,
                "avg_duration_mins": 0.0,
                "median_duration_mins": 0.0,
                "p90_duration_mins": 0.0,
                "compliance_rate_percent": 100.0,
                "target_mins": target_turn_time_minutes,
            }

        sorted_durations = sorted(dining_durations_minutes)
        n = len(sorted_durations)

        avg_dur = sum(sorted_durations) / n
        median_dur = sorted_durations[n // 2] if n % 2 != 0 else (sorted_durations[n // 2 - 1] + sorted_durations[n // 2]) / 2.0
        p90_dur = sorted_durations[int(math.ceil(n * 0.90)) - 1]

        within_target = sum(1 for d in sorted_durations if d <= target_turn_time_minutes)
        compliance_rate = (within_target / n) * 100.0

        return {
            "sample_size": n,
            "avg_duration_mins": round(avg_dur, 1),
            "median_duration_mins": round(median_dur, 1),
            "p90_duration_mins": round(p90_dur, 1),
            "compliance_rate_percent": round(compliance_rate, 1),
            "target_mins": target_turn_time_minutes,
        }
