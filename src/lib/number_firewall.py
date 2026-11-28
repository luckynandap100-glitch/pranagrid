"""Verify numeric claims in LLM output stay within physically plausible bounds."""

from __future__ import annotations

import re

_AQI_RE = re.compile(r"\bAQI\s*(?:is|of|:)?\s*(\d{1,4})\b", re.I)
_PM25_RE = re.compile(r"\b(\d{1,4})\s*(?:µg/m³|ug/m3)\b", re.I)


def has_implausible_numbers(text: str, max_aqi: int = 999, max_pm25: int = 999) -> bool:
    """Return True if text claims an out-of-range AQI or PM2.5 number."""
    for match in _AQI_RE.finditer(text):
        if int(match.group(1)) > max_aqi:
            return True
    return any(int(match.group(1)) > max_pm25 for match in _PM25_RE.finditer(text))
