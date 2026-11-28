"""Deterministic bilingual Offline Fallback Engine for smog action plans."""

from __future__ import annotations

from typing import Any

from src.config.cities import CITIES
from src.domain.aqi_bands import classify_aqi
from src.domain.models import ActionPlanRequest
from src.domain.smog_curve import compute_adjusted_metrics


def build_offline_plan(req: ActionPlanRequest) -> dict[str, Any]:
    """Build a structured, localized bilingual smog action plan without LLM calls."""
    city = CITIES[req.city]
    aqi, pm25 = compute_adjusted_metrics(req.city, req.micro_zone)
    band = classify_aqi(aqi)

    if req.language == "hi":
        return _build_hindi_plan(city.name_hi, city.ventilation_window, aqi, pm25, band.label_hi)
    return _build_english_plan(city.name_en, city.ventilation_window, aqi, pm25, band.label_en)


def _build_english_plan(
    city_name: str,
    window: str,
    aqi: int,
    pm25: float,
    band_label: str,
) -> dict[str, Any]:
    return {
        "source": "offline_fallback",
        "risk_summary": (
            f"{city_name} is at AQI {aqi} ({band_label}, ~{pm25} µg/m³ PM2.5). "
            f"Keep outdoor exposure minimal during morning/evening inversions and "
            f"cross-ventilate briefly during {window}."
        ),
        "routines": [
            {"slot": "06:00 – 10:00", "action": "Avoid outdoor jogging; wear a snug N95 for commute."},
            {"slot": window, "action": "Open cross-windows for 15–20 minutes while inversion lifts."},
            {"slot": "18:00 – 22:00", "action": "Close windows, run indoor filtration, and avoid incense."},
        ],
        "iaq_hacks": [
            {"tier": "Zero-Cost", "tip": "Wet-mop floors instead of dry sweeping; seal door gaps with damp towels."},
            {"tier": "Low-Cost DIY", "tip": "Tape a MERV-13 filter behind a standard 12-inch box fan (Corsi-Rosenthal)."},
            {"tier": "Home Setup", "tip": "Run a True-HEPA purifier in the bedroom 45 minutes before sleep."},
        ],
        "lifestyle_swaps": [
            {"swap": "Switch 3 commutes/week to Metro or AC bus", "benefit": "~11.4 kg CO₂ saved/week"},
            {"swap": "Use induction/electric kettle over open flame", "benefit": "Cuts indoor NO₂ & PM2.5"},
            {"swap": "Shift errands to midday dispersion window", "benefit": "Up to 35% lower inhaled dose"},
        ],
    }


def _build_hindi_plan(
    city_name: str,
    window: str,
    aqi: int,
    pm25: float,
    band_label: str,
) -> dict[str, Any]:
    return {
        "source": "offline_fallback",
        "risk_summary": (
            f"{city_name} में AQI {aqi} ({band_label}, ~{pm25} µg/m³ PM2.5) है। "
            f"सुबह-शाम के स्मॉग में बाहर जाने से बचें और {window} के बीच वेंटिलेशन करें।"
        ),
        "routines": [
            {"slot": "06:00 – 10:00", "action": "सुबह की सैर घर के अंदर करें; बाहर निकलने पर N95 मास्क पहनें।"},
            {"slot": window, "action": "15–20 मिनट के लिए खिड़कियां खोलकर ताजी हवा अंदर आने दें।"},
            {"slot": "18:00 – 22:00", "action": "खिड़कियां बंद रखें और घर के अंदर अगरबत्ती या धुआं न करें।"},
        ],
        "iaq_hacks": [
            {"tier": "जीरो-कॉस्ट", "tip": "सूखी झाड़ू की जगह गीला पोंछा लगाएं और दरवाजों के नीचे गीला तौलिया रखें।"},
            {"tier": "कम-बजट DIY", "tip": "बॉक्स फैन के पीछे MERV-13 फिल्टर लगाकर सस्ता एयर प्यूरीफायर बनाएं।"},
            {"tier": "होम सेटअप", "tip": "सोने से 45 मिनट पहले बेडरूम में True-HEPA प्यूरीफायर चलाएं।"},
        ],
        "lifestyle_swaps": [
            {"swap": "हफ्ते में 3 दिन मेट्रो या एसी बस का उपयोग", "benefit": "~11.4 kg CO₂ की बचत"},
            {"swap": "इंडक्शन या इलेक्ट्रिक केतली का उपयोग", "benefit": "घर के अंदर धुआं और PM2.5 कम"},
            {"swap": "दोपहर की सुरक्षित विंडो में बाहर के काम", "benefit": "35% तक कम प्रदूषण संपर्क"},
        ],
    }
