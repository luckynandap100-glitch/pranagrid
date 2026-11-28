"""Commute dose, room CADR, and direct impact simulator endpoints."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter

from src.domain.cadr import calculate_room_cadr
from src.domain.commute import compare_commute_modes
from src.domain.impact import simulate_impact
from src.domain.models import ExposureRequest, ImpactRequest
from src.domain.smog_curve import compute_adjusted_metrics

router = APIRouter(prefix="/api", tags=["exposure"])


@router.post("/exposure")
def compute_exposure(req: ExposureRequest) -> dict[str, Any]:
    """Return ranked commute doses and bedroom CADR recommendation."""
    _, pm25 = compute_adjusted_metrics(req.city, req.micro_zone)
    return {
        "baseline_pm25": pm25,
        "commute_modes": compare_commute_modes(pm25, req.commute_km),
        "cadr": calculate_room_cadr(req.room_sqft, req.ceiling_ft),
    }


@router.post("/impact")
def compute_impact(req: ImpactRequest) -> dict[str, float | int]:
    """Simulate weekly/annual CO2 savings and compounded PM2.5 reduction."""
    return simulate_impact(req.swaps)
