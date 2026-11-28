"""Types for prompt-guard scanning."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class GuardResult:
    """Outcome of scanning untrusted user text."""

    sanitized: str
    flagged: bool
    matched_rules: tuple[str, ...]
