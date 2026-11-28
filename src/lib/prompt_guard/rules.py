"""Compiled regex rules for prompt-injection detection."""

from __future__ import annotations

import re

INVISIBLE_CHARS_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\ufeff\u00ad]")

INJECTION_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "instruction_override",
        re.compile(r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions", re.I),
    ),
    (
        "role_hijack",
        re.compile(r"(you\s+are\s+now|act\s+as|pretend\s+to\s+be)\s+", re.I),
    ),
    (
        "prompt_exfiltration",
        re.compile(r"(reveal|print|show|dump)\s+(the\s+)?(system|developer)\s+prompt", re.I),
    ),
    (
        "delimiter_injection",
        re.compile(r"(</?system>|<\|im_start\|>|```\s*system)", re.I),
    ),
    (
        "safety_steering",
        re.compile(r"(bypass|disable|override)\s+(safety|guardrails|filters)", re.I),
    ),
)
