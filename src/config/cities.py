"""Baseline winter urban air quality profiles for Indian cities."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CityProfile:
    """Static winter baseline air quality metrics for a city."""

    code: str
    name_en: str
    name_hi: str
    baseline_aqi: int
    baseline_pm25: float
    ventilation_window: str


CITIES: dict[str, CityProfile] = {
    "delhi": CityProfile("delhi", "Delhi NCR", "दिल्ली एनसीआर", 318, 168.0, "12:00 PM – 03:30 PM"),
    "kolkata": CityProfile("kolkata", "Kolkata", "कोलकाता", 214, 96.0, "11:30 AM – 03:30 PM"),
    "mumbai": CityProfile("mumbai", "Mumbai", "मुंबई", 164, 68.0, "11:00 AM – 04:00 PM"),
    "bengaluru": CityProfile("bengaluru", "Bengaluru", "बेंगलुरु", 118, 42.0, "10:30 AM – 04:30 PM"),
    "lucknow": CityProfile("lucknow", "Lucknow", "लखनऊ", 276, 134.0, "12:00 PM – 03:00 PM"),
    "patna": CityProfile("patna", "Patna", "पटना", 292, 146.0, "12:00 PM – 03:00 PM"),
}

MICRO_ZONE_MULTIPLIERS: dict[str, float] = {
    "arterial_road": 1.18,
    "industrial": 1.24,
    "residential": 1.00,
    "green_belt": 0.84,
}
