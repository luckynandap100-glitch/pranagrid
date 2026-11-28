"""AI Action Plan orchestrator with caching, prompt-guard, and number firewall."""

from __future__ import annotations

import hashlib
import json
from typing import Any

from src.config.cities import CITIES
from src.config.settings import Settings
from src.domain.models import ActionPlanRequest
from src.domain.smog_curve import compute_adjusted_metrics
from src.lib.cache import BoundedTTLCache
from src.lib.logger import get_logger, log_event
from src.lib.number_firewall import has_implausible_numbers
from src.lib.prompt_guard import fence_user_text, scan_and_sanitize
from src.services.fallback_advisor import build_offline_plan
from src.services.gemini_client import call_gemini_json

_REQUIRED_KEYS = ("risk_summary", "routines", "iaq_hacks", "lifestyle_swaps")
_LOGGER = get_logger("pranagrid.advisor")


class ActionPlanService:
    """Generate cached, guarded, bilingual smog action plans."""

    def __init__(self, settings: Settings, cache: BoundedTTLCache[dict[str, Any]]) -> None:
        self._settings = settings
        self._cache = cache

    def generate(self, req: ActionPlanRequest) -> dict[str, Any]:
        """Return a cached or freshly generated action plan."""
        guard = scan_and_sanitize(req.custom_note)
        cache_key = self._make_key(req, guard.sanitized)
        cached = self._cache.get(cache_key)
        if cached is not None:
            return {**cached, "cached": True}

        plan = self._try_gemini(req, guard.sanitized) or build_offline_plan(req)
        plan["guard_flagged"] = guard.flagged
        self._cache.set(cache_key, plan)
        return {**plan, "cached": False}

    def _try_gemini(self, req: ActionPlanRequest, safe_note: str) -> dict[str, Any] | None:
        if not self._settings.gemini_api_key:
            return None
        try:
            prompt = self._build_prompt(req, safe_note)
            data = call_gemini_json(
                self._settings.gemini_api_key,
                self._settings.gemini_model,
                prompt,
            )
            if not all(k in data for k in _REQUIRED_KEYS):
                log_event(_LOGGER, "gemini_invalid_schema", city=req.city)
                return None
            if has_implausible_numbers(str(data.get("risk_summary", ""))):
                log_event(_LOGGER, "gemini_number_firewall_blocked", city=req.city)
                return None
            data["source"] = f"gemini:{self._settings.gemini_model}"
            return data
        except Exception as exc:
            log_event(_LOGGER, "gemini_fallback", error=type(exc).__name__)
            return None

    def _build_prompt(self, req: ActionPlanRequest, safe_note: str) -> str:
        city = CITIES[req.city]
        aqi, pm25 = compute_adjusted_metrics(req.city, req.micro_zone)
        fenced_note = fence_user_text("user_note", safe_note) if safe_note else ""
        lang = "Hindi (Devanagari)" if req.language == "hi" else "English"
        return (
            f"You are PranaGrid, an urban air quality advisor. Respond ONLY in {lang} as JSON "
            f"with keys: risk_summary (string), routines (3 objects with slot, action), "
            f"iaq_hacks (3 objects with tier, tip), lifestyle_swaps (3 objects with swap, benefit). "
            f"Context: city={city.name_en}, AQI={aqi}, PM2.5={pm25} µg/m³, "
            f"ventilation_window={city.ventilation_window}, household={req.household}, "
            f"commute={req.commute}, home_setup={req.home_setup}. {fenced_note}"
        )

    @staticmethod
    def _make_key(req: ActionPlanRequest, safe_note: str) -> str:
        payload = json.dumps(
            {**req.model_dump(exclude={"custom_note"}), "note": safe_note},
            sort_keys=True,
        )
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()
