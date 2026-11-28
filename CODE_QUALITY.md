# Code Quality Architecture

PranaGrid v3 enforces strict micro-modularity, static typing, and automated architectural conventions:

1. **Micro-Modular Layered Design:**
   - `src/config/`: Immutable runtime settings, city baselines, limits, and centralized security policy.
   - `src/domain/`: Pure, framework-free Python domain engines (`aqi_bands`, `smog_curve`, `commute`, `cadr`, `impact`, `models`).
   - `src/lib/`: Reusable infrastructure (`cache`, `clock`, `logger`, `prompt_guard/`, `number_firewall`).
   - `src/middleware/`: Security headers, sliding-window rate limiter, and sanitized error handlers.
   - `src/services/`: Gemini client wrapper, bilingual deterministic fallback, and action plan orchestrator.
   - `src/routes/`: Thin FastAPI routers wired via `create_app()` factory in `src/app.py`.
2. **Automated Convention Enforcement (`tests/test_conventions.py`):**
   - Verifies every Python file in `src/` stays `<= 130` lines and every ES6 JS module stays `<= 100` lines.
   - AST-checks `src/domain/` to guarantee zero imports from `fastapi`, `starlette`, or `google`.
3. **Static Analysis & CI Gates:**
   - `ruff` with complexity cap (`C901 <= 8`), bugbear (`B`), simplify (`SIM`), pyupgrade (`UP`), and bandit (`S`).
   - `mypy --strict` across `src/`.
