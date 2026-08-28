import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_employee_attendance_and_payroll_run(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    org_id = orgs_res.json()[0]["id"]
    branch_id = orgs_res.json()[0]["branches"][0]["id"]

    # 2. Create Employee
    emp_payload = {
        "organization_id": org_id,
        "branch_id": branch_id,
        "employee_code": "EMP-CHEF-01",
        "first_name": "Ramesh",
        "last_name": "Thapa",
        "phone": "+91 98222 33445",
        "designation": "Sous Chef",
        "base_monthly_salary": 40000.0,
        "hourly_rate": 200.0,
    }
    emp_res = await client.post("/api/v1/workforce/employees", json=emp_payload, headers=headers)
    assert emp_res.status_code == 201
    emp_data = emp_res.json()
    emp_id = emp_data["id"]
    assert emp_data["employee_code"] == "EMP-CHEF-01"

    # 3. Clock In
    clock_in_res = await client.post(
        "/api/v1/workforce/attendance/clock-in",
        json={"employee_id": emp_id, "branch_id": branch_id},
        headers=headers,
    )
    assert clock_in_res.status_code == 200
    att_data = clock_in_res.json()
    att_id = att_data["id"]
    assert att_data["status"] == "PRESENT"

    # 4. Clock Out
    clock_out_res = await client.post(
        "/api/v1/workforce/attendance/clock-out",
        json={"attendance_id": att_id},
        headers=headers,
    )
    assert clock_out_res.status_code == 200
    assert clock_out_res.json()["clock_out_time"] is not None

    # 5. Run Monthly Payroll
    payroll_payload = {
        "organization_id": org_id,
        "branch_id": branch_id,
        "month": 8,
        "year": 2026,
    }
    payroll_res = await client.post("/api/v1/workforce/payroll/run", json=payroll_payload, headers=headers)
    assert payroll_res.status_code == 201
    payroll_data = payroll_res.json()
    assert payroll_data["status"] == "APPROVED"
    assert len(payroll_data["payslips"]) >= 1
    assert payroll_data["total_gross_pay"] > 0
    assert payroll_data["total_net_pay"] > 0
