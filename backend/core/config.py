from __future__ import annotations

import os
from dataclasses import dataclass, field


def _parse_origins(raw_value: str) -> list[str]:
    return [origin.strip() for origin in raw_value.split(",") if origin.strip()]


@dataclass(slots=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "Neural Nexus API")
    app_env: str = os.getenv("APP_ENV", "development")
    app_version: str = "0.1.0"
    jwt_secret: str = os.getenv("JWT_SECRET", "change-this-in-production")
    jwt_algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440"))
    cors_origins: list[str] = field(
        default_factory=lambda: _parse_origins(
            os.getenv("CORS_ORIGINS", "http://127.0.0.1:8000,http://localhost:8000")
        )
    )
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://neural_nexus:neural_nexus@postgres:5432/neural_nexus",
    )
    redis_url: str = os.getenv("REDIS_URL", "redis://redis:6379/0")


settings = Settings()

