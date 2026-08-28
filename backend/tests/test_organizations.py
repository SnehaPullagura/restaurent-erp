import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_organization_and_branch_creation(client: AsyncClient):
    # 1. Login as Superadmin
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Create a new Organization
    org_payload = {
        "name": "Spice Route Restaurant Group",
        "legal_name": "Spice Route Hospitality LLP",
        "tax_identifier": "29BBBBB1111B1Z2",
        "currency": "INR",
        "timezone": "Asia/Kolkata",
    }
    org_res = await client.post("/api/v1/organizations", json=org_payload, headers=headers)
    assert org_res.status_code == 201
    org_data = org_res.json()
    org_id = org_data["id"]
    assert org_data["name"] == "Spice Route Restaurant Group"

    # 3. Create a Branch in the Organization
    branch_payload = {
        "name": "Indiranagar High Street",
        "code": "SPICE-IND-01",
        "city": "Bengaluru",
        "state": "Karnataka",
        "country": "India",
    }
    branch_res = await client.post(
        f"/api/v1/organizations/{org_id}/branches", json=branch_payload, headers=headers
    )
    assert branch_res.status_code == 201
    branch_data = branch_res.json()
    assert branch_data["code"] == "SPICE-IND-01"

    # 4. List Branches
    list_res = await client.get(f"/api/v1/organizations/{org_id}/branches", headers=headers)
    assert list_res.status_code == 200
    branches = list_res.json()
    assert len(branches) >= 1
    assert any(b["code"] == "SPICE-IND-01" for b in branches)
