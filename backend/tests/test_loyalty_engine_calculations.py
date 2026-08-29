import pytest
from app.domains.loyalty_engine.calculations import LoyaltyEngineCalculationEngine


def test_calculate_points_earned():
    # $50 spend on GOLD tier (1.5x) = 50 * 10 * 1.5 = 750 points
    res = LoyaltyEngineCalculationEngine.calculate_points_earned(50.0, tier="GOLD")
    assert res["spend_amount"] == 50.0
    assert res["tier"] == "GOLD"
    assert res["tier_multiplier"] == 1.5
    assert res["total_points_earned"] == 750

    # With birthday bonus (+100)
    res_bday = LoyaltyEngineCalculationEngine.calculate_points_earned(50.0, tier="GOLD", is_birthday_bonus=True)
    assert res_bday["total_points_earned"] == 850


def test_calculate_points_redemption():
    # 1000 points redeemed at $0.01/pt = $10.00 discount, 500 remaining from 1500
    res = LoyaltyEngineCalculationEngine.calculate_points_redemption(
        points_available=1500,
        points_to_redeem=1000,
        point_value_dollars=0.01,
    )
    assert res["points_redeemed"] == 1000
    assert res["discount_amount_dollars"] == 10.0
    assert res["remaining_points"] == 500

    # Insufficient points error
    with pytest.raises(ValueError):
        LoyaltyEngineCalculationEngine.calculate_points_redemption(
            points_available=200,
            points_to_redeem=500,
        )
