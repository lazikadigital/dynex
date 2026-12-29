
[![CI](https://github.com/lazikadigital/dynex/actions/workflows/ci.yml/badge.svg)](https://github.com/lazikadigital/dynex/actions/workflows/ci.yml)

# DynexLab

Interactive scientific / engineering simulator.
**Version 0.1.0** — mass–spring–damper vertical slice (API, UI, deploy, CI).

**Live app:** [https://dynexlab.net](https://dynexlab.net)  
**API:** [https://api.dynexlab.net](https://api.dynexlab.net) · [OpenAPI docs](https://api.dynexlab.net/docs)  
**Health:** [https://api.dynexlab.net/health](https://api.dynexlab.net/health)

The first experiment is the classical **mass–spring–damper** system: free and forced response, standard vibration metrics, and a small web client that talks only to the HTTP API.

## Why this project

Notebooks are enough to plot $m\ddot{x} + c\dot{x} + kx = F(t)$. DynexLab is practice for **shipping a thin product**:

- Numerics and metrics in testable Python  
- Validated JSON API (FastAPI + Pydantic)  
- React + TypeScript UI  
- Split deployment (static front end + API service)

## Features (mass–spring)

| Area | Detail |
|------|--------|
| Physics | $\omega_n = \sqrt{k/m}$, $\zeta = c/(2\sqrt{km})$ |
| Integration | SciPy `solve_ivp`, state $(x, v)$ |
| Forcing | Free, step, harmonic, finite rectangular impulse (area $J$) |
| Metrics | Peak time, overshoot, settling time |
| API | `GET /health`, `POST /system/properties`, `POST /simulate` |
| UI | Form validation, light/dark theme, Recharts time series |
| Quality | `pytest` for physics, solvers, and API |

## Architecture

```text
Browser (dynexlab.net)
    │  HTTPS JSON
    ▼
FastAPI (api.dynexlab.net)
    │  Pydantic validate → solvers → metrics
    ▼
JSON { t, x, v, omega_n, zeta, ... }
```

- physics_utils — pure formulas and metrics (no HTTP)
- solvers — solve_ivp wrappers and force inputs
- api — routes and request/response models only
- frontend/ — Vite + React + TypeScript (Firebase Hosting)

## Tech stack

| Layer | Choices |
| --- | --- |
| API | Python 3.10+, FastAPI, Pydantic v2, NumPy, SciPy |
| UI | React, TypeScript, React Router, Tailwind CSS, Recharts |
| Hosting | Firebase Hosting (UI), Render (API) |
| Optional | C++ helpers under cpp/ (not required for the live demo) |

## Quick start (local)

### API

```bash
python -m venv .venv
```
#### Windows: 
```bash
.venv\Scripts\activate
``` 
#### macOS/Linux:  
```bash
.venv/bin/activate
```

```bash
pip install -e ".[dev]"
```

#### Optional .env for local UI:
#### ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

```bash
uvicorn app.main:app --reload --app-dir src
```

- API: [127.0.0.1](http://127.0.0.1:8000/)
- Docs: [127.0.0.1/docs](http://127.0.0.1:8000/docs)

### Front end
```bash
cd frontend
npm install
```
#### .env or .env.development:
#### VITE_API_BASE_URL=http://127.0.0.1:8000
```bash
npm run dev
```
- UI: [localhost](http://localhost:5173/)

### Tests

pytest

## Example: simulate (free response)

POST /simulate
Content-Type: application/json

```json
{
  "m": 1.0,
  "k": 4.0,
  "c": 0.5,
  "x0": 1.0,
  "v0": 0.0,
  "t_start": 0.0,
  "t_end": 15.0,
  "n_points": 501,
  "force": { "mode": "free" }
}
```

Other force modes: step (F0, t_step), harmonic (F0, omega, phase), impulse (J, t_hit, duration). See the live OpenAPI docs for full schemas.

## Project layout

```text
├── src/app/      # FastAPI app, physics, solvers
├── tests/        # pytest
├── frontend/     # React client
├── cpp/          # optional C++ experiments
├── pyproject.toml
├── LICENSE
└── README.md
```

## Design notes

1. **One source of truth for numerics** — the browser charts API results; it does not re-implement the ODE.
2. **Discriminated force config** — adding a mode extends the schema without ad hoc flags.
3. **Env-based CORS and API base URL** — local and production differ only by configuration.
4. **Metrics depend on mode** — e.g. step uses $x_{\mathrm{final}} = F_0/k$; free/impulse use equilibrium at 0. Under persistent harmonic drive, settling time may be undefined.
