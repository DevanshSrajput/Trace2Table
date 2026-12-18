"""Typed runtime settings for the Trace2Table API."""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables and optional .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Trace2Table API"
    app_env: Literal["local", "ci", "staging", "production"] = "local"
    database_url: str = "sqlite:///./trace2table_dev.db"
    demo_admin_key: str = Field(default="trace2table-local-demo-reset")
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"

    report_storage_backend: Literal["local", "s3"] = "local"
    local_report_dir: Path = Path("./storage/reports")

    log_level: str = "INFO"

    @property
    def cors_origin_list(self) -> list[str]:
        """Parse comma-separated CORS origins into a clean list."""
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings instance."""
    return Settings()
