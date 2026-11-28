"""Prompt-injection defense package."""

from src.lib.prompt_guard.fence import fence_user_text
from src.lib.prompt_guard.scanner import scan_and_sanitize
from src.lib.prompt_guard.types import GuardResult

__all__ = ["GuardResult", "fence_user_text", "scan_and_sanitize"]
