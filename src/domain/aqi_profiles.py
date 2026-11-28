"""Calibrated urban winter air quality baselines and CPCB/NAQI category breakpoints."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CityAirProfile:
    """Representative winter urban air quality profile for a city."""

    city: str
    aqi: int
    pm25_ugm3: float
    pm10_ugm3: float
    dominant_pollutant: str
    safer_window: str
    peak_inversion_window: str


CITY_PROFILES: dict[str, CityAirProfile] = {
    "delhi": CityAirProfile(
        city="Delhi",
        aqi=368,
        pm25_ugm3=214.0,
        pm10_ugm3=328.0,
        dominant_pollutant="PM2.5",
        safer_window="12:30 PM – 04:00 PM",
        peak_inversion_window="06:30 AM – 10:30 AM & 07:30 PM – 11:30 PM",
    ),
    "kolkata": CityAirProfile(
        city="Kolkata",
        aqi=258,
        pm25_ugm3=118.0,
        pm10_ugm3=194.0,
        dominant_pollutant="PM2.5",
        safer_window="11:30 AM – 04:00 PM",
        peak_inversion_window="06:30 AM – 10:00 AM & 07:00 PM – 11:00 PM",
    ),
    "patna": CityAirProfile(
        city="Patna",
        aqi=318,
        pm25_ugm3=168.0,
        pm10_ugm3=262.0,
        dominant_pollutant="PM2.5",
        safer_window="12:00 PM – 03:30 PM",
        peak_inversion_window="06:00 AM – 10:30 AM & 07:00 PM – 11:30 PM",
    ),
    "lucknow": CityAirProfile(
        city="Lucknow",
        aqi=296,
        pm25_ugm3=146.0,
        pm10_ugm3=232.0,
        dominant_pollutant="PM2.5",
        safer_window="12:00 PM – 04:00 PM",
        peak_inversion_window="06:30 AM – 10:00 AM & 07:30 PM – 11:00 PM",
    ),
    "mumbai": CityAirProfile(
        city="Mumbai",
        aqi=178,
        pm25_ugm3=78.0,
        pm10_ugm3=148.0,
        dominant_pollutant="PM10",
        safer_window="11:00 AM – 04:30 PM",
        peak_inversion_window="07:00 AM – 09:30 AM & 08:00 PM – 10:30 PM",
    ),
    "bengaluru": CityAirProfile(
        city="Bengaluru",
        aqi=112,
        pm25_ugm3=44.0,
        pm10_ugm3=86.0,
        dominant_pollutant="PM2.5",
        safer_window="10:30 AM – 05:00 PM",
        peak_inversion_window="07:30 AM – 09:30 AM & 07:30 PM – 09:30 PM",
    ),
}

ZONE_MULTIPLIERS: dict[str, float] = {
    "residential": 1.0,
    "main_road": 1.24,
    "industrial": 1.35,
    "green_belt": 0.84,
}


def get_city_profile(city_name: str) -> CityAirProfile:
    """Return calibrated profile for a known city or a representative urban fallback."""
    normalized = city_name.strip().lower()
    if normalized in CITY_PROFILES:
        return CITY_PROFILES[normalized]
    display_name = city_name.strip().title() or "Urban Metro"
    return CityAirProfile(
        city=display_name,
        aqi=224,
        pm25_ugm3=98.0,
        pm10_ugm3=164.0,
        dominant_pollutant="PM2.5",
        safer_window="11:30 AM – 04:00 PM",
        peak_inversion_window="06:30 AM – 10:00 AM & 07:30 PM – 11:00 PM",
    )


def classify_aqi(aqi: int) -> dict[str, str]:
    """Map numeric NAQI value to CPCB severity category and UI severity token."""
    if aqi <= 50:
        return {"category": "Good", "severity": "good"}
    if aqi <= 100:
        return {"category": "Satisfactory", "severity": "satisfactory"}
    if aqi <= 200:
        return {"category": "Moderate", "severity": "moderate"}
    if aqi <= 300:
        return {"category": "Poor", "severity": "poor"}
    if aqi <= 400:
        return {"category": "Very Poor", "severity": "very-poor"}
    return {"category": "Severe", "severity": "severe"}
