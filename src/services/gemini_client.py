"""Thin wrapper around the official Google GenAI SDK."""

from __future__ import annotations

import json
from typing import Any

from google import genai
from google.genai import types


def call_gemini_json(api_key: str, model: str, prompt: str) -> dict[str, Any]:
    """Invoke Gemini and parse a strict JSON object response."""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.3,
        ),
    )
    raw_text = (response.text or "").strip()
    parsed = json.loads(raw_text)
    if not isinstance(parsed, dict):
        raise ValueError("Expected JSON object from Gemini")
    return parsed
