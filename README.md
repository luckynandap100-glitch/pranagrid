# PranaGrid — Urban Air Quality & Micro-Climate Action Assistant

PranaGrid is a bilingual (**English / हिन्दी**) GenAI-powered assistant built for **Hack2Skill Virtual PromptWars – Challenge 6 (Urban Air Quality Assistant)**. It transforms severe winter smog and urban air pollution data into localized daily routines, budget-tiered indoor air quality (IAQ) hacks, commute exposure comparisons, purifier CADR sizing, and measurable weekly CO₂ / PM2.5 impact.

## Chosen Vertical

**Urban Air Quality & Winter Smog Management (Challenge 6)** — Designed for urban families, children, elderly residents, respiratory-sensitive individuals, and daily commuters navigating high-pollution winter micro-climates.

## Approach and Logic

PranaGrid separates generative personalization from deterministic environmental math so recommendations are context-aware, safe, and quantitatively reliable:

1. **Contextual AI Personalization (`src/services/ai_advisor.py`):** Evaluates five user inputs—**City/Neighborhood**, **Micro-Zone** (Residential, Main Road, Industrial, Green Belt), **Household Profile**, **Primary Commute**, and **Home Setup**—using **Google Gemini 2.5 Flash** (`google-genai` SDK) to generate structured JSON plans in English or Hindi.
2. **Deterministic Exposure & Impact Engine (`src/domain/exposure_engine.py`):**
   - Computes 24-hour winter thermal-inversion PM2.5 curves with zone multipliers.
   - Calculates weekly CO₂ saved (kg) and multiplicatively compounded PM2.5 exposure reduction (`1 - ∏(1 - r_i)`).
   - Estimates inhaled PM2.5 dose (µg/trip) across 5 urban transit modes and room purifier CADR requirements (4.8 ACH).
3. **Resilience & Security:** Combines a thread-safe bounded TTL LRU cache (`src/cache.py`), sliding-window rate limiting, strict Pydantic v2 validation, XSS/prompt-injection filtering (`src/security.py`), and a deterministic **Offline Fallback Engine**.

## How the Solution Works

- **Personalized Smog Action Engine:** Generates a localized risk advisory, 3 time-slotted low-emission routines, 3 budget-tiered IAQ hacks (**Zero-Cost**, **Low-Cost DIY**, **Home Setup**), and 3 sustainable lifestyle swaps.
- **24-Hour Thermal Inversion Smog Curve:** Plots hourly winter PM2.5 estimates and highlights safer midday ventilation windows (`11:30 AM – 4:00 PM`) versus morning/evening inversion peaks.
- **Live Direct Impact Simulator:** Interactive toggles compute real-time weekly/annual CO₂ savings and projected indoor/personal PM2.5 levels.
- **Commute Exposure & Room CADR Calculator:** Ranks transit modes by lowest inhaled PM2.5 dose and calculates bedroom CADR + DIY Corsi-Rosenthal box-fan sizing.
- **Inclusive Accessibility:** Instant **EN / हिं** bilingual toggle, Light/Dark + **WCAG High-Contrast** mode, skip-to-content navigation, ARIA live announcements, and `prefers-reduced-motion` support.

## Assumptions Made

- **Baseline City Profiles:** Pre-calibrated winter AQI and PM2.5 baselines are included for Delhi, Kolkata, Patna, Lucknow, Mumbai, and Bengaluru; custom city inputs use a representative urban winter profile (`AQI 224`, `PM2.5 98 µg/m³`).
- **Diurnal Inversion Curve:** Hourly multipliers model typical northern/eastern Indian winter boundary-layer thermal inversion peaks during morning and late-evening rush hours.
- **Commute & Impact Math:** Weekly commute CO₂ assumes 10 one-way trips/week; indoor CADR targets 4.8 air changes per hour (ACH); multiple PM2.5 interventions combine multiplicatively so total reduction stays strictly below 100%.

## Architecture & Project Structure

```text
pranagrid/
├── .github/workflows/ci.yml      # GitHub Actions CI (Ruff + Pytest)
├── src/
│   ├── app.py                    # FastAPI app, routes & middleware wiring
│   ├── config.py                 # Typed environment settings
│   ├── cache.py                  # Thread-safe bounded TTL LRU cache
│   ├── models.py                 # Strict Pydantic v2 schemas
│   ├── security.py               # Sanitization, injection defense, CSP & rate limiter
│   ├── domain/
│   │   ├── aqi_profiles.py       # City winter baselines & CPCB NAQI breakpoints
│   │   └── exposure_engine.py    # 24h curve, impact simulator, commute dose & CADR
│   ├── services/
│   │   └── ai_advisor.py         # Gemini 2.5 Flash client + bilingual offline fallback
│   └── static/
│       ├── index.html            # Accessible semantic HTML5 interface
│       ├── css/                  # Modular tokens, layout & component stylesheets
│       └── js/                   # Modular ES6 controllers (i18n, api, chart, simulator, main)
├── tests/                        # Unit, integration, security & accessibility tests
├── pyproject.toml                # Ruff & Pytest configuration
└── render.yaml                   # One-click Render deployment blueprint
```

## Local Setup & Run

```bash
git clone <your-public-repo-url>
cd pranagrid
python -m venv .venv
.venv\Scripts\activate        # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
uvicorn src.app:app --reload
```

Open `http://127.0.0.1:8000` in your browser. Run `pytest -v` to execute the full test suite.
