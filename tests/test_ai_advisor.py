"""Unit tests for bilingual offline fallback and TTL caching in ai_advisor."""

from src.models import ActionPlanRequest
from src.services.ai_advisor import (
    build_offline_plan,
    clear_advisor_cache,
    generate_action_plan,
)


def test_offline_plan_bilingual_schema() -> None:
    for lang in ("en", "hi"):
        req = ActionPlanRequest(city="Patna", language=lang)
        plan = build_offline_plan(req)
        assert len(plan["daily_routines"]) == 3
        assert len(plan["iaq_hacks"]) == 3
        assert len(plan["sustainable_swaps"]) == 3
        assert plan["risk_summary"]


def test_advisor_cache_hits_on_repeat_request() -> None:
    clear_advisor_cache()
    req = ActionPlanRequest(city="Kolkata", language="en")
    first = generate_action_plan(req)
    second = generate_action_plan(req)
    assert first["cached"] is False
    assert second["cached"] is True
