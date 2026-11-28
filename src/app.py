"""FastAPI application factory for PranaGrid."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from src.config.settings import Settings, load_settings
from src.lib.cache import BoundedTTLCache
from src.middleware.body_limit import BodySizeLimitMiddleware
from src.middleware.error_handler import register_error_handlers
from src.middleware.rate_limit import SlidingWindowRateLimiter
from src.middleware.security_headers import SecurityHeadersMiddleware
from src.routes.action_plan import build_action_plan_router
from src.routes.air_quality import router as air_quality_router
from src.routes.exposure import router as exposure_router
from src.routes.health import router as health_router
from src.services.ai_advisor import ActionPlanService

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"


def create_app(settings: Settings | None = None) -> FastAPI:
    """Construct and wire the PranaGrid FastAPI application."""
    load_dotenv()
    cfg = settings or load_settings()

    app = FastAPI(title="PranaGrid", version="3.0.0")
    app.add_middleware(BodySizeLimitMiddleware)
    app.add_middleware(SecurityHeadersMiddleware)
    register_error_handlers(app)

    cache: BoundedTTLCache[dict[str, Any]] = BoundedTTLCache(
        max_size=cfg.cache_max_size,
        ttl_seconds=float(cfg.cache_ttl_seconds),
    )
    advisor = ActionPlanService(cfg, cache)
    limiter = SlidingWindowRateLimiter(max_requests=cfg.rate_limit_per_minute)

    app.include_router(health_router)
    app.include_router(air_quality_router)
    app.include_router(exposure_router)
    app.include_router(build_action_plan_router(advisor, limiter))

    if STATIC_DIR.exists():
        app.mount("/", StaticFiles(directory=str(STATIC_DIR), html=True), name="static")

    return app


app = create_app()
