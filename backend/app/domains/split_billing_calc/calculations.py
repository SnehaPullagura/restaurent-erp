"""
Advanced Bill Splitting & Multi-Payer - Mathematical & Financial Quantitative Calculations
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


class SplitBillingCalcCalculationEngine:
    """Computes statistical, financial, and operational KPIs for Advanced Bill Splitting & Multi-Payer."""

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
    def split_evenly(
        subtotal: float,
        num_parties: int,
        tax_amount: float = 0.0,
        tip_percentage: float = 0.0,
    ) -> Dict[str, Any]:
        """
        Split a bill evenly among guests with penny/cent rounding reconciliation
        ensuring the sum of individual shares equals the exact total.
        """
        if num_parties <= 0:
            raise ValueError("Number of parties must be at least 1")

        tip_amount = round(subtotal * (tip_percentage / 100.0), 2)
        total = round(subtotal + tax_amount + tip_amount, 2)
        total_cents = int(round(total * 100))

        base_share_cents = total_cents // num_parties
        remainder_cents = total_cents % num_parties

        shares = []
        for i in range(num_parties):
            cents = base_share_cents + (1 if i < remainder_cents else 0)
            shares.append(round(cents / 100.0, 2))

        return {
            "subtotal": subtotal,
            "tax_amount": tax_amount,
            "tip_amount": tip_amount,
            "total_amount": total,
            "num_parties": num_parties,
            "individual_shares": shares,
            "shares_sum": round(sum(shares), 2),
            "reconciliation_delta": round(total - sum(shares), 2),
        }

    @staticmethod
    def split_by_items(
        items: List[Dict[str, Any]],
        tax_rate: float = 0.08,
        tip_percentage: float = 18.0,
    ) -> Dict[str, Any]:
        """
        Split a bill by itemized guest consumption with proportional tax and tip.
        """
        guest_subtotals: Dict[str, float] = {}
        guest_items: Dict[str, List[Dict[str, Any]]] = {}

        total_subtotal = 0.0
        for item in items:
            guest_id = item.get("guest_id", "Guest 1")
            price = float(item.get("price", 0.0))
            qty = int(item.get("quantity", 1))
            line_total = round(price * qty, 2)

            total_subtotal += line_total
            guest_subtotals[guest_id] = round(guest_subtotals.get(guest_id, 0.0) + line_total, 2)
            guest_items.setdefault(guest_id, []).append({
                "item_name": item.get("item_name", "Item"),
                "price": price,
                "quantity": qty,
                "line_total": line_total,
            })

        total_tax = round(total_subtotal * tax_rate, 2)
        total_tip = round(total_subtotal * (tip_percentage / 100.0), 2)
        grand_total = round(total_subtotal + total_tax + total_tip, 2)

        guest_breakdown = {}
        for guest_id, g_sub in guest_subtotals.items():
            prop = g_sub / total_subtotal if total_subtotal > 0 else 0.0
            g_tax = round(total_tax * prop, 2)
            g_tip = round(total_tip * prop, 2)
            g_total = round(g_sub + g_tax + g_tip, 2)

            guest_breakdown[guest_id] = {
                "items": guest_items.get(guest_id, []),
                "subtotal": g_sub,
                "tax": g_tax,
                "tip": g_tip,
                "total": g_total,
            }

        return {
            "total_subtotal": round(total_subtotal, 2),
            "total_tax": total_tax,
            "total_tip": total_tip,
            "grand_total": grand_total,
            "guests": guest_breakdown,
        }
