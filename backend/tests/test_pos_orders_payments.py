import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_order_creation_and_payment_settlement_workflow(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Get Organization and Branch
    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    org_id = orgs_res.json()[0]["id"]
    branch_id = orgs_res.json()[0]["branches"][0]["id"]

    # 3. Create Menu & Item
    menu_res = await client.post(
        "/api/v1/menu",
        json={"name": "Dinner Menu", "code": "DIN-01", "organization_id": org_id},
        headers=headers,
    )
    menu_id = menu_res.json()["id"]

    cat_res = await client.post(
        "/api/v1/menu/categories",
        json={"menu_id": menu_id, "name": "Biryani", "slug": "biryani"},
        headers=headers,
    )
    category_id = cat_res.json()["id"]

    item_res = await client.post(
        "/api/v1/menu/items",
        json={
            "category_id": category_id,
            "name": "Hyderabadi Chicken Biryani",
            "code": "HYD-BR-01",
            "base_price": 300.0,
            "preparation_time_minutes": 15,
            "tax_rate_percentage": 5.0,
        },
        headers=headers,
    )
    item_id = item_res.json()["id"]

    # 4. Create an Order with 2x Chicken Biryani (2 * 300 = 600 + 5% tax 30 = 630)
    order_payload = {
        "organization_id": org_id,
        "branch_id": branch_id,
        "service_type": "DINE_IN",
        "guest_count": 2,
        "items": [
            {
                "menu_item_id": item_id,
                "name": "Hyderabadi Chicken Biryani",
                "unit_price": 300.0,
                "quantity": 2,
                "course_sequence": 1,
            }
        ],
    }
    order_res = await client.post("/api/v1/orders", json=order_payload, headers=headers)
    assert order_res.status_code == 201
    order_data = order_res.json()
    order_id = order_data["id"]

    assert order_data["subtotal_amount"] == 600.0
    assert order_data["tax_amount"] == 30.0
    assert order_data["total_payable"] == 630.0
    assert order_data["status"] == "CONFIRMED"

    # 5. Apply a 30.0 discount
    discount_res = await client.post(
        f"/api/v1/orders/{order_id}/discount",
        json={"discount_amount": 30.0, "discount_reason": "Promotional Voucher"},
        headers=headers,
    )
    assert discount_res.status_code == 200
    assert discount_res.json()["discount_amount"] == 30.0
    assert discount_res.json()["total_payable"] == 600.0

    # 6. Settle Payment via Split (₹400 UPI + ₹200 Cash)
    payment_payload = {
        "order_id": order_id,
        "branch_id": branch_id,
        "transactions": [
            {"method": "UPI", "amount": 400.0, "transaction_reference": "UPI-REF-98124"},
            {"method": "CASH", "amount": 200.0},
        ],
        "tip_amount": 0.0,
    }
    pay_res = await client.post("/api/v1/payments/settle", json=payment_payload, headers=headers)
    assert pay_res.status_code == 201
    pay_data = pay_res.json()
    assert pay_data["status"] == "SETTLED"
    assert len(pay_data["transactions"]) == 2

    # 7. Verify Order is now COMPLETED
    completed_order = await client.get(f"/api/v1/orders/{order_id}", headers=headers)
    assert completed_order.json()["status"] == "COMPLETED"
