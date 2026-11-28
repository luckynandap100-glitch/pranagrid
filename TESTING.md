# Testing Strategy

PranaGrid v3 includes a fast, deterministic, multi-layered test suite (`pytest --cov=src --cov-fail-under=85 -v`):

- **Architectural Conventions (`test_conventions.py`):** File size caps and domain layer isolation.
- **Accessibility Audits (`test_a11y_contrast.py`, `test_a11y_html.py`):** Mathematical WCAG contrast verification, landmarks, labels, and reduced-motion CSS.
- **Security & Guardrails (`test_prompt_guard.py`, `test_number_firewall.py`, `test_rate_limit.py`):** Injection rules, XML fencing, hallucination firewall, and rate-limit recovery using injectable `FakeClock`.
- **Domain & Integration (`test_domain.py`, `test_cache.py`, `test_ai_advisor.py`, `test_api.py`):** End-to-end FastAPI `TestClient` verification of all endpoints and security headers.
