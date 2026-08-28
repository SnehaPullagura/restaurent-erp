import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient):
    response = await client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "RestaurantOS ERP" in data["app"]


@pytest.mark.asyncio
async def test_superadmin_login_and_token_refresh(client: AsyncClient):
    # 1. Login with seeded superadmin credentials
    login_payload = {
        "email": "admin@restaurantos.io",
        "password": "AdminPassword@123",
    }
    response = await client.post("/api/v1/auth/login", json=login_payload)
    assert response.status_code == 200
    token_data = response.json()
    assert "access_token" in token_data
    assert "refresh_token" in token_data
    assert token_data["user"]["is_superadmin"] is True

    access_token = token_data["access_token"]
    refresh_token = token_data["refresh_token"]

    # 2. Access protected /auth/me
    headers = {"Authorization": f"Bearer {access_token}"}
    me_response = await client.get("/api/v1/auth/me", headers=headers)
    assert me_response.status_code == 200
    assert me_response.json()["email"] == "admin@restaurantos.io"

    # 3. Refresh token
    refresh_response = await client.post(
        "/api/v1/auth/refresh", json={"refresh_token": refresh_token}
    )
    assert refresh_response.status_code == 200
    new_tokens = refresh_response.json()
    assert "access_token" in new_tokens
    assert new_tokens["access_token"] != access_token


@pytest.mark.asyncio
async def test_unauthorized_access(client: AsyncClient):
    # Attempt accessing protected endpoint without token
    response = await client.get("/api/v1/auth/me")
    assert response.status_code == 401
