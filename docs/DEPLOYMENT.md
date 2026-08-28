# Deployment & Operations Guide

## 1. Production Architecture (Docker & Kubernetes)

```text
[Internet / Cloudflare]
          │
      [HTTPS]
          ▼
    [Nginx Reverse Proxy / Ingress]
     ├── /api/v1/ws  ──► [FastAPI WebSockets / KDS]
     ├── /api/v1     ──► [FastAPI Application Cluster]
     └── /           ──► [Next.js Static / SSR Frontend]
```

## 2. Infrastructure Services
- **Backend**: Gunicorn + Uvicorn workers (`FastAPI`).
- **Frontend**: Next.js Node.js server.
- **Relational DB**: PostgreSQL 16 with read-replicas for analytical queries.
- **Cache & Message Broker**: Redis 7 Cluster.
- **Task Worker**: Celery worker nodes + Celery Beat scheduler.
- **Observability**: Prometheus scraping `/metrics` + Grafana dashboard.

## 3. Environment Variables Strategy
All secrets are strictly loaded via `.env` and runtime secret managers (AWS Secrets Manager / Vault / Docker Secrets).
Never commit `.env` or production credentials.
