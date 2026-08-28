# Technical Architecture Specification

## 1. Architectural Style: Modular Monolith + Event-Driven Core

RestaurantOS ERP uses a **Modular Monolith** architecture with an internal Event-Driven Backbone.

### Rationale
- **High Cohesion & Strong Domain Boundaries**: Enables 38 distinct business domains to maintain isolated schema definitions, service interfaces, and tests without the operational latency and distributed transaction failures of microservices at initial launch.
- **Zero Duplication**: Shared core libraries (database engine, event dispatcher, workflow engine, auditing middleware) are centralized.
- **Future Extraction Readiness**: Each domain is decoupled; high-volume domains (such as POS Order Ingestion or KDS WebSocket dispatch) can be independently extracted into microservices without rewriting domain business logic.

```text
+-----------------------------------------------------------------------------------+
|                                 CLIENT APPLICATIONS                               |
|       Next.js 14 Web Portal  |  High-Speed POS Terminal  |  Touch KDS Screen      |
+-----------------------------------------------------------------------------------+
                                         |
                                   HTTPS / WSS
                                         |
+-----------------------------------------------------------------------------------+
|                                FASTAPI API GATEWAY                                |
|        Rate Limiting  |  CORS  |  Request ID  |  Auth / JWT  |  RBAC Guard        |
+-----------------------------------------------------------------------------------+
                                         |
+-----------------------------------------------------------------------------------+
|                               DOMAIN MODULES (38)                                 |
|                                                                                   |
|  [Identity]   [Org/Branch]  [Floor/Table]  [Menu]        [Recipe BOM]   [POS/Order]  |
|  [Kitchen/KDS][Inventory]   [Procurement]  [Suppliers]   [Wastage]      [Pricing]    |
|  [Payments]   [Billing/Tax] [CRM/Loyalty]  [Reservation] [Workforce]    [Payroll]    |
|  [Finance/GL] [Fixed Asset] [Maintenance]  [HQ/Multi]    [BI/Reporting] [AI Engine]  |
+-----------------------------------------------------------------------------------+
        |                         |                                  |
        v                         v                                  v
+------------------+     +-------------------+              +------------------+
| PostgreSQL 16 DB |     |  Domain Event Bus |              |   Redis Cache &  |
| (ACID / Relational)     | (In-Memory / Queue)|              |   Session Store  |
+------------------+     +-------------------+              +------------------+
                                  |
                                  v
                         +-------------------+
                         |   Celery Workers  |
                         |  (Async Tasks, AI |
                         |   Forecasts, BI)  |
                         +-------------------+
```

---

## 2. Domain Layering Structure

Every domain within `backend/app/domains/<domain_name>` follows a clean 4-tier layer pattern:

```text
domains/orders/
├── api/                  # FastAPI routers, Request/Response schemas, HTTP status codes
│   ├── v1/
│   │   ├── endpoints.py
│   │   └── schemas.py
├── application/          # Use cases, orchestrators, command/query handlers
│   ├── order_service.py
│   └── payment_handler.py
├── domain/               # Core business logic, entities, value objects, state machines, domain events
│   ├── models.py         # SQLAlchemy domain entity models
│   ├── state_machine.py  # Order status transition rules
│   └── events.py         # OrderCreated, OrderCompleted domain events
├── infrastructure/       # Repository implementations, external adapters, DB queries
│   └── order_repository.py
└── tests/                # Domain-specific unit & integration test suites
    ├── test_order_service.py
    └── test_order_state.py
```

---

## 3. Communication Patterns

1. **Synchronous In-Process Invocations**: Cross-domain calls go through defined Application Services or Interfaces (e.g. `OrderService` calls `RecipeService.get_recipe_bom()`).
2. **Asynchronous Domain Events**: Asynchronous side-effects (e.g., deducting inventory balances upon order completion, posting double-entry journal entries upon payment settlement) are broadcasted via the `DomainEventBus`.
3. **Real-time WebSockets**: KDS and POS updates are dispatched through Redis Pub/Sub channels to connected WebSocket clients for sub-50ms screen refresh.
