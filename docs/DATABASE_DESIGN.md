# Database Design & Schema Specification

## 1. Database Principles
1. **Relational Integrity**: Foreign keys, unique constraints, and checks enforce domain validity at the database engine level.
2. **UUID Primary Keys**: All primary entities use standard UUIDv4 (`uuid_generate_v4()`) to avoid ID enumeration and support safe offline or cross-branch data replication.
3. **Auditing Columns**: Every table inherits timestamp tracking:
   - `id`: UUID (Primary Key)
   - `created_at`: TIMESTAMP WITH TIME ZONE (DEFAULT CURRENT_TIMESTAMP)
   - `updated_at`: TIMESTAMP WITH TIME ZONE (DEFAULT CURRENT_TIMESTAMP)
   - `is_deleted`: BOOLEAN (DEFAULT FALSE - Soft Delete where appropriate)
4. **Tenant Isolation**: Multi-tenant queries filter by `organization_id` and `branch_id` with composite b-tree indexes on `(organization_id, branch_id)`.
5. **Immutable Ledgers**: `stock_ledger_entries` and `journal_lines` are append-only. Balance corrections are written as reversing entries.

---

## 2. Core Entity Relational Map

```text
organizations
  ├── brands
  │    └── branches
  │         ├── floors ── tables ── table_sessions
  │         ├── kitchen_stations
  │         ├── warehouses ── stock_balances ── stock_ledger_entries
  │         ├── employees ── attendance_records ── shift_assignments
  │         └── pos_sessions
  │
  ├── menus ── menu_categories ── menu_items ── menu_variants ── modifier_groups
  │                                    │
  │                                    └── recipes ── recipe_items ── ingredients
  │
  ├── orders ── order_items ── order_item_modifiers
  │     ├── kot_tickets ── kot_items
  │     ├── invoices ── tax_breakdowns
  │     └── payments ── payment_transactions
  │
  ├── suppliers ── purchase_requests ── purchase_orders ── goods_receipt_notes
  │
  ├── customers ── customer_profiles ── loyalty_accounts ── loyalty_transactions
  │
  └── chart_of_accounts ── journal_entries ── journal_lines
```

---

## 3. High-Volume Index Strategy

| Table | Index Columns | Purpose |
| :--- | :--- | :--- |
| `orders` | `(branch_id, created_at DESC)` | POS active order listings and daily sales rollups |
| `orders` | `(status, branch_id)` | Active order filtering for floor and cashier screens |
| `kot_tickets` | `(kitchen_station_id, status, created_at)` | Real-time KDS queue rendering |
| `stock_ledger_entries` | `(ingredient_id, warehouse_id, created_at)` | Inventory valuation and running balance calculations |
| `journal_lines` | `(account_id, created_at)` | General ledger transaction history and trial balance queries |
| `audit_logs` | `(entity_name, entity_id, created_at)` | Entity revision history lookup |
