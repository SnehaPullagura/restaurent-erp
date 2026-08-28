import pytest
from datetime import datetime, timezone
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_crm_customer_loyalty_and_reservation(client: AsyncClient):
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

    # 2. Register Customer Profile
    cust_payload = {
        "organization_id": org_id,
        "first_name": "Rohan",
        "last_name": "Kapoor",
        "phone": "+91 9900112233",
        "email": "rohan.kapoor@example.com",
        "dietary_preferences": "Non-Veg, Nut Allergy",
    }
    cust_res = await client.post("/api/v1/customers", json=cust_payload, headers=headers)
    assert cust_res.status_code == 201
    cust_data = cust_res.json()
    customer_id = cust_data["id"]
    assert cust_data["first_name"] == "Rohan"
    assert cust_data["loyalty_account"]["tier"] == "SILVER"
    assert cust_data["loyalty_account"]["current_points_balance"] == 50

    # 3. Create Table Reservation
    res_payload = {
        "branch_id": branch_id,
        "customer_id": customer_id,
        "guest_name": "Rohan Kapoor",
        "guest_phone": "+91 9900112233",
        "party_size": 4,
        "reservation_time": datetime.now(timezone.utc).isoformat(),
        "special_requests": "Window table for dinner",
    }
    res_res = await client.post("/api/v1/reservations", json=res_payload, headers=headers)
    assert res_res.status_code == 201
    res_data = res_res.json()
    assert res_data["party_size"] == 4
    assert res_data["status"] == "CONFIRMED"
