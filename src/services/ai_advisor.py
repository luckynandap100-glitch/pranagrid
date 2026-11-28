"""Gemini 2.5 Flash personalized action engine with TTL caching and deterministic offline fallback."""

from __future__ import annotations

import hashlib
import json
from typing import Any

from src.cache import TTLCache
from src.config import settings
from src.domain.aqi_profiles import classify_aqi, get_city_profile
from src.models import ActionPlanRequest

try:
    from google import genai
    from google.genai import types
except Exception:  # pragma: no cover - optional runtime guard
    genai = None
    types = None


_advice_cache = TTLCache(
    ttl_seconds=settings.cache_ttl_seconds,
    max_entries=settings.cache_max_entries,
)


def get_cache_stats() -> dict[str, int]:
    """Expose advisor cache metrics for health telemetry."""
    return _advice_cache.stats()


def clear_advisor_cache() -> None:
    """Clear advisor cache (used in tests and admin resets)."""
    _advice_cache.clear()


def _make_cache_key(req: ActionPlanRequest) -> str:
    raw = "|".join(
        [
            req.city.lower(),
            req.zone,
            req.household_profile.lower(),
            req.commute_mode.lower(),
            req.home_setup.lower(),
            req.language,
        ]
    )
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def build_offline_plan(req: ActionPlanRequest) -> dict[str, Any]:
    """Deterministic, schema-compliant fallback plan when Gemini API is unavailable."""
    profile = get_city_profile(req.city)
    status = classify_aqi(profile.aqi)

    if req.language == "hi":
        return {
            "engine": "deterministic-offline-fallback",
            "risk_summary": (
                f"{profile.city} में सर्दियों का AQI ~{profile.aqi} ({status['category']}) है और "
                f"PM2.5 लगभग {profile.pm25_ugm3:.0f} µg/m³ है। {req.household_profile} के लिए "
                f"सुबह व शाम के थर्मल इनवर्जन स्मॉग से बचना ज़रूरी है।"
            ),
            "daily_routines": [
                {
                    "time_slot": "06:30 AM – 10:00 AM (सुबह का पीक स्मॉग)",
                    "action": "खिड़कियां बंद रखें, सुबह की वॉक घर के अंदर करें और बाहर जाने पर N95 मास्क पहनें।",
                    "benefit": "थर्मल इनवर्जन में फंसे उच्च PM2.5 कणों से फेफड़ों की सुरक्षा होती है।",
                },
                {
                    "time_slot": f"{profile.safer_window} (सुरक्षित वेंटिलेशन विंडो)",
                    "action": "15–20 मिनट क्रॉस-वेंटिलेशन करें और बाज़ार/स्कूल के काम एक ही ट्रिप में निपटाएं।",
                    "benefit": "घर की CO2 बाहर निकलती है और वाहनों का अनावश्यक धुआं कम होता है।",
                },
                {
                    "time_slot": "06:30 PM – 10:30 PM (शाम का स्मॉग)",
                    "action": f"{req.commute_mode} की जगह मेट्रो/कारपूल अपनाएं और किचन एग्ज़ॉस्ट के साथ कुकिंग करें।",
                    "benefit": "सड़क किनारे के एक्सपोज़र और शाम के इनडोर धुएं में भारी कमी आती है।",
                },
            ],
            "iaq_hacks": [
                {
                    "tier": "Zero-Cost",
                    "title": "गीला पोछा और डोर-गैप सीलिंग",
                    "steps": f"अपने {req.home_setup} में सूखी झाड़ू की जगह गीला पोछा लगाएं और शाम को दरवाज़ों के नीचे गीला तौलिया रखें।",
                },
                {
                    "tier": "Low-Cost DIY",
                    "title": "कोर्सी-रोसेंथल बॉक्स फैन फ़िल्टर",
                    "steps": "साधारण बॉक्स फैन के पीछे MERV-13 फ़िल्टर टेप से सील करें — कमरे का PM2.5 ~38% तक कम होता है।",
                },
                {
                    "tier": "Home Setup",
                    "title": "एग्ज़ॉस्ट हुड + इनडोर पौधे",
                    "steps": "खाना बनाते समय चिमनी/एग्ज़ॉस्ट चालू रखें और बेडरूम के पास स्नेक प्लांट व एरेका पाम रखें।",
                },
            ],
            "sustainable_swaps": [
                {
                    "swap": f"हफ़्ते में 3 दिन {req.commute_mode} की जगह मेट्रो या इलेक्ट्रिक बस लें",
                    "direct_impact": "हर हफ़्ते ~18.4 kg CO2 बचता है और सड़क का PM2.5 एक्सपोज़र ~16% घटता है।",
                },
                {
                    "swap": "खुली आंच के बजाय इंडक्शन या प्रेशर कुकर का उपयोग करें",
                    "direct_impact": "रसोई में धुएं के कण खत्म होते हैं और इनडोर PM2.5 ~28% तक घटता है।",
                },
                {
                    "swap": "सूखे पत्ते/कचरा जलाने से रोकें और कम्युनिटी कंपोस्टिंग अपनाएं",
                    "direct_impact": "मोहल्ले में ज़हरीले स्मॉग स्पाइक्स रुकते हैं और सभी परिवार सुरक्षित रहते हैं।",
                },
            ],
        }

    return {
        "engine": "deterministic-offline-fallback",
        "risk_summary": (
            f"{profile.city} is experiencing winter AQI ~{profile.aqi} ({status['category']}) "
            f"with PM2.5 near {profile.pm25_ugm3:.0f} µg/m³. For {req.household_profile}, "
            "avoiding morning/evening thermal inversion spikes and controlling indoor smoke is critical."
        ),
        "daily_routines": [
            {
                "time_slot": "06:30 AM – 10:00 AM (Morning Inversion Peak)",
                "action": "Keep windows sealed, shift exercise indoors, and wear a snug N95 mask if commuting.",
                "benefit": "Avoids inhaling trapped morning PM2.5 during peak winter boundary-layer inversion.",
            },
            {
                "time_slot": f"{profile.safer_window} (Midday Ventilation Window)",
                "action": "Cross-ventilate rooms for 15–20 minutes and batch errands into a single trip.",
                "benefit": "Flushes indoor CO2 buildup while minimizing cold-start tailpipe emissions.",
            },
            {
                "time_slot": "06:30 PM – 10:30 PM (Evening Smog Buildup)",
                "action": f"Replace solo {req.commute_mode} trips with Metro/carpool and run kitchen exhaust while cooking.",
                "benefit": "Cuts personal roadside exhaust dose and prevents evening indoor particulate spikes.",
            },
        ],
        "iaq_hacks": [
            {
                "tier": "Zero-Cost",
                "title": "Timed Ventilation & Wet Mopping",
                "steps": f"In your {req.home_setup}, wet-mop floors instead of dry-sweeping and block door drafts with damp towels after sunset.",
            },
            {
                "tier": "Low-Cost DIY",
                "title": "Corsi-Rosenthal MERV-13 Box Fan",
                "steps": "Seal a MERV-13 filter tightly to the intake side of a standard box fan to cut bedroom PM2.5 by ~38%.",
            },
            {
                "tier": "Home Setup",
                "title": "Exhaust Hood + Filtration Placement",
                "steps": "Run kitchen exhaust for 10 minutes past cooking and keep purifier intake clear of walls near sleeping zones.",
            },
        ],
        "sustainable_swaps": [
            {
                "swap": f"Shift {req.commute_mode} trips to Metro, electric bus, or carpool 3x/week",
                "direct_impact": "Saves ~18.4 kg CO2/week and lowers personal roadside PM2.5 exposure by ~16%.",
            },
            {
                "swap": "Switch to induction or pressure cooking instead of open-flame/biomass",
                "direct_impact": "Eliminates indoor combustion particulates, lowering kitchen PM2.5 by up to 28%.",
            },
            {
                "swap": "Avoid open waste/leaf burning and coordinate neighborhood composting",
                "direct_impact": "Prevents hyper-local toxic smoke spikes that trap winter smog across nearby homes.",
            },
        ],
    }


def generate_action_plan(req: ActionPlanRequest) -> dict[str, Any]:
    """Return cached, Gemini-generated, or offline-fallback personalized air-quality plan."""
    cache_key = _make_cache_key(req)
    cached = _advice_cache.get(cache_key)
    if cached is not None:
        return {**cached, "cached": True}

    plan: dict[str, Any] | None = None
    if settings.gemini_api_key and genai is not None and types is not None:
        plan = _call_gemini(req)

    if plan is None:
        plan = build_offline_plan(req)

    _advice_cache.set(cache_key, plan)
    return {**plan, "cached": False}


def _call_gemini(req: ActionPlanRequest) -> dict[str, Any] | None:
    """Invoke Gemini 2.5 Flash with strict JSON output schema; return None on failure."""
    profile = get_city_profile(req.city)
    lang_note = (
        "Respond in natural Hindi (Devanagari script) while keeping technical units (AQI, PM2.5, CO2, N95, MERV-13) clear."
        if req.language == "hi"
        else "Respond in concise, practical English."
    )
    prompt = (
        f"You are PranaGrid, an Urban Air Quality & Winter Smog Assistant. {lang_note}\n"
        f"Context: City={profile.city} (AQI ~{profile.aqi}, PM2.5 ~{profile.pm25_ugm3} ug/m3), "
        f"Zone={req.zone}, Household={req.household_profile}, "
        f"Commute={req.commute_mode}, HomeSetup={req.home_setup}.\n"
        "Return ONLY valid JSON with keys: "
        "risk_summary (string), "
        "daily_routines (array of 3 objects: time_slot, action, benefit), "
        "iaq_hacks (array of 3 objects: tier [Zero-Cost|Low-Cost DIY|Home Setup], title, steps), "
        "sustainable_swaps (array of 3 objects: swap, direct_impact)."
    )
    try:
        client = genai.Client(api_key=settings.gemini_api_key)
        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.35,
            ),
        )
        parsed = json.loads(response.text or "{}")
        required_keys = {"risk_summary", "daily_routines", "iaq_hacks", "sustainable_swaps"}
        if not required_keys.issubset(parsed.keys()):
            return None
        parsed["engine"] = settings.gemini_model
        return parsed
    except Exception:
        return None
