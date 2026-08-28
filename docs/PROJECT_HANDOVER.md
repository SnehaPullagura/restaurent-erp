# RESTAURANT ERP SYSTEM

## Product & Technical Handover Document

**Project Type:** Enterprise Restaurant Management ERP  
**Working Product Name:** RestaurantOS ERP  
**Target:** Production-grade, scalable, multi-branch Restaurant ERP  
**Architecture:** Modular Monolith + Event-Driven Architecture  
**Target Codebase:** 70,000+ meaningful lines of code  
**Primary Deployment:** Web-based enterprise application  
**Initial Market:** Restaurant / Café / QSR / Multi-Outlet Restaurant Groups  
**Document Status:** Master Handover Specification  
**Ownership:** Project Owner / Product Owner  

---

# 1. Executive Summary

RestaurantOS ERP is an enterprise Restaurant Management and ERP platform designed to manage the complete operational lifecycle of restaurants.

The platform connects:
* Front-office operations
* Point of Sale (POS)
* Table management
* Order management
* Kitchen operations (KOT & KDS)
* Menu management
* Recipe & BOM management
* Inventory & Stock Ledger
* Procurement & Suppliers
* Wastage management
* Billing, Invoicing & Tax
* Multi-method Payments & Split Bills
* Customer CRM & Loyalty Programs
* Table Reservations
* Employee Management & Shift Rosters
* Biometric/PIN Attendance
* Jurisdictional Payroll Engine
* Expense Management
* Double-Entry Finance & General Ledger
* Asset Management & Maintenance
* Multi-branch HQ Operations
* BI Reporting & Analytics
* AI-assisted Restaurant Operations (Profit Engine, Food Cost Variance, Demand Forecasting)

The system is not intended to be a simple billing application.

The product objective is to provide a unified operational platform where restaurant management can understand:
**what was sold → what was consumed → what was purchased → what was wasted → what it cost → what was earned → what was profitable.**

---

# 2. Product Vision & Principles

### Single Source of Truth
Each business concept has one canonical representation across the database and application layers. One `Order` entity supports `DINE_IN`, `TAKEAWAY`, `DELIVERY`, and `QUICK_SALE` service types.

### No Artificial Duplication
No duplicate entities, services, APIs, or business logic. All business rules are centralized in the backend domain layer.

### Immutable Auditability
All state-modifying operations record:
* User ID
* Action type
* Entity & Entity ID
* Branch ID
* Before-value & After-value diff
* Timestamp & Request ID

### Configuration Over Hard-Coding
Taxes, service charges, discounts, approval limits, operating hours, and reorder levels are fully configurable.

---

# 3. Target User Roles & RBAC Matrix

1. **System Administrator**: Full platform governance and tenant management.
2. **Organization Administrator**: Multi-branch group governance.
3. **Branch Manager**: Outlet-specific operations and financial oversight.
4. **Restaurant Manager / Floor Supervisor**: Tables, guest experiences, and reservations.
5. **Cashier / POS Operator**: High-speed order entry, bill generation, and payment settlement.
6. **Waiter / Server**: Table assignments, taking orders, and course firing.
7. **Chef / Kitchen Manager**: KDS terminal, station queues, preparation timers, and recipe lookup.
8. **Inventory Manager**: Stock intake, batch tracking, warehouse transfers, and wastage logging.
9. **Purchase Manager**: Vendor relationships, purchase requests, RFQs, POs, and goods receipts.
10. **Accountant / Finance Manager**: Chart of accounts, journal entries, ledger audit, AP/AR, and P&L.
11. **HR Manager**: Employees, shift scheduling, attendance approvals, and payroll runs.
12. **Auditor**: Read-only compliance access to all historical transactions, logs, and ledgers.

---

# 4. Domain Inventory (38 Domains)

```text
01  Organization & Branch Management
02  Identity, Authentication & RBAC
03  Restaurant Configuration & Operating Rules
04  Floor & Table Management
05  Menu Management & Pricing
06  Recipe & Bill of Materials (BOM)
07  Point of Sale (POS)
08  Order Lifecycle Management
09  Kitchen Display System (KDS) & KOT Routing
10  Table Reservations & Waitlist
11  Ledger-Driven Inventory & Stock Ledger
12  Procurement & Purchase Orders
13  Supplier Management & Performance
14  Goods Receiving & Quality Inspection
15  Wastage Management & Investigation
16  Pricing Rules, Discounts & Promotions
17  Payments & Multi-Method Settlement
18  Billing, Invoicing & Multi-Component Tax
19  Customer Relationship Management (CRM)
20  Loyalty Programs & Rewards Ledger
21  Delivery Dispatch & Driver Management
22  Employee Directory & HR Management
23  Attendance & Time Tracking
24  Shift Management & Cash Reconciliation
25  Jurisdictional Payroll Engine
26  Expense Tracking & Reimbursements
27  Financial Accounting & General Ledger
28  Fixed Asset Management
29  Preventive & Corrective Maintenance
30  Multi-Branch HQ Management
31  Operational Reporting Suite
32  Business Intelligence & KPIs
33  Multi-Channel Notification System
34  Configurable Workflow & Approval Engine
35  Audit Trail & Compliance
36  External Integrations (Payment Gateways, Delivery)
37  AI Engines (Profit Engine, Food Cost Variance, Forecasting)
38  Platform Infrastructure & Observability
```

---

# 5. Technology Stack

* **Frontend**: Next.js 14+ (App Router), TypeScript, Tailwind CSS, Lucide React, Zustand, React Query.
* **Backend**: Python 3.11+, FastAPI, SQLAlchemy 2.0 (Async/Declarative), Pydantic v2, Alembic.
* **Database**: PostgreSQL 16 (Relational, JSONB, Constraints).
* **Caching & Queues**: Redis 7, Celery + RabbitMQ.
* **Search & Analytics**: OpenSearch / PostgreSQL Full-Text.
* **AI/ML**: Python, Pandas, NumPy, scikit-learn, statsmodels.
* **Infrastructure**: Docker, Docker Compose, Nginx, Prometheus, Grafana.
