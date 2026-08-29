"""
Gamified Loyalty & Points Redemption - Mathematical & Financial Quantitative Calculations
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


class LoyaltyEngineCalculationEngine:
    """Computes statistical, financial, and operational KPIs for Gamified Loyalty & Points Redemption."""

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
    def calculate_points_earned(
        spend_amount: float,
        tier: str = "BRONZE",
        promo_multiplier: float = 1.0,
        is_birthday_bonus: bool = False,
    ) -> Dict[str, Any]:
        """
        Calculate points earned for restaurant spend based on membership tiers.
        Base points: 10 points per $1.00 spent.
        Tier multipliers: BRONZE 1.0x, SILVER 1.25x, GOLD 1.5x, PLATINUM 2.0x.
        """
        tier_multipliers = {
            "BRONZE": 1.0,
            "SILVER": 1.25,
            "GOLD": 1.5,
            "PLATINUM": 2.0,
        }
        tier_mult = tier_multipliers.get(tier.upper(), 1.0)
        base_points = int(math.floor(spend_amount * 10.0))

        tier_points = int(math.floor(base_points * tier_mult))
        promo_points = int(math.floor(tier_points * promo_multiplier))
        birthday_bonus = 100 if is_birthday_bonus else 0
        total_points = promo_points + birthday_bonus

        return {
            "spend_amount": round(spend_amount, 2),
            "tier": tier.upper(),
            "tier_multiplier": tier_mult,
            "base_points": base_points,
            "promo_points": promo_points,
            "birthday_bonus_points": birthday_bonus,
            "total_points_earned": total_points,
        }

    @staticmethod
    def calculate_points_redemption(
        points_available: int,
        points_to_redeem: int,
        point_value_dollars: float = 0.01,
    ) -> Dict[str, Any]:
        """
        Convert points to bill discount dollars and compute remaining point balance.
        """
        if points_to_redeem <= 0:
            raise ValueError("Points to redeem must be greater than 0")
        if points_to_redeem > points_available:
            raise ValueError(f"Insufficient points: {points_available} available, {points_to_redeem} requested")

        discount_dollars = round(points_to_redeem * point_value_dollars, 2)
        remaining = points_available - points_to_redeem

        return {
            "points_redeemed": points_to_redeem,
            "discount_amount_dollars": discount_dollars,
            "remaining_points": remaining,
            "point_conversion_rate": point_value_dollars,
        }
