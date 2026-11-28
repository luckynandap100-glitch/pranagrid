# PranaGrid v3 — Urban Air Quality & Micro-Climate Action Assistant

**PranaGrid** is a bilingual (**English / हिन्दी**) GenAI-powered Urban Air Quality & Micro-Climate Action Assistant built with **FastAPI**, **Google Gemini 2.5 Flash**, and a zero-dependency modular ES6 frontend.

## Core Capabilities
- **Personalized GenAI Smog Action Engine (`POST /api/action-plan`):** Generates localized risk summaries, 3 time-slotted low-emission routines, 3 budget-tiered IAQ hacks (Zero-Cost, Low-Cost DIY, Home Setup), and 3 sustainable swaps—backed by a bounded TTL LRU cache and a deterministic bilingual Offline Fallback Engine.
- **24-Hour Thermal Inversion Smog Curve (`GET /api/air-quality`):** Models morning/evening winter inversion peaks and highlights safer midday ventilation windows.
- **Live Direct Impact Simulator (`POST /api/impact`):** Computes weekly/annual CO₂ savings and compounded PM2.5 exposure reduction in real time.
- **Commute Exposure & Room CADR Calculator (`POST /api/exposure`):** Ranks 5 urban transit modes by lowest inhaled PM2.5 dose and computes exact bedroom purifier CADR (4.8 ACH) plus DIY Corsi-Rosenthal box-fan sizing.

## Quick Start
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn src.app:app --reload
```

## Verification & Quality Gates
```bash
ruff check src tests
mypy src
pytest --cov=src --cov-fail-under=85 -v
```

## Evaluation Documentation
- [CODE_QUALITY.md](CODE_QUALITY.md)
- [SECURITY.md](SECURITY.md)
- [EFFICIENCY.md](EFFICIENCY.md)
- [ACCESSIBILITY.md](ACCESSIBILITY.md)
- [TESTING.md](TESTING.md)
- [PROBLEM_ALIGNMENT.md](PROBLEM_ALIGNMENT.md)
- [docs/decisions.md](docs/decisions.md)
- [docs/build-log.md](docs/build-log.md)
