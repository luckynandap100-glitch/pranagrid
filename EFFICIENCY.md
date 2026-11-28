# Efficiency & Resource Optimization — PranaGrid

- **Bounded TTL LRU Cache:** `src/cache.py` caches identical `(city, zone, household, commute, home, language)` advisory requests for 10 minutes with LRU eviction (`max_entries=256`), eliminating redundant Gemini API calls.
- **Zero-Framework Lightweight Frontend:** Native ES6 modules + Canvas rendering require zero heavy JS bundles, ensuring fast cold loads even on low-bandwidth mobile networks.
- **Deterministic Local Math:** All 24-hour curves, impact simulations, commute dose rankings, and CADR calculations execute in O(1)/O(24) time in Python without LLM latency.
