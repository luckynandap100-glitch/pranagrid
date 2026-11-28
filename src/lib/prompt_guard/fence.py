"""XML-style fencing for untrusted user content in LLM prompts."""

from __future__ import annotations


def fence_user_text(label: str, text: str) -> str:
    """Wrap sanitized user text in explicit data delimiters."""
    safe_text = text.replace("<", "&lt;").replace(">", "&gt;")
    return f"<{label}>{safe_text}</{label}>"
