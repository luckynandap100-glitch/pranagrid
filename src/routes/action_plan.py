"""Personalized GenAI smog action plan endpoint with rate limiting."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException, Request

from src.domain.models import ActionPlanRequest
from src.middleware.rate_limit import SlidingWindowRateLimiter
from src.services.ai_advisor import ActionPlanService


def build_action_plan_router(
    service: ActionPlanService,
    limiter: SlidingWindowRateLimiter,
) -> APIRouter:
    """Create router bound to injected service and rate limiter."""
    router = APIRouter(prefix="/api", tags=["action-plan"])

    @router.post("/action-plan")
    def create_action_plan(req: ActionPlanRequest, request: Request) -> dict[str, Any]:
        client_ip = request.client.host if request.client else "unknown"
        if not limiter.allow(client_ip):
            raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again shortly.")
        return service.generate(req)

    return router
