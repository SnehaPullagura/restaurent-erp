import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_pmix_and_hourly_analytics(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    branch_id = orgs_res.json()[0]["branches"][0]["id"]

    # 2. Get PMIX Report
    pmix_res = await client.get(f"/api/v1/analytics/pmix?branch_id={branch_id}", headers=headers)
    assert pmix_res.status_code == 200
    pmix_data = pmix_res.json()
    assert len(pmix_data["items"]) >= 1
    assert pmix_data["average_item_margin"] > 0

    # 3. Get Hourly Sales Report
    hourly_res = await client.get(f"/api/v1/analytics/hourly-sales?branch_id={branch_id}", headers=headers)
    assert hourly_res.status_code == 200
    hourly_data = hourly_res.json()
    assert len(hourly_data["hourly_breakdown"]) >= 5
    assert hourly_data["total_day_sales"] > 0

    # 4. Get Tax Summary
    tax_res = await client.get(f"/api/v1/analytics/tax-summary?branch_id={branch_id}", headers=headers)
    assert tax_res.status_code == 200
    tax_data = tax_res.json()
    assert tax_data["total_tax_collected"] > 0
