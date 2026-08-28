import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_multibranch_transfers_and_hq_comparison(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    org_id = orgs_res.json()[0]["id"]
    branch1_id = orgs_res.json()[0]["branches"][0]["id"]

    # 2. Create Branch 2
    b2_res = await client.post(
        f"/api/v1/organizations/{org_id}/branches",
        json={"name": "Koramangala 5th Block", "code": "KOR-02", "city": "Bengaluru", "country": "India"},
        headers=headers,
    )
    assert b2_res.status_code == 201
    branch2_id = b2_res.json()["id"]

    # 3. Create Warehouses in Branch 1 and Branch 2
    wh1_res = await client.post(
        "/api/v1/inventory/warehouses",
        json={"name": "WH Branch 1", "code": "WH-B1", "is_primary": True, "branch_id": branch1_id},
        headers=headers,
    )
    wh1_id = wh1_res.json()["id"]

    wh2_res = await client.post(
        "/api/v1/inventory/warehouses",
        json={"name": "WH Branch 2", "code": "WH-B2", "is_primary": True, "branch_id": branch2_id},
        headers=headers,
    )
    wh2_id = wh2_res.json()["id"]

    # 4. Create Ingredient (Saffron)
    ing_res = await client.post(
        "/api/v1/recipes/ingredients",
        json={"name": "Saffron Essence", "code": "ING-SFR", "primary_unit": "GRAM", "standard_cost": 50.0, "organization_id": org_id},
        headers=headers,
    )
    ingredient_id = ing_res.json()["id"]

    # 5. Initiate Inter-Branch Transfer (Branch 1 -> Branch 2, 100g Saffron)
    tr_payload = {
        "organization_id": org_id,
        "source_branch_id": branch1_id,
        "destination_branch_id": branch2_id,
        "source_warehouse_id": wh1_id,
        "destination_warehouse_id": wh2_id,
        "ingredient_id": ingredient_id,
        "quantity": 100.0,
        "unit": "GRAM",
        "notes": "Emergency stock support for weekend rush",
    }
    tr_res = await client.post("/api/v1/multibranch/transfers", json=tr_payload, headers=headers)
    assert tr_res.status_code == 201
    transfer_data = tr_res.json()
    transfer_id = transfer_data["id"]
    assert transfer_data["status"] == "INITIATED"

    # 6. Dispatch Transfer (Leaves Branch 1)
    disp_res = await client.post(f"/api/v1/multibranch/transfers/{transfer_id}/dispatch", headers=headers)
    assert disp_res.status_code == 200
    assert disp_res.json()["status"] == "IN_TRANSIT"

    # 7. Receive Transfer (Arrives at Branch 2)
    rec_res = await client.post(f"/api/v1/multibranch/transfers/{transfer_id}/receive", headers=headers)
    assert rec_res.status_code == 200
    assert rec_res.json()["status"] == "RECEIVED"

    # 8. Check HQ Comparison Analytics
    hq_res = await client.get(f"/api/v1/multibranch/analytics/comparison?org_id={org_id}", headers=headers)
    assert hq_res.status_code == 200
    hq_data = hq_res.json()
    assert len(hq_data["branches"]) >= 2
    assert hq_data["total_network_revenue"] > 0
