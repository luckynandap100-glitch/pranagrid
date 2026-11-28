"""Centralized runtime configuration for PranaGrid."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Immutable application settings loaded from environment variables."""

    app_name: str = "PranaGrid — Urban Air Quality & Micro-Climate Assistant"
    app_version: str = "1.0.0"
    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "").strip()
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
    cache_ttl_seconds: int = int(os.getenv("PRANAGRID_CACHE_TTL_SECONDS", "600"))
    cache_max_entries: int = int(os.getenv("PRANAGRID_CACHE_MAX_ENTRIES", "256"))
    rate_limit_per_minute: int = int(os.getenv("PRANAGRID_RATE_LIMIT_PER_MIN", "60"))


settings = Settings()
