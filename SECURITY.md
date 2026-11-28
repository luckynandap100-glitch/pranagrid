# Security Architecture

PranaGrid v3 implements defense-in-depth across HTTP transport, input validation, and LLM prompt safety:

1. **Prompt-Injection Defense (`src/lib/prompt_guard/`):**
   - Strips zero-width/invisible Unicode characters (`hidden_characters`).
   - Detects and redacts `instruction_override`, `role_hijack`, `prompt_exfiltration`, `delimiter_injection`, and `safety_steering`.
   - Wraps untrusted user notes in XML-escaped `<user_note>` delimiters (`fence.py`).
2. **Numeric Hallucination Firewall (`src/lib/number_firewall.py`):**
   - Rejects LLM outputs claiming physically implausible AQI or PM2.5 numbers, falling back cleanly to the deterministic engine.
3. **Hardened HTTP Headers (`src/config/security_policy.py`):**
   - Strict `Content-Security-Policy` (`default-src 'self'`, `frame-ancestors 'none'`, `object-src 'none'`), `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, `COOP`, and `CORP`.
4. **Abuse & Supply-Chain Protection:**
   - Sliding-window per-IP rate limiting (`429 Too Many Requests`).
   - Automated `CodeQL` analysis (`.github/workflows/codeql.yml`), `Dependabot` (`.github/dependabot.yml`), and RFC 9116 `static/.well-known/security.txt`.
