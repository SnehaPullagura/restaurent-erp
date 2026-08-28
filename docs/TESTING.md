# Testing Strategy

## 1. Testing Pyramid

```text
       / \
      /   \      End-to-End Tests (Playwright / Cypress)
     / E2E \     - Full Ordering, KDS, Stock & Finance Workflow
    /-------\
   /         \   Integration Tests (pytest + TestClient / Testcontainers)
  / Integrat. \  - API endpoints, DB constraints, Event subscribers
 /-------------\
/               \ Unit Tests (pytest)
/   Unit Tests   \ - Recipe costing, Tax/Discount math, GL Invariance, State machines
-----------------
```

## 2. Mandatory Quality Gates
1. **Zero Dead Code & Zero Duplicate Entities**: No parallel implementations of orders or payments.
2. **Type Safety**: Full typing in Python (Pydantic v2 + strict MyPy) and TypeScript (Strict mode).
3. **Financial Invariant Check**: Automated tests guarantee that $\sum \text{Debits} == \sum \text{Credits}$ across all journal fixtures.
4. **Coverage Target**: Minimum 85%+ domain business logic test coverage.
