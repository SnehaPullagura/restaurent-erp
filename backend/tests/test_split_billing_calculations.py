import pytest
from app.domains.split_billing_calc.calculations import SplitBillingCalcCalculationEngine


def test_split_evenly_penny_reconciliation():
    # 100 / 3 = 33.3333... cents rounding ensures 33.34 + 33.33 + 33.33 = 100.00
    res = SplitBillingCalcCalculationEngine.split_evenly(
        subtotal=100.0,
        num_parties=3,
        tax_amount=0.0,
        tip_percentage=0.0,
    )
    assert res["total_amount"] == 100.0
    assert res["shares_sum"] == 100.0
    assert res["reconciliation_delta"] == 0.0
    assert res["individual_shares"] == [33.34, 33.33, 33.33]


def test_split_by_items():
    items = [
        {"guest_id": "Alice", "item_name": "Truffle Pasta", "price": 30.0, "quantity": 1},
        {"guest_id": "Bob", "item_name": "Margherita Pizza", "price": 20.0, "quantity": 1},
    ]
    # Total subtotal = 50.0, Tax 10% = 5.0, Tip 20% = 10.0, Grand Total = 65.0
    res = SplitBillingCalcCalculationEngine.split_by_items(
        items=items,
        tax_rate=0.10,
        tip_percentage=20.0,
    )
    assert res["total_subtotal"] == 50.0
    assert res["total_tax"] == 5.0
    assert res["total_tip"] == 10.0
    assert res["grand_total"] == 65.0

    # Alice ordered 30 / 50 = 60%, so total = 30 + 3.0 + 6.0 = 39.0
    assert res["guests"]["Alice"]["total"] == 39.0
    # Bob ordered 20 / 50 = 40%, so total = 20 + 2.0 + 4.0 = 26.0
    assert res["guests"]["Bob"]["total"] == 26.0
