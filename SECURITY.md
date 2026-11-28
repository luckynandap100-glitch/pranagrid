# Security Architecture — PranaGrid

- **Secret Hygiene:** `GEMINI_API_KEY` is loaded strictly from environment variables (see `.env.example`) and never committed or exposed to clients.
- **Input Sanitization & Prompt-Injection Defense:** `src/security.py` strips control characters, escapes HTML markup, and blocks `<script>` / prompt-injection patterns with HTTP 422 responses.
- **HTTP Hardening & Abuse Control:** `SecurityHeadersMiddleware` sets `CSP`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, and `Permissions-Policy`. Per-IP sliding-window rate limiting protects LLM endpoints.
