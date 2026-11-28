# Efficiency & Performance

- **Bounded TTL LRU Cache (`src/lib/cache.py`):** Prevents redundant Gemini API calls and bounds memory strictly to `CACHE_MAX_SIZE` (256 entries) with `CACHE_TTL_SECONDS` (600s).
- **Zero-Bundle Vanilla Frontend:** Native ES6 modules and modular CSS without heavy JS frameworks or third-party CDN round-trips.
- **Fast Deterministic Engines:** O(1)/O(N) pure Python domain models (`smog_curve`, `commute`, `cadr`, `impact`) execute in sub-millisecond latency.
