"""Deterministic tests for SlidingWindowRateLimiter."""

from __future__ import annotations

from src.middleware.rate_limit import SlidingWindowRateLimiter


class FakeClock:
    def __init__(self) -> None:
        self.t = 0.0

    def now(self) -> float:
        return self.t


def test_sliding_window_blocks_and_recovers() -> None:
    clock = FakeClock()
    limiter = SlidingWindowRateLimiter(max_requests=2, window_seconds=60.0, clock=clock)
    assert limiter.allow("1.2.3.4")
    assert limiter.allow("1.2.3.4")
    assert not limiter.allow("1.2.3.4")
    clock.t = 61.0
    assert limiter.allow("1.2.3.4")
