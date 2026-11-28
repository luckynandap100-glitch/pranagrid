# Code Quality & Maintainability — PranaGrid

- **Modular Separation of Concerns:** Backend is split into `config`, `models`, `security`, `cache`, `domain/*`, and `services/*`. Frontend uses native ES6 modules (`i18n.js`, `api.js`, `chart.js`, `simulator.js`, `main.js`) and separated CSS layers (`tokens.css`, `layout.css`, `components.css`).
- **Static Analysis & Formatting:** Enforced via `pyproject.toml` (Ruff) and `.editorconfig`, verified automatically on every push by `.github/workflows/ci.yml`.
- **Type Safety:** Full Python 3.12 type annotations and Pydantic v2 runtime validation across all API boundaries.
