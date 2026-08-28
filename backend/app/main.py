import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.database import AsyncSessionLocal, engine, Base
from app.core.exceptions import AppException
from app.core.middleware import RequestIdMiddleware
from app.core.seeder import seed_initial_data
from app.domains.identity.api import router as auth_router, users_router, roles_router
from app.domains.organizations.api import router as orgs_router
from app.domains.tables.api import router as tables_router
from app.domains.menu.api import router as menu_router
from app.domains.recipes.api import router as recipes_router
from app.domains.orders.api import router as orders_router
from app.domains.payments.api import router as payments_router
from app.domains.kitchen.api import router as kitchen_router
from app.domains.inventory.api import router as inventory_router
from app.domains.procurement.api import router as procurement_router
from app.domains.customers.api import router as customers_router, reservations_router
from app.domains.employees.api import router as workforce_router
from app.domains.finance.api import router as finance_router
from app.domains.multibranch.api import router as multibranch_router
from app.domains.analytics.api import router as analytics_router
from app.domains.ai.api import router as ai_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("restaurantos")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup and shutdown routines."""
    logger.info("Initializing RestaurantOS ERP backend engine...")

    try:
        # Create tables automatically for development / testing
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

        # Run system seeding
        async with AsyncSessionLocal() as session:
            await seed_initial_data(session)
    except Exception as e:
        logger.warning(f"Database auto-initialization skipped or deferred: {e}")

    yield

    logger.info("Shutting down RestaurantOS ERP backend engine...")
    try:
        await engine.dispose()
    except Exception:
        pass


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request ID & Audit Middleware
app.add_middleware(RequestIdMiddleware)


# Global Exception Handler
@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
            "request_id": getattr(request.state, "request_id", None),
        },
    )


# Health Check
@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
    }


# Register Domain API Routers
app.include_router(auth_router, prefix=settings.API_V1_STR)
app.include_router(users_router, prefix=settings.API_V1_STR)
app.include_router(roles_router, prefix=settings.API_V1_STR)
app.include_router(orgs_router, prefix=settings.API_V1_STR)
app.include_router(tables_router, prefix=settings.API_V1_STR)
app.include_router(menu_router, prefix=settings.API_V1_STR)
app.include_router(recipes_router, prefix=settings.API_V1_STR)
app.include_router(orders_router, prefix=settings.API_V1_STR)
app.include_router(payments_router, prefix=settings.API_V1_STR)
app.include_router(kitchen_router, prefix=settings.API_V1_STR)
app.include_router(inventory_router, prefix=settings.API_V1_STR)
app.include_router(procurement_router, prefix=settings.API_V1_STR)
app.include_router(customers_router, prefix=settings.API_V1_STR)
app.include_router(reservations_router, prefix=settings.API_V1_STR)
app.include_router(workforce_router, prefix=settings.API_V1_STR)
app.include_router(finance_router, prefix=settings.API_V1_STR)
app.include_router(multibranch_router, prefix=settings.API_V1_STR)
app.include_router(analytics_router, prefix=settings.API_V1_STR)
app.include_router(ai_router, prefix=settings.API_V1_STR)
