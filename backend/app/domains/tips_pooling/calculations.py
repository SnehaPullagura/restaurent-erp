"""
Fair Tip Pooling & Tronc Distribution - Mathematical & Financial Quantitative Calculations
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


class TipsPoolingCalculationEngine:
    """Computes statistical, financial, and operational KPIs for Fair Tip Pooling & Tronc Distribution."""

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
    def distribute_tips_by_hours(
        total_tip_pool: float,
        employee_hours: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        Distribute a shared tip pool proportionally based on shift hours worked,
        with cent-exact rounding reconciliation.
        """
        if total_tip_pool <= 0 or not employee_hours:
            return {
                "total_tip_pool": total_tip_pool,
                "total_hours": 0.0,
                "hourly_tip_rate": 0.0,
                "distributions": [],
                "allocated_sum": 0.0,
                "delta": 0.0,
            }

        total_hours = sum(float(emp.get("hours_worked", 0.0)) for emp in employee_hours)
        if total_hours <= 0:
            return {
                "total_tip_pool": total_tip_pool,
                "total_hours": 0.0,
                "hourly_tip_rate": 0.0,
                "distributions": [],
                "allocated_sum": 0.0,
                "delta": 0.0,
            }

        hourly_rate = total_tip_pool / total_hours
        total_cents = int(round(total_tip_pool * 100))

        # First pass: provisional floor amounts in cents
        provisional = []
        allocated_cents = 0
        for emp in employee_hours:
            hours = float(emp.get("hours_worked", 0.0))
            exact_share_cents = (hours / total_hours) * total_cents
            cents = int(math.floor(exact_share_cents))
            remainder = exact_share_cents - cents
            provisional.append({
                "employee_id": emp.get("employee_id"),
                "employee_name": emp.get("employee_name", "Employee"),
                "hours_worked": hours,
                "cents": cents,
                "remainder": remainder,
            })
            allocated_cents += cents

        # Second pass: distribute leftover remainder cents to largest fractional remainders
        leftover_cents = total_cents - allocated_cents
        provisional.sort(key=lambda x: x["remainder"], reverse=True)
        for i in range(leftover_cents):
            provisional[i % len(provisional)]["cents"] += 1

        distributions = [
            {
                "employee_id": p["employee_id"],
                "employee_name": p["employee_name"],
                "hours_worked": p["hours_worked"],
                "tip_amount": round(p["cents"] / 100.0, 2),
                "effective_hourly_rate": round((p["cents"] / 100.0) / p["hours_worked"], 2) if p["hours_worked"] > 0 else 0.0,
            }
            for p in provisional
        ]

        allocated_sum = round(sum(d["tip_amount"] for d in distributions), 2)
        return {
            "total_tip_pool": round(total_tip_pool, 2),
            "total_hours": round(total_hours, 2),
            "hourly_tip_rate": round(hourly_rate, 4),
            "distributions": distributions,
            "allocated_sum": allocated_sum,
            "delta": round(total_tip_pool - allocated_sum, 2),
        }

    @staticmethod
    def distribute_tips_by_point_system(
        total_tip_pool: float,
        employee_shifts: List[Dict[str, Any]],
        role_points: Optional[Dict[str, float]] = None,
    ) -> Dict[str, Any]:
        """
        Distribute tips based on weighted point system (hours * role_weight).
        Default weights: LEAD_SERVER: 1.25, SERVER: 1.0, BARTENDER: 1.0, BUSSER: 0.5, RUNNER: 0.5.
        """
        default_role_points = {
            "LEAD_SERVER": 1.25,
            "SERVER": 1.0,
            "BARTENDER": 1.0,
            "BUSSER": 0.5,
            "RUNNER": 0.5,
            "HOST": 0.3,
        }
        points_map = role_points or default_role_points

        weighted_employees = []
        for emp in employee_shifts:
            role = str(emp.get("role", "SERVER")).upper()
            hours = float(emp.get("hours_worked", 0.0))
            point_multiplier = points_map.get(role, 1.0)
            weighted_hours = hours * point_multiplier

            weighted_employees.append({
                "employee_id": emp.get("employee_id"),
                "employee_name": emp.get("employee_name", "Employee"),
                "role": role,
                "hours_worked": hours,
                "point_multiplier": point_multiplier,
                "hours_worked": weighted_hours,  # Pass weighted hours to standard distributor
                "actual_hours": hours,
            })

        result = TipsPoolingCalculationEngine.distribute_tips_by_hours(
            total_tip_pool=total_tip_pool,
            employee_hours=weighted_employees,
        )

        # Enhance output with original actual hours
        for d, orig in zip(result["distributions"], weighted_employees):
            d["role"] = orig["role"]
            d["actual_hours"] = orig["actual_hours"]
            d["point_multiplier"] = orig["point_multiplier"]
            d["weighted_hours"] = d.pop("hours_worked")

        return result
