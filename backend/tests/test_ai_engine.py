import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_ai_restaurant_engines_and_assistant(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    branch_id = orgs_res.json()[0]["branches"][0]["id"]

    # 2. Test Profit Engine Margins
    margin_res = await client.get(f"/api/v1/ai/profit-engine/margins?branch_id={branch_id}", headers=headers)
    assert margin_res.status_code == 200
    margins = margin_res.json()
    assert len(margins) >= 3
    assert any(m["dish_name"] == "Garlic Butter Naan" and m["contribution_margin_percentage"] > 50 for m in margins)

    # 3. Test Food Cost Variance Intelligence
    var_res = await client.get(f"/api/v1/ai/food-cost/variance?branch_id={branch_id}", headers=headers)
    assert var_res.status_code == 200
    variances = var_res.json()
    assert len(variances) >= 1
    assert any(v["likely_cause"] == "OVER_PORTIONING" for v in variances)

    # 4. Test Demand Forecasting
    fc_res = await client.get(f"/api/v1/ai/forecast/demand?branch_id={branch_id}", headers=headers)
    assert fc_res.status_code == 200
    forecasts = fc_res.json()
    assert len(forecasts) >= 1
    assert len(forecasts[0]["predicted_next_7_days_units"]) == 7

    # 5. Test AI Assistant Query
    ai_query_payload = {
        "branch_id": branch_id,
        "query": "What were our most profitable dishes today?",
    }
    ai_res = await client.post("/api/v1/ai/assistant/query", json=ai_query_payload, headers=headers)
    assert ai_res.status_code == 200
    ai_data = ai_res.json()
    assert "insight" in ai_data
    assert len(ai_data["suggested_actions"]) >= 1
