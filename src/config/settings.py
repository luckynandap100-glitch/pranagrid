"""Runtime configuration loaded from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Settings:
    """Immutable runtime settings."""

    gemini_api_key: str
    gemini_model: str
    log_level: str
    rate_limit_per_minute: int
    cache_ttl_seconds: int
    cache_max_size: int


def load_settings() -> Settings:
    """Load application settings with safe defaults."""
    return Settings(
        gemini_api_key=os.getenv("GEMINI_API_KEY", "").strip(),
        gemini_model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip(),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        rate_limit_per_minute=int(os.getenv("RATE_LIMIT_PER_MINUTE", "60")),
        cache_ttl_seconds=int(os.getenv("CACHE_TTL_SECONDS", "600")),
        cache_max_size=int(os.getenv("CACHE_MAX_SIZE", "256")),
    )
