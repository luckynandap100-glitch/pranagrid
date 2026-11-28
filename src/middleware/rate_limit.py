"""Sliding-window in-memory rate limiter for API endpoints."""

from __future__ import annotations

from collections import deque

from src.lib.clock import Clock, SystemClock


class SlidingWindowRateLimiter:
    """Per-client sliding-window request limiter."""

    def __init__(
        self,
        max_requests: int = 60,
        window_seconds: float = 60.0,
        clock: Clock | None = None,
    ) -> None:
        self._max_requests = max(1, max_requests)
        self._window = max(1.0, window_seconds)
        self._clock: Clock = clock or SystemClock()
        self._hits: dict[str, deque[float]] = {}

    def allow(self, client_key: str) -> bool:
        """Return True if client_key is within its rate budget."""
        now = self._clock.now()
        cutoff = now - self._window
        bucket = self._hits.setdefault(client_key, deque())
        while bucket and bucket[0] <= cutoff:
            bucket.popleft()
        if len(bucket) >= self._max_requests:
            return False
        bucket.append(now)
        return True
