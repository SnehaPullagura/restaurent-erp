import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_inventory_ledger_movements_and_wastage(client: AsyncClient):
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

    # 2. Create Warehouse (Main Pantry)
    wh_res = await client.post(
        "/api/v1/inventory/warehouses",
        json={"name": "Central Kitchen Walk-in", "code": "WH-MAIN-01", "is_primary": True, "branch_id": branch_id},
        headers=headers,
    )
    assert wh_res.status_code == 201
    warehouse_id = wh_res.json()["id"]

    # 3. Create Ingredient (Paneer)
    ing_res = await client.post(
        "/api/v1/recipes/ingredients",
        json={"name": "Fresh Paneer", "code": "ING-PNR-TEST", "primary_unit": "KG", "standard_cost": 300.0, "organization_id": org_id},
        headers=headers,
    )
    assert ing_res.status_code == 201
    ingredient_id = ing_res.json()["id"]

    # 4. Record a Wastage Entry (2.5 KG Paneer spoiled = 2.5 * 300 = 750 loss)
    waste_payload = {
        "branch_id": branch_id,
        "warehouse_id": warehouse_id,
        "ingredient_id": ingredient_id,
        "quantity": 2.5,
        "unit": "KG",
        "reason": "SPOILAGE",
        "investigation_notes": "Fridge temperature spike over weekend",
    }
    waste_res = await client.post("/api/v1/inventory/wastage", json=waste_payload, headers=headers)
    assert waste_res.status_code == 201
    waste_data = waste_res.json()
    assert waste_data["total_cost"] == 750.0
    assert waste_data["reason"] == "SPOILAGE"

    # 5. Check Immutable Stock Ledger
    ledger_res = await client.get(f"/api/v1/inventory/ledger?branch_id={branch_id}", headers=headers)
    assert ledger_res.status_code == 200
    entries = ledger_res.json()
    assert len(entries) >= 1
    assert any(e["movement_type"] == "WASTAGE" and e["quantity_change"] == -2.5 for e in entries)
