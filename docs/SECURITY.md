# Security, RBAC & Audit Specification

## 1. Authentication & Session Security
- **Password Hashing**: Passwords stored using PBKDF2 / Argon2 with minimum 12 salt rounds.
- **JWT Lifecycles**:
  - Access Token: Short-lived (15 minutes), signed with `RS256` or `HS256` secret key.
  - Refresh Token: Long-lived (7 days), stored hashed in Redis / DB session store with rotation on every use.
- **Multi-Factor Authentication (MFA)**: TOTP / Authenticator App support for Admin and Finance roles.

---

## 2. Granular RBAC Permissions

Permissions are scoped by entity and action (`<domain>.<action>`):

```text
# Identity & Org
org.view, org.manage, branch.view, branch.manage, user.view, user.manage, role.manage

# Floor & Menu
table.view, table.status, menu.view, menu.create, menu.update, menu.delete, recipe.view, recipe.manage

# POS & Kitchen
pos.access, order.create, order.update, order.cancel, order.discount, kot.view, kot.bump

# Inventory & Procurement
inventory.view, inventory.adjust, inventory.transfer, purchase.create, purchase.approve, supplier.manage

# Finance & HR
finance.view, journal.post, expense.approve, employee.manage, attendance.manage, payroll.run

# AI & Analytics
reports.view, analytics.view, ai.query
```

---

## 3. Immutable Audit Trail

All state-modifying HTTP requests pass through the `AuditMiddleware` and write to the `audit_logs` table:

```sql
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID NOT NULL,
    branch_id UUID,
    user_id UUID,
    action VARCHAR(100) NOT NULL,
    entity_name VARCHAR(100) NOT NULL,
    entity_id UUID NOT NULL,
    before_value JSONB,
    after_value JSONB,
    ip_address VARCHAR(45),
    user_agent TEXT,
    request_id UUID NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
```
