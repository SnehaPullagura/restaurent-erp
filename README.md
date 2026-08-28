# RestaurantOS ERP — Enterprise Restaurant Management & Intelligence System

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

## 📦 Dependencies

### Required System Prerequisites
- **Python**: Version 3.11+ or 3.12+
- **Node.js**: Version 18.x or 20.x LTS with `npm`
- **Docker & Docker Compose**: (Optional, for containerized deployment)
- **Database**: PostgreSQL 16+ or SQLite (pre-configured for zero-config local development)
- **Caching & Message Broker**: Redis 7.x

---

## 💻 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/SnehaPullagura/restaurent-erp.git
cd restaurent-erp
```

### 2. Install Backend Python Dependencies
```bash
cd backend
python -m venv venv

# On Linux/macOS:
source venv/bin/activate
# On Windows (PowerShell/CMD):
venv\Scripts\activate

pip install -r requirements.txt
cd ..
```

### 3. Install Frontend Node Dependencies
```bash
cd frontend
npm install
cd ..
```

---

## 🔨 Build

### Building Frontend Production Bundle
```bash
cd frontend
npm run build
cd ..
```

### Building Docker Containers
```bash
# Build Docker images for backend and frontend services
docker compose build
# Or using the root Makefile:
make build
```

---

## 🚀 Run

### Option 1: Running with Docker Compose (Recommended)
```bash
docker compose up --build
```

### Option 2: Running with Makefile
```bash
make run
```

### Option 3: Running Backend and Frontend Locally

#### Start Backend API Engine:
```bash
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

#### Start Frontend Next.js Application:
```bash
cd frontend
npm run dev
```

---

## 📖 Usage

### Application Access Points
- **Web Dashboard & POS Interface**: [http://localhost:3000/dashboard](http://localhost:3000/dashboard)
- **Interactive REST API Documentation (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Alternative API Docs (ReDoc)**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **Health Check Endpoint**: [http://localhost:8000/health](http://localhost:8000/health)

### Pre-Seeded Default Superadmin Credentials
- **Email**: `admin@restaurantos.io`
- **Password**: `AdminPassword@123`

### Operational Modules
- **Point of Sale (POS)**: `/dashboard/pos`
- **Floor & Tables Management**: `/dashboard/tables`
- **Kitchen Display System (KDS)**: `/dashboard/kds`
- **Menu Catalog & Pricing**: `/dashboard/menu`
- **Recipe BOM Costing**: `/dashboard/recipes`
- **Stock Ledger & Wastage**: `/dashboard/inventory`
- **Procurement & Goods Receipt (GRN)**: `/dashboard/procurement`
- **Customer CRM & Loyalty**: `/dashboard/crm`
- **Table Reservations**: `/dashboard/reservations`
- **Workforce & Payroll**: `/dashboard/workforce`
- **Financial General Ledger**: `/dashboard/finance`
- **Multi-Branch HQ Command**: `/dashboard/multibranch`
- **BI Reporting Suite**: `/dashboard/reports`
- **AI Intelligence & Assistant**: `/dashboard/ai`

---

## 🧪 Testing

Execute the automated test suite covering all 38 enterprise domains:
```bash
cd backend
pytest -v
```

---

## 📚 Documentation Index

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
- Secure JWT token rotation with session blacklisting.
