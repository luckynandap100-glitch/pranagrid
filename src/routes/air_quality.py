"""City baseline air quality and 24-hour thermal inversion curve endpoint."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, HTTPException

from src.config.cities import CITIES
from src.domain.aqi_bands import classify_aqi
from src.domain.models import CityCode, MicroZone
from src.domain.smog_curve import build_24h_curve, compute_adjusted_metrics

router = APIRouter(prefix="/api", tags=["air-quality"])


@router.get("/air-quality")
def get_air_quality(
    city: CityCode = "delhi",
    micro_zone: MicroZone = "residential",
) -> dict[str, Any]:
    """Return adjusted AQI, PM2.5, ventilation window, and 24h inversion curve."""
    profile = CITIES.get(city)
    if profile is None:
        raise HTTPException(status_code=404, detail="Unsupported city")
    aqi, pm25 = compute_adjusted_metrics(city, micro_zone)
    band = classify_aqi(aqi)
    return {
        "city": profile.code,
        "name_en": profile.name_en,
        "name_hi": profile.name_hi,
        "adjusted_aqi": aqi,
        "band_code": band.code,
        "band_en": band.label_en,
        "band_hi": band.label_hi,
        "baseline_pm25": pm25,
        "ventilation_window": profile.ventilation_window,
        "curve_24h": build_24h_curve(pm25),
    }
