"""24-hour winter thermal inversion PM2.5 curve model."""

from __future__ import annotations

from src.config.cities import CITIES, MICRO_ZONE_MULTIPLIERS

# Normalized diurnal winter inversion factors (00:00 to 23:00)
_DIURNAL_FACTORS: tuple[float, ...] = (
    1.12,
    1.08,
    1.04,
    1.02,
    1.06,
    1.15,
    1.26,
    1.38,
    1.44,
    1.32,
    1.14,
    0.90,
    0.76,
    0.70,
    0.68,
    0.72,
    0.82,
    0.98,
    1.18,
    1.34,
    1.42,
    1.40,
    1.30,
    1.20,
)


def compute_adjusted_metrics(city_code: str, micro_zone: str) -> tuple[int, float]:
    """Return (adjusted_aqi, adjusted_pm25) for a city and micro-zone."""
    city = CITIES.get(city_code, CITIES["delhi"])
    mult = MICRO_ZONE_MULTIPLIERS.get(micro_zone, 1.0)
    return round(city.baseline_aqi * mult), round(city.baseline_pm25 * mult, 1)


def build_24h_curve(baseline_pm25: float) -> list[dict[str, float | int | str]]:
    """Generate 24 hourly PM2.5 points capturing morning and evening inversions."""
    return [
        {
            "hour": hour,
            "label": f"{hour:02d}:00",
            "pm25": round(baseline_pm25 * factor, 1),
        }
        for hour, factor in enumerate(_DIURNAL_FACTORS)
    ]
