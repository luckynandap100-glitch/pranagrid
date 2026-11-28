"""Health and readiness endpoint."""

from __future__ import annotations

from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    """Return service liveness status."""
    return {"status": "ok", "service": "pranagrid", "version": "3.0.0"}
