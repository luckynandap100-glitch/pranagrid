"""Sanitized JSON error handlers preventing stack-trace leakage."""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.lib.logger import get_logger, log_event

_LOGGER = get_logger("pranagrid.errors")


def register_error_handlers(app: FastAPI) -> None:
    """Attach global exception handlers to the FastAPI application."""

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        log_event(_LOGGER, "unhandled_error", path=request.url.path, error=type(exc).__name__)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error. Please retry shortly."},
        )
