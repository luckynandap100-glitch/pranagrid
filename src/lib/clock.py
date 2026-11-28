"""Injectable clock abstraction for deterministic testing."""

from __future__ import annotations

import time
from typing import Protocol


class Clock(Protocol):
    """Monotonic clock protocol."""

    def now(self) -> float: ...


class SystemClock:
    """Production monotonic clock."""

    def now(self) -> float:
        return time.monotonic()
