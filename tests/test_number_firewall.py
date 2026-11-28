"""Tests for LLM numeric hallucination firewall."""

from __future__ import annotations

from src.lib.number_firewall import has_implausible_numbers


def test_plausible_numbers_allowed() -> None:
    assert not has_implausible_numbers("Delhi AQI is 318 with 168 µg/m³ PM2.5.")


def test_implausible_aqi_blocked() -> None:
    assert has_implausible_numbers("Delhi AQI is 5000 today.")


def test_implausible_pm25_blocked() -> None:
    assert has_implausible_numbers("Peak concentration reached 4500 ug/m3.")
