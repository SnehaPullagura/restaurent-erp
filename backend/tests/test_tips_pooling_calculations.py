import pytest
from app.domains.tips_pooling.calculations import TipsPoolingCalculationEngine


def test_distribute_tips_by_hours():
    # $300 pool, 3 employees with 4, 6, and 10 hours (total 20 hours -> $15/hr)
    emp_hours = [
        {"employee_id": "e1", "employee_name": "Alice", "hours_worked": 4.0},
        {"employee_id": "e2", "employee_name": "Bob", "hours_worked": 6.0},
        {"employee_id": "e3", "employee_name": "Charlie", "hours_worked": 10.0},
    ]
    res = TipsPoolingCalculationEngine.distribute_tips_by_hours(300.0, emp_hours)
    assert res["total_tip_pool"] == 300.0
    assert res["hourly_tip_rate"] == 15.0
    assert res["allocated_sum"] == 300.0
    assert res["delta"] == 0.0

    by_id = {d["employee_id"]: d["tip_amount"] for d in res["distributions"]}
    assert by_id["e1"] == 60.0   # 4 * 15
    assert by_id["e2"] == 90.0   # 6 * 15
    assert by_id["e3"] == 150.0  # 10 * 15


def test_distribute_tips_by_point_system():
    # $200 pool: Lead Server (1.25 pts * 8h = 10 weighted h) and Busser (0.5 pts * 8h = 4 weighted h)
    # Total weighted hours = 14
    emp_shifts = [
        {"employee_id": "e1", "employee_name": "Lead Server Dan", "role": "LEAD_SERVER", "hours_worked": 8.0},
        {"employee_id": "e2", "employee_name": "Busser Sam", "role": "BUSSER", "hours_worked": 8.0},
    ]
    res = TipsPoolingCalculationEngine.distribute_tips_by_point_system(200.0, emp_shifts)
    assert res["allocated_sum"] == 200.0
    assert res["delta"] == 0.0
    by_id = {d["employee_id"]: d["tip_amount"] for d in res["distributions"]}
    assert by_id["e1"] > by_id["e2"]
