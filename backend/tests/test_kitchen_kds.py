import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_kitchen_station_and_kot_bump_lifecycle(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    branch_id = orgs_res.json()[0]["branches"][0]["id"]
    org_id = orgs_res.json()[0]["id"]

    # 2. Create Kitchen Station (Grill & Tandoor)
    station_res = await client.post(
        "/api/v1/kitchen/stations",
        json={"branch_id": branch_id, "name": "Grill & Tandoor", "code": "GRILL-01"},
        headers=headers,
    )
    assert station_res.status_code == 201
    station_id = station_res.json()["id"]

    # 3. Create KOT Ticket
    kot_payload = {
        "order_id": "00000000-0000-0000-0000-000000000000",
        "branch_id": branch_id,
        "station_id": station_id,
        "table_name": "Table T-05",
        "server_name": "Sarah",
        "priority": "HIGH",
        "target_prep_time_minutes": 12,
        "items": [
            {
                "order_item_id": "00000000-0000-0000-0000-000000000001",
                "name": "Tandoori Chicken Tikka",
                "quantity": 2,
                "modifiers_text": "Extra Spicy",
            }
        ],
    }
    kot_res = await client.post("/api/v1/kitchen/kot", json=kot_payload, headers=headers)
    assert kot_res.status_code == 201
    ticket = kot_res.json()
    ticket_id = ticket["id"]
    assert ticket["status"] == "NEW"
    assert len(ticket["items"]) == 1

    # 4. Bump ticket to PREPARING
    bump1_res = await client.post(
        f"/api/v1/kitchen/kds/tickets/{ticket_id}/bump",
        json={"new_status": "PREPARING"},
        headers=headers,
    )
    assert bump1_res.status_code == 200
    assert bump1_res.json()["status"] == "PREPARING"
    assert bump1_res.json()["started_at"] is not None

    # 5. Bump ticket to READY
    bump2_res = await client.post(
        f"/api/v1/kitchen/kds/tickets/{ticket_id}/bump",
        json={"new_status": "READY"},
        headers=headers,
    )
    assert bump2_res.status_code == 200
    assert bump2_res.json()["status"] == "READY"
    assert bump2_res.json()["ready_at"] is not None

    # 6. Verify ticket in KDS active queue
    queue_res = await client.get(f"/api/v1/kitchen/kds/queue?branch_id={branch_id}", headers=headers)
    assert queue_res.status_code == 200
    queue = queue_res.json()
    assert any(t["id"] == ticket_id for t in queue)
