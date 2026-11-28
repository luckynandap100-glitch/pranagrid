"""Structured JSON logger."""

from __future__ import annotations

import json
import logging
from typing import Any


def get_logger(name: str, level: str = "INFO") -> logging.Logger:
    """Return a configured logger instance."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(handler)
    logger.setLevel(getattr(logging, level, logging.INFO))
    return logger


def log_event(logger: logging.Logger, event: str, **fields: Any) -> None:
    """Emit a structured JSON log record."""
    payload = {"event": event, **fields}
    logger.info(json.dumps(payload, default=str))
