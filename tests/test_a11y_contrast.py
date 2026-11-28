"""Mathematical WCAG 2.1 contrast ratio verification for all CSS themes."""

from __future__ import annotations

import re
from pathlib import Path

TOKENS_PATH = Path(__file__).resolve().parent.parent / "static" / "css" / "tokens.css"


def _hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))  # type: ignore[return-value]


def _luminance(hex_color: str) -> float:
    def channel(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = _hex_to_rgb(hex_color)
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def _contrast(c1: str, c2: str) -> float:
    l1, l2 = sorted((_luminance(c1), _luminance(c2)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def _parse_themes() -> dict[str, dict[str, str]]:
    css = TOKENS_PATH.read_text(encoding="utf-8")
    blocks = re.findall(r'(:root|\[data-theme="[^"]+"\])\s*\{([^}]+)\}', css)
    themes: dict[str, dict[str, str]] = {}
    for selector, body in blocks:
        vars_map = dict(re.findall(r"(--[a-z-]+):\s*(#[0-9a-fA-F]{6})", body))
        themes[selector] = vars_map
    return themes


def test_all_themes_meet_wcag_aa_and_aaa() -> None:
    themes = _parse_themes()
    assert len(themes) == 3
    for name, tokens in themes.items():
        assert _contrast(tokens["--text"], tokens["--bg"]) >= 7.0, f"{name} primary text contrast"
        assert _contrast(tokens["--text"], tokens["--surface"]) >= 7.0, f"{name} surface contrast"
        assert _contrast(tokens["--muted"], tokens["--surface"]) >= 4.5, f"{name} muted contrast"
        assert _contrast(tokens["--accent-text"], tokens["--accent"]) >= 4.5, f"{name} button contrast"
