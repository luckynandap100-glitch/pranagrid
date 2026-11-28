"""Bounded TTL LRU cache for deterministic efficiency."""

from __future__ import annotations

from collections import OrderedDict
from typing import Generic, TypeVar

from src.lib.clock import Clock, SystemClock

V = TypeVar("V")


class BoundedTTLCache(Generic[V]):
    """In-memory LRU cache with strict entry cap and TTL expiration."""

    def __init__(
        self,
        max_size: int = 256,
        ttl_seconds: float = 600.0,
        clock: Clock | None = None,
    ) -> None:
        self._max_size = max(1, max_size)
        self._ttl = max(1.0, ttl_seconds)
        self._clock: Clock = clock or SystemClock()
        self._store: OrderedDict[str, tuple[float, V]] = OrderedDict()

    def get(self, key: str) -> V | None:
        """Fetch a non-expired item and promote it as most-recently used."""
        entry = self._store.get(key)
        if entry is None:
            return None
        expires_at, value = entry
        if self._clock.now() >= expires_at:
            del self._store[key]
            return None
        self._store.move_to_end(key)
        return value

    def set(self, key: str, value: V) -> None:
        """Insert or update an entry, evicting the oldest if full."""
        expires_at = self._clock.now() + self._ttl
        self._store[key] = (expires_at, value)
        self._store.move_to_end(key)
        while len(self._store) > self._max_size:
            self._store.popitem(last=False)

    def __len__(self) -> int:
        return len(self._store)
