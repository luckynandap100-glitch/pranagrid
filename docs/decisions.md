# Architecture Decision Records (ADRs)

- **ADR-01: Pure Domain Isolation** — Domain calculations (`src/domain/`) have zero web/LLM imports so they remain 100% deterministic and unit-testable.
- **ADR-02: Injectable Clock** — Cache TTL and rate-limit windows accept a `Clock` protocol, eliminating flaky `time.sleep()` calls in tests.
- **ADR-03: Prompt-Guard + Number Firewall** — Untrusted notes are scanned and XML-fenced before LLM calls; outputs are checked for implausible numeric claims before serving.
