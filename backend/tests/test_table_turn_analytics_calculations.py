import pytest
from app.domains.table_turn_analytics.calculations import TableTurnAnalyticsCalculationEngine


def test_calculate_revpash():
    # $6,000 revenue across 50 seats over 6 operating hours = 300 seat hours -> $20.00 RevPASH
    res = TableTurnAnalyticsCalculationEngine.calculate_revpash(
        total_revenue=6000.0,
        total_seats=50,
        operating_hours=6.0,
    )
    assert res["total_revenue"] == 6000.0
    assert res["seat_hours"] == 300.0
    assert res["revpash"] == 20.0


def test_analyze_turn_times():
    durations = [45.0, 50.0, 55.0, 60.0, 75.0]
    res = TableTurnAnalyticsCalculationEngine.analyze_turn_times(durations, target_turn_time_minutes=60.0)
    assert res["sample_size"] == 5
    assert res["avg_duration_mins"] == 57.0
    assert res["median_duration_mins"] == 55.0
    # 4 of 5 were <= 60 mins -> 80% compliance
    assert res["compliance_rate_percent"] == 80.0
