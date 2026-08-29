import pytest
from app.domains.waste_reduction.calculations import WasteReductionCalculationEngine


def test_calculate_waste_metrics():
    waste_logs = [
        {"item_name": "Ribeye Steak", "quantity": 2.0, "cost": 60.0, "reason": "SPOILAGE"},
        {"item_name": "Salmon Fillet", "quantity": 1.5, "cost": 40.0, "reason": "PREP_OVERPRODUCTION"},
        {"item_name": "Bread Loaf", "quantity": 4.0, "cost": 10.0, "reason": "EXPIRED"},
    ]
    # Total waste = 110.0. Food cost = 2000.0 (5.5%), Sales = 6000.0 (1.83%)
    res = WasteReductionCalculationEngine.calculate_waste_metrics(
        waste_logs=waste_logs,
        total_food_cost=2000.0,
        total_sales=6000.0,
    )
    assert res["total_waste_cost"] == 110.0
    assert res["waste_to_cost_percent"] == 5.5
    assert res["waste_to_sales_percent"] == 1.83
    assert res["waste_by_reason"]["SPOILAGE"] == 60.0


def test_identify_high_waste_items():
    waste_logs = [
        {"item_name": "Ribeye Steak", "quantity": 2.0, "cost": 60.0},
        {"item_name": "Ribeye Steak", "quantity": 1.0, "cost": 30.0},
        {"item_name": "Salmon Fillet", "quantity": 1.0, "cost": 25.0},
    ]
    top = WasteReductionCalculationEngine.identify_high_waste_items(waste_logs, top_n=1)
    assert len(top) == 1
    assert top[0]["item_name"] == "Ribeye Steak"
    assert top[0]["total_cost"] == 90.0
    assert top[0]["total_quantity"] == 3.0
