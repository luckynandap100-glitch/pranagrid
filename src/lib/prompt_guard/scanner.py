"""Scan and sanitize untrusted user text against prompt-injection rules."""

from __future__ import annotations

from src.lib.prompt_guard.rules import INJECTION_RULES, INVISIBLE_CHARS_RE
from src.lib.prompt_guard.types import GuardResult


def scan_and_sanitize(raw: str, max_length: int = 240) -> GuardResult:
    """Strip hidden characters, detect injection patterns, and clamp length."""
    matched: list[str] = []
    cleaned = INVISIBLE_CHARS_RE.sub("", raw)
    if cleaned != raw:
        matched.append("hidden_characters")

    for rule_name, pattern in INJECTION_RULES:
        if pattern.search(cleaned):
            matched.append(rule_name)
            cleaned = pattern.sub("[redacted]", cleaned)

    normalized = " ".join(cleaned.split())[:max_length]
    return GuardResult(
        sanitized=normalized,
        flagged=bool(matched),
        matched_rules=tuple(matched),
    )
