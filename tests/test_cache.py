"""Deterministic tests for BoundedTTLCache."""

from __future__ import annotations

from src.lib.cache import BoundedTTLCache


class FakeClock:
    def __init__(self, start: float = 100.0) -> None:
        self.t = start

    def now(self) -> float:
        return self.t


def test_lru_eviction_and_ttl_expiry() -> None:
    clock = FakeClock()
    cache: BoundedTTLCache[str] = BoundedTTLCache(max_size=2, ttl_seconds=10.0, clock=clock)
    cache.set("a", "1")
    cache.set("b", "2")
    assert cache.get("a") == "1"
    cache.set("c", "3")
    assert cache.get("b") is None
    assert cache.get("a") == "1"

    clock.t += 11.0
    assert cache.get("a") is None
