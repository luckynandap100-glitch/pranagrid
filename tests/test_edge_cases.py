"""Negative validation, 413 body limit, 500 error handler, and frontend JS contract tests."""

from __future__ import annotations

import re
from pathlib import Path

from fastapi.testclient import TestClient

from src.app import create_app
from src.domain.impact import simulate_impact

JS_DIR = Path(__file__).resolve().parent.parent / "static" / "js"
HTML_PATH = Path(__file__).resolve().parent.parent / "static" / "index.html"


def test_oversized_payload_rejected_with_413() -> None:
    client = TestClient(create_app())
    res = client.post(
        "/api/impact",
        content=b"{}",
        headers={"Content-Type": "application/json", "Content-Length": "999999"},
    )
    assert res.status_code == 413


def test_invalid_inputs_return_422_and_unknown_swaps_ignored() -> None:
    client = TestClient(create_app())
    assert client.get("/api/air-quality?city=invalid_city").status_code == 422
    assert client.post("/api/exposure", json={"commute_km": -5}).status_code == 422
    assert client.post("/api/exposure", json={"room_sqft": 99999}).status_code == 422

    impact = simulate_impact(["unknown_swap", "wet_mopping"])
    assert impact["active_swaps"] == 1


def test_unhandled_exception_returns_sanitized_500() -> None:
    from fastapi import FastAPI

    from src.middleware.error_handler import register_error_handlers

    app = FastAPI()
    register_error_handlers(app)

    @app.get("/api/boom")
    def boom() -> None:
        raise RuntimeError("secret db detail")

    client = TestClient(app, raise_server_exceptions=False)
    res = client.get("/api/boom")
    assert res.status_code == 500
    assert "secret db detail" not in res.text


def test_frontend_js_imports_and_dom_selectors_valid() -> None:
    html = HTML_PATH.read_text(encoding="utf-8")
    for js_file in JS_DIR.glob("*.js"):
        code = js_file.read_text(encoding="utf-8")
        for imp in re.findall(r'from\s+"(\./[^"]+)"', code):
            assert (JS_DIR / imp).exists(), f"Broken import {imp} in {js_file.name}"
        for dom_id in re.findall(r'qs\("#([^"]+)"\)', code):
            assert f'id="{dom_id}"' in html, f"Missing DOM #{dom_id} referenced in {js_file.name}"
