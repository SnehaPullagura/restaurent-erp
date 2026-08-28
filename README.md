# RestaurantOS ERP — Enterprise Restaurant Management & Intelligence System

[![Architecture](https://img.shields.io/badge/Architecture-Modular%20Monolith-blue.svg)](docs/ARCHITECTURE.md)
[![Backend](https://img.shields.io/badge/Backend-FastAPI%20%2B%20SQLAlchemy%202.0-green.svg)](backend/)
[![Frontend](https://img.shields.io/badge/Frontend-Next.js%2014%20App%20Router-black.svg)](frontend/)
[![Database](https://img.shields.io/badge/Database-PostgreSQL%2016-blue.svg)](docs/DATABASE_DESIGN.md)
[![License](https://img.shields.io/badge/License-Proprietary-red.svg)](docs/PROJECT_HANDOVER.md)

**RestaurantOS ERP** is an enterprise-grade, multi-branch Restaurant Management and ERP platform designed to unify the complete operational and financial lifecycle of restaurants, cafés, quick-service chains (QSR), and multi-outlet hospitality groups.

---

## 🎯 Core Value Proposition

Traditional restaurant software isolates POS, kitchen orders, inventory, procurement, HR, and accounting into disconnected silos. 

RestaurantOS ERP bridges every step into a single unified ledger:
$$\text{Sold} \longrightarrow \text{Consumed} \longrightarrow \text{Purchased} \longrightarrow \text{Wasted} \longrightarrow \text{Costed} \longrightarrow \text{Earned} \longrightarrow \text{Profit}$$

### Key Differentiators
1. **Restaurant Profit Engine**: Computes exact menu-level contribution margins in real-time factoring ingredient cost (BOM), packaging, merchant payment fees, and allocated labor/OpEx.
2. **Food Cost Intelligence**: Detects real-time variance between theoretical consumption (Sales $\times$ BOM) and physical stock reduction to isolate waste, portioning errors, and shrinkage.
3. **Ledger-Driven Immutable Inventory**: Disallows direct stock mutation; every change is an auditable movement with FIFO / Weighted Average batch valuation.
4. **Unified Operations & POS**: High-speed touch POS, table session management, and real-time station-routed Kitchen Display System (KDS).
5. **Integrated Double-Entry Accounting**: Real-time General Ledger, Automated Journal Postings, Accounts Payable/Receivable, and Multi-branch Profit & Loss reporting.
6. **AI Restaurant Assistant & Demand Forecasting**: Natural language operational insights and time-series demand predictions.

---

## 🏗️ Architecture Overview

```text
restaurent-erp/
├── docs/                      # Master specifications, ADRs, and documentation
├── backend/                   # Python FastAPI Modular Monolith (38 Domains)
│   ├── app/
│   │   ├── core/              # Config, Security, Database, Events, Workflow Engine
│   │   ├── domains/           # Domain modules (Identity, POS, Orders, Kitchen, Inventory, etc.)
│   │   └── workers/           # Celery background tasks & schedulers
│   ├── migrations/            # Alembic schema versioning
│   └── tests/                 # Unit, Integration, and E2E test suites
├── frontend/                  # Next.js 14 (App Router), TypeScript, Tailwind CSS, Zustand
│   └── src/
│       ├── app/               # Application routes (POS, KDS, Inventory, Finance, AI, etc.)
│       ├── components/        # Design system & shared UI components
│       └── features/          # Domain-specific UI features & client state
└── infrastructure/            # Docker Compose, Prometheus, Grafana, Nginx configs
```

---

## 🚀 Quick Start (Local Development)

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 20+ & npm

### Starting with Docker Compose
```bash
# Clone the repository
git clone https://github.com/SnehaPullagura/restaurent-erp.git
cd restaurent-erp

# Copy environment variables
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Launch all services (FastAPI, Next.js, PostgreSQL, Redis, Celery, Prometheus)
docker compose -f infrastructure/docker-compose.yml up --build
```

- **Web Dashboard & POS**: [http://localhost:3000](http://localhost:3000)
- **API Documentation (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Prometheus Metrics**: [http://localhost:9090](http://localhost:9090)

---

## 📚 Master Documentation Index

- 📋 [Master Project Handover](docs/PROJECT_HANDOVER.md)
- 🏛️ [System Architecture](docs/ARCHITECTURE.md)
- 📦 [Domain Model & Boundaries](docs/DOMAIN_MODEL.md)
- 🗄️ [Database Design & Schema](docs/DATABASE_DESIGN.md)
- 🔌 [API Design & Contracts](docs/API_DESIGN.md)
- 📑 [Feature Registry](docs/FEATURE_REGISTRY.md)
- ⚖️ [Centralized Business Rules](docs/BUSINESS_RULES.md)
- ⚡ [Domain Event Catalog](docs/EVENT_CATALOG.md)
- 🛡️ [Security, RBAC & Audit](docs/SECURITY.md)
- 🧪 [Testing Strategy](docs/TESTING.md)
- 🚢 [Deployment & Operations](docs/DEPLOYMENT.md)

---

## 🔒 Security & Compliance
- Strict Role-Based Access Control (RBAC) with granular permissions.
- Centralized, immutable audit trail for all business-critical state transitions.
- Secure JWT token rotation with session blacklisting and Argon2 password hashing.

---

## 📄 License
Proprietary and Confidential. Developed for RestaurantOS ERP.
