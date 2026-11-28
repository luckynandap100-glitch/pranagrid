# Testing Strategy — PranaGrid

Run the complete test suite with `pytest -v`:
- `tests/test_exposure_engine.py`: Verifies AQI breakpoints, 24-hour curve scaling, compounded PM2.5 math bounds, commute sorting, and CADR sizing.
- `tests/test_ai_advisor.py`: Verifies bilingual EN/HI offline fallback schema integrity and TTL cache hit/miss behavior.
- `tests/test_api.py`: Verifies all FastAPI endpoints, HTTP security headers, and prompt-injection/XSS rejection.
- `tests/test_accessibility_html.py`: Automated verification of HTML5 landmarks, skip link, ARIA live regions, and table headers.
