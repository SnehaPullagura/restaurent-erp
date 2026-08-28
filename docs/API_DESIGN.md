# API Design & Contract Specification

## 1. RESTful Standards

- **Base URL**: `/api/v1`
- **Content-Type**: `application/json`
- **Authentication**: `Authorization: Bearer <JWT_ACCESS_TOKEN>`
- **Multi-Branch Context**: `X-Branch-ID: <UUID>` header for branch-scoped requests.

---

## 2. Standard Response Envelope

All API endpoints return responses adhering to a uniform structure:

### Successful Response
```json
{
  "success": true,
  "data": { ... },
  "meta": {
    "page": 1,
    "page_size": 20,
    "total_records": 150,
    "total_pages": 8
  },
  "request_id": "c6a7e0e8-0524-4ec5-bfe5-d856b3e34b12",
  "timestamp": "2026-08-28T12:00:00Z"
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ORDER_ALREADY_SETTLED",
    "message": "Cannot modify items on an order that has already been billed and paid.",
    "details": [
      {
        "field": "order_id",
        "issue": "Order status is COMPLETED"
      }
    ]
  },
  "request_id": "c6a7e0e8-0524-4ec5-bfe5-d856b3e34b12",
  "timestamp": "2026-08-28T12:00:00Z"
}
```

---

## 3. Canonical API Routes Summary

| Domain | Route Prefix | Key Endpoints |
| :--- | :--- | :--- |
| **Auth** | `/api/v1/auth` | `/login`, `/refresh`, `/logout`, `/me`, `/mfa/verify` |
| **Orgs** | `/api/v1/organizations` | `/`, `/{id}`, `/brands`, `/branches` |
| **Tables** | `/api/v1/tables` | `/floors`, `/sections`, `/tables`, `/tables/{id}/status`, `/sessions` |
| **Menu** | `/api/v1/menu` | `/categories`, `/items`, `/modifiers`, `/publish` |
| **Recipes** | `/api/v1/recipes` | `/`, `/{id}`, `/{id}/cost`, `/{id}/bom` |
| **POS** | `/api/v1/pos` | `/sessions/open`, `/sessions/close`, `/quick-sale`, `/cart` |
| **Orders** | `/api/v1/orders` | `/`, `/{id}`, `/{id}/items`, `/{id}/status`, `/{id}/cancel` |
| **Kitchen** | `/api/v1/kitchen` | `/stations`, `/kds/queue`, `/kds/tickets/{id}/bump`, `/kot` |
| **Inventory**| `/api/v1/inventory` | `/ingredients`, `/balances`, `/movements`, `/transfers`, `/adjustments` |
| **Procure** | `/api/v1/procurement` | `/requests`, `/purchase-orders`, `/goods-receipts`, `/returns` |
| **Suppliers**| `/api/v1/suppliers` | `/`, `/{id}`, `/{id}/agreements`, `/{id}/performance` |
| **Wastage** | `/api/v1/wastage` | `/records`, `/records/{id}/investigate` |
| **Payments** | `/api/v1/payments` | `/initiate`, `/verify`, `/split`, `/refunds` |
| **Billing** | `/api/v1/billing` | `/invoices`, `/invoices/{id}/pdf`, `/tax-summary` |
| **CRM** | `/api/v1/customers` | `/`, `/{id}`, `/{id}/history`, `/{id}/feedback` |
| **Loyalty** | `/api/v1/loyalty` | `/accounts`, `/earn`, `/redeem`, `/tiers` |
| **HR** | `/api/v1/workforce` | `/employees`, `/attendance/clock-in`, `/attendance/clock-out`, `/shifts`, `/payroll` |
| **Finance** | `/api/v1/finance` | `/chart-of-accounts`, `/journal-entries`, `/ledger`, `/profit-and-loss` |
| **Reports** | `/api/v1/reports` | `/sales`, `/food-cost`, `/pmix`, `/wastage`, `/tax` |
| **AI** | `/api/v1/ai` | `/profit-engine/margins`, `/food-cost/variance`, `/forecast/demand`, `/assistant/query` |
