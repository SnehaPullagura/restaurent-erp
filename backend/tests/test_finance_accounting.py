import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_finance_chart_of_accounts_and_balanced_journal(client: AsyncClient):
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

    # 2. Get/Initialize Chart of Accounts
    accs_res = await client.get(f"/api/v1/finance/accounts?org_id={org_id}", headers=headers)
    assert accs_res.status_code == 200
    accounts = accs_res.json()
    assert len(accounts) >= 5

    bank_acc = next(a for a in accounts if a["code"] == "1020")
    rev_acc = next(a for a in accounts if a["code"] == "4010")

    # 3. Post a Balanced Journal Entry (₹15,000 Debit Bank, ₹15,000 Credit Revenue)
    je_payload = {
        "organization_id": org_id,
        "branch_id": branch_id,
        "description": "Catering event advance payment",
        "lines": [
            {"account_id": bank_acc["id"], "entry_type": "DEBIT", "amount": 15000.0},
            {"account_id": rev_acc["id"], "entry_type": "CREDIT", "amount": 15000.0},
        ],
    }
    je_res = await client.post("/api/v1/finance/journal-entries", json=je_payload, headers=headers)
    assert je_res.status_code == 201
    je_data = je_res.json()
    assert je_data["total_amount"] == 15000.0
    assert je_data["is_posted"] is True

    # 4. Verify Unbalanced Entry is Rejected
    bad_payload = {
        "organization_id": org_id,
        "branch_id": branch_id,
        "description": "Invalid unbalanced transaction",
        "lines": [
            {"account_id": bank_acc["id"], "entry_type": "DEBIT", "amount": 5000.0},
            {"account_id": rev_acc["id"], "entry_type": "CREDIT", "amount": 4000.0},
        ],
    }
    bad_res = await client.post("/api/v1/finance/journal-entries", json=bad_payload, headers=headers)
    assert bad_res.status_code == 400

    # 5. Fetch P&L Statement
    pnl_res = await client.get(
        f"/api/v1/finance/profit-and-loss?org_id={org_id}&branch_id={branch_id}", headers=headers
    )
    assert pnl_res.status_code == 200
    pnl = pnl_res.json()
    assert "total_revenue" in pnl
    assert "gross_profit" in pnl
    assert "net_operating_profit" in pnl
