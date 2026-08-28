import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_procurement_lifecycle_and_grn(client: AsyncClient):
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

    # 2. Create Supplier
    sup_res = await client.post(
        "/api/v1/procurement/suppliers",
        json={
            "organization_id": org_id,
            "name": "Direct Farm Fresh Ltd",
            "code": "SUP-DFF-01",
            "contact_person": "Vikram Seth",
            "phone": "+91 9988776655",
            "payment_terms_days": 30,
        },
        headers=headers,
    )
    assert sup_res.status_code == 201
    supplier_id = sup_res.json()["id"]

    # 3. Create Ingredient & Warehouse
    ing_res = await client.post(
        "/api/v1/recipes/ingredients",
        json={"name": "Basmati Rice Grade A", "code": "ING-RCE-PO", "primary_unit": "KG", "standard_cost": 100.0, "organization_id": org_id},
        headers=headers,
    )
    ingredient_id = ing_res.json()["id"]

    wh_res = await client.post(
        "/api/v1/inventory/warehouses",
        json={"name": "Dry Storage #1", "code": "WH-DRY-01", "is_primary": True, "branch_id": branch_id},
        headers=headers,
    )
    warehouse_id = wh_res.json()["id"]

    # 4. Issue Purchase Order (50 KG @ ₹100 = 5000 + 5% tax 250 = 5250)
    po_payload = {
        "organization_id": org_id,
        "branch_id": branch_id,
        "supplier_id": supplier_id,
        "items": [
            {
                "ingredient_id": ingredient_id,
                "quantity": 50.0,
                "unit": "KG",
                "unit_price": 100.0,
            }
        ],
    }
    po_res = await client.post("/api/v1/procurement/purchase-orders", json=po_payload, headers=headers)
    assert po_res.status_code == 201
    po_data = po_res.json()
    po_id = po_data["id"]
    assert po_data["subtotal_amount"] == 5000.0
    assert po_data["tax_amount"] == 250.0
    assert po_data["total_amount"] == 5250.0
    assert po_data["status"] == "ISSUED"

    # 5. Process Goods Receipt Note (GRN)
    grn_payload = {
        "purchase_order_id": po_id,
        "branch_id": branch_id,
        "warehouse_id": warehouse_id,
        "supplier_invoice_number": "INV-SUP-8899",
    }
    grn_res = await client.post("/api/v1/procurement/goods-receipt", json=grn_payload, headers=headers)
    assert grn_res.status_code == 201
    assert grn_res.json()["status"] == "VERIFIED"

    # 6. Verify Stock Ledger has PURCHASE_RECEIPT of +50 KG
    ledger_res = await client.get(f"/api/v1/inventory/ledger?branch_id={branch_id}", headers=headers)
    assert ledger_res.status_code == 200
    entries = ledger_res.json()
    assert any(e["movement_type"] == "PURCHASE_RECEIPT" and e["quantity_change"] == 50.0 for e in entries)
