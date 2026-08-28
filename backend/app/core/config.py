import os
from typing import List, Optional
from pydantic import AnyHttpUrl, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=True, extra="ignore"
    )

    APP_NAME: str = "RestaurantOS ERP"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    API_V1_STR: str = "/api/v1"

    # Security & Tokens
    SECRET_KEY: str = "restaurantos-super-secret-production-encryption-key-minimum-32-chars-length"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # CORS
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
    ]

    # Database
    DATABASE_URL: str = (
        "sqlite+aiosqlite:///./restaurantos.db"
        if os.getenv("USE_SQLITE", "false").lower() == "true"
        else "postgresql+asyncpg://restaurantos:restaurantos_secret@localhost:5432/restaurantos_db"
    )
    SYNC_DATABASE_URL: str = (
        "sqlite:///./restaurantos.db"
        if os.getenv("USE_SQLITE", "false").lower() == "true"
        else "postgresql://restaurantos:restaurantos_secret@localhost:5432/restaurantos_db"
    )

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # Celery
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"

    # Seed Defaults
    FIRST_SUPERADMIN_EMAIL: str = "admin@restaurantos.io"
    FIRST_SUPERADMIN_PASSWORD: str = "AdminPassword@123"
    FIRST_SUPERADMIN_FIRST_NAME: str = "Master"
    FIRST_SUPERADMIN_LAST_NAME: str = "Admin"
    FIRST_ORG_NAME: str = "Global Flavors Hospitality"
    FIRST_BRANCH_NAME: str = "Downtown Flagship Outlet"


settings = Settings()
