"""Trace2Table FastAPI application entrypoint."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import router as v1_router
from app.core.config import get_settings
from app.core.database import Base, SessionLocal, engine
from app.core.logging import configure_logging
from app.services.seed import seed_if_empty


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """Initialize structured logging, ensure schema exists in local mode, and seed demo data."""
    settings = get_settings()
    configure_logging(settings.log_level)
    if settings.app_env in {"local", "ci"}:
        Base.metadata.create_all(bind=engine)
        with SessionLocal() as db:
            seed_if_empty(db)
    yield


def create_app() -> FastAPI:
    """Build and configure the FastAPI application."""
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description="Trace2Table post-purchase QR experience API (prototype mode).",
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type", "X-Demo-Admin-Key"],
    )
    app.include_router(v1_router)
    return app


app = create_app()
