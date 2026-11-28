"""Integration tests for FastAPI endpoints and security headers."""

from __future__ import annotations

from fastapi.testclient import TestClient

from src.app import create_app
from src.config.settings import Settings


def _client(rate_limit: int = 60) -> TestClient:
    cfg = Settings(
        gemini_api_key="",
        gemini_model="gemini-2.5-flash",
        log_level="INFO",
        rate_limit_per_minute=rate_limit,
        cache_ttl_seconds=600,
        cache_max_size=64,
    )
    return TestClient(create_app(cfg))


def test_health_and_security_headers() -> None:
    res = _client().get("/api/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"
    assert res.headers["X-Frame-Options"] == "DENY"
    assert res.headers["X-Content-Type-Options"] == "nosniff"
    assert "default-src 'self'" in res.headers["Content-Security-Policy"]


def test_air_quality_endpoint() -> None:
    res = _client().get("/api/air-quality?city=delhi&micro_zone=arterial_road")
    assert res.status_code == 200
    body = res.json()
    assert body["adjusted_aqi"] > 318
    assert len(body["curve_24h"]) == 24


def test_exposure_and_impact_endpoints() -> None:
    client = _client()
    exp = client.post("/api/exposure", json={"city": "delhi", "commute_km": 12, "room_sqft": 200})
    assert exp.status_code == 200
    assert len(exp.json()["commute_modes"]) == 5

    imp = client.post("/api/impact", json={"swaps": ["public_transit", "wet_mopping"]})
    assert imp.status_code == 200
    assert imp.json()["active_swaps"] == 2


def test_action_plan_rate_limit_enforced() -> None:
    client = _client(rate_limit=1)
    r1 = client.post("/api/action-plan", json={"city": "delhi"})
    r2 = client.post("/api/action-plan", json={"city": "delhi"})
    assert r1.status_code == 200
    assert r2.status_code == 429
