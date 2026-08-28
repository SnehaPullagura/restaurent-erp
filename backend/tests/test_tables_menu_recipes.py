import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_tables_and_floors_lifecycle(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Get organizations to find default branch
    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    branch_id = orgs_res.json()[0]["branches"][0]["id"]

    # 3. Create Floor
    floor_res = await client.post(
        "/api/v1/tables/floors",
        json={"name": "Ground Floor Dining", "level_number": 1, "branch_id": branch_id},
        headers=headers,
    )
    assert floor_res.status_code == 201
    floor_id = floor_res.json()["id"]

    # 4. Create Section
    sec_res = await client.post(
        "/api/v1/tables/sections",
        json={"floor_id": floor_id, "name": "Main Hall", "is_outdoor": False},
        headers=headers,
    )
    assert sec_res.status_code == 201
    section_id = sec_res.json()["id"]

    # 5. Create Dining Table
    table_res = await client.post(
        "/api/v1/tables",
        json={
            "branch_id": branch_id,
            "section_id": section_id,
            "table_number": "T-101",
            "capacity": 4,
            "shape": "RECTANGLE",
        },
        headers=headers,
    )
    assert table_res.status_code == 201
    table_id = table_res.json()["id"]
    assert table_res.json()["status"] == "AVAILABLE"

    # 6. Update Table Status to OCCUPIED
    patch_res = await client.patch(
        f"/api/v1/tables/{table_id}/status",
        json={"status": "OCCUPIED"},
        headers=headers,
    )
    assert patch_res.status_code == 200
    assert patch_res.json()["status"] == "OCCUPIED"


@pytest.mark.asyncio
async def test_menu_and_recipe_bom_costing(client: AsyncClient):
    # 1. Login
    login_res = await client.post(
        "/api/v1/auth/login",
        json={"email": "admin@restaurantos.io", "password": "AdminPassword@123"},
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    orgs_res = await client.get("/api/v1/organizations", headers=headers)
    org_id = orgs_res.json()[0]["id"]

    # 2. Create Menu & Category
    menu_res = await client.post(
        "/api/v1/menu",
        json={"name": "A La Carte Menu", "code": "ALC-2026", "organization_id": org_id},
        headers=headers,
    )
    assert menu_res.status_code == 201
    menu_id = menu_res.json()["id"]

    cat_res = await client.post(
        "/api/v1/menu/categories",
        json={"menu_id": menu_id, "name": "Main Course", "slug": "main-course"},
        headers=headers,
    )
    assert cat_res.status_code == 201
    category_id = cat_res.json()["id"]

    # 3. Create Menu Item (Butter Chicken)
    item_res = await client.post(
        "/api/v1/menu/items",
        json={
            "category_id": category_id,
            "name": "Butter Chicken",
            "code": "BC-01",
            "base_price": 400.0,
            "preparation_time_minutes": 15,
            "is_vegetarian": False,
            "tax_rate_percentage": 5.0,
        },
        headers=headers,
    )
    assert item_res.status_code == 201
    item_id = item_res.json()["id"]

    # 4. Create Ingredients (Chicken, Butter)
    ing1_res = await client.post(
        "/api/v1/recipes/ingredients",
        json={"name": "Raw Chicken", "code": "ING-CHK", "primary_unit": "GRAM", "standard_cost": 0.25, "organization_id": org_id},
        headers=headers,
    )
    assert ing1_res.status_code == 201
    ing1_id = ing1_res.json()["id"]

    ing2_res = await client.post(
        "/api/v1/recipes/ingredients",
        json={"name": "Dairy Butter", "code": "ING-BTR", "primary_unit": "GRAM", "standard_cost": 0.50, "organization_id": org_id},
        headers=headers,
    )
    assert ing2_res.status_code == 201
    ing2_id = ing2_res.json()["id"]

    # 5. Create Recipe BOM: 200g Chicken (200*0.25=50) + 50g Butter (50*0.5=25) = 75 + 10% prep waste = 82.5
    recipe_res = await client.post(
        "/api/v1/recipes",
        json={
            "organization_id": org_id,
            "menu_item_id": item_id,
            "name": "Standard Butter Chicken Portion",
            "yield_quantity": 1.0,
            "yield_unit": "PORTION",
            "waste_factor_percentage": 10.0,
            "items": [
                {"ingredient_id": ing1_id, "quantity": 200.0, "unit": "GRAM", "unit_cost": 0.25, "waste_percentage": 0.0},
                {"ingredient_id": ing2_id, "quantity": 50.0, "unit": "GRAM", "unit_cost": 0.50, "waste_percentage": 0.0},
            ],
        },
        headers=headers,
    )
    assert recipe_res.status_code == 201
    recipe_data = recipe_res.json()
    assert recipe_data["total_estimated_cost"] == 82.5

    # 6. Check Recipe Cost Summary Endpoint
    cost_summary_res = await client.get(f"/api/v1/recipes/{recipe_data['id']}/cost", headers=headers)
    assert cost_summary_res.status_code == 200
    summary = cost_summary_res.json()
    assert summary["selling_price"] == 400.0
    assert summary["total_cost"] == 82.5
    assert summary["gross_profit_amount"] == 317.5
    assert summary["food_cost_percentage"] == 20.62 or round(summary["food_cost_percentage"], 1) == 20.6
