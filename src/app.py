"""FastAPI entry point for PranaGrid Urban Air Quality & Micro-Climate Assistant."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from src.config import settings
from src.domain.aqi_profiles import CITY_PROFILES
from src.domain.exposure_engine import (
    LIFESTYLE_SWAPS,
    compute_commute_comparison,
    compute_diurnal_curve,
    compute_impact_simulation,
    compute_room_cadr,
)
from src.models import (
    ActionPlanRequest,
    CadrRequest,
    CommuteRequest,
    ImpactSimulationRequest,
)
from src.security import SecurityHeadersMiddleware, SlidingWindowRateLimiter, sanitize_text
from src.services.ai_advisor import generate_action_plan, get_cache_stats

STATIC_DIR = Path(__file__).resolve().parent / "static"

app = FastAPI(
    title=settings.app_name,
    description="Bilingual GenAI assistant helping urban families navigate winter smog with actionable routines, IAQ hacks, and measurable impact.",
    version=settings.app_version,
)

app.add_middleware(SecurityHeadersMiddleware)
_rate_limiter = SlidingWindowRateLimiter(max_requests=settings.rate_limit_per_minute)


def _enforce_rate_limit(request: Request) -> None:
    client_ip = request.client.host if request.client else "anonymous"
    if not _rate_limiter.allow(client_ip):
        raise HTTPException(status_code=429, detail="Too many requests. Please retry shortly.")


@app.get("/api/health")
def health_check() -> dict[str, Any]:
    """Return service health, active AI mode, and cache telemetry."""
    return {
        "status": "ok",
        "service": "pranagrid",
        "version": settings.app_version,
        "ai_mode": settings.gemini_model if settings.gemini_api_key else "deterministic-offline-fallback",
        "cache": get_cache_stats(),
    }


@app.get("/api/metadata")
def get_metadata() -> dict[str, Any]:
    """Return supported preset cities and selectable lifestyle interventions."""
    return {
        "cities": [profile.city for profile in CITY_PROFILES.values()],
        "swaps": [
            {
                "id": s.id,
                "label_en": s.label_en,
                "label_hi": s.label_hi,
                "category": s.category,
                "weekly_co2_kg": s.weekly_co2_kg,
                "pm25_reduction_pct": s.pm25_reduction_pct,
                "summary_en": s.summary_en,
                "summary_hi": s.summary_hi,
            }
            for s in LIFESTYLE_SWAPS
        ],
    }


@app.get("/api/smog-curve")
def get_smog_curve(
    city: str = Query(default="Kolkata", min_length=2, max_length=60),
    zone: str = Query(default="residential"),
) -> dict[str, Any]:
    """Return 24-hour winter thermal inversion PM2.5 curve for a city and zone."""
    try:
        clean_city = sanitize_text(city)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return compute_diurnal_curve(clean_city, zone)


@app.post("/api/action-plan")
def create_action_plan(payload: ActionPlanRequest, request: Request) -> dict[str, Any]:
    """Generate a personalized bilingual smog action plan and attach city curve metrics."""
    _enforce_rate_limit(request)
    plan = generate_action_plan(payload)
    curve = compute_diurnal_curve(payload.city, payload.zone)
    return {"profile": curve, "plan": plan}


@app.post("/api/impact-simulate")
def simulate_impact(payload: ImpactSimulationRequest, request: Request) -> dict[str, Any]:
    """Compute live weekly CO2 savings and compounded PM2.5 exposure reduction."""
    _enforce_rate_limit(request)
    return compute_impact_simulation(payload.city, payload.selected_swap_ids, payload.zone)


@app.post("/api/commute-compare")
def compare_commute(payload: CommuteRequest, request: Request) -> dict[str, Any]:
    """Compare inhaled PM2.5 dose and weekly CO2 across urban commute modes."""
    _enforce_rate_limit(request)
    modes = compute_commute_comparison(payload.city, payload.distance_km, payload.zone)
    return {"city": payload.city, "distance_km": payload.distance_km, "modes": modes}


@app.post("/api/cadr-calculate")
def calculate_cadr(payload: CadrRequest) -> dict[str, Any]:
    """Calculate room volume and recommended purifier CADR for 4.8 ACH."""
    return compute_room_cadr(payload.room_area_sqft, payload.ceiling_height_ft)


app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/")
def serve_index() -> FileResponse:
    """Serve the accessible bilingual PranaGrid web interface."""
    return FileResponse(STATIC_DIR / "index.html")
