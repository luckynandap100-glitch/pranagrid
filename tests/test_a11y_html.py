"""Structural HTML5 and reduced-motion accessibility tests."""

from __future__ import annotations

import re
from pathlib import Path

STATIC = Path(__file__).resolve().parent.parent / "static"


def test_html_landmarks_and_skip_link() -> None:
    html = (STATIC / "index.html").read_text(encoding="utf-8")
    tokens = ("<header", "<nav", '<main id="main-content"', "<footer", "skip-link", 'aria-live="polite"')
    for token in tokens:
        assert token in html


def test_all_form_controls_have_labels() -> None:
    html = (STATIC / "index.html").read_text(encoding="utf-8")
    ids = re.findall(r'<(?:select|input)[^>]+id="([^"]+)"', html)
    for control_id in ids:
        assert f'for="{control_id}"' in html, f"Missing label for #{control_id}"


def test_reduced_motion_media_query_present() -> None:
    css = (STATIC / "css" / "base.css").read_text(encoding="utf-8")
    assert "prefers-reduced-motion: reduce" in css
