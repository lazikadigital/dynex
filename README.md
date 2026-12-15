# DynexLab

**DynexLab** is a lightweight interactive scientific and engineering simulator.  
The first model is the classical **mass–spring–damper** system: free and forced response, standard vibration metrics, and a small HTTP API intended for future web / desktop front ends.

The project is designed as a clean learning-to-product path: solid Python numerics first, a FastAPI backend second, optional high-performance C++ kernels later, and a React UI when the API contract is stable.

## Features (v0.1 direction)

- Mass–spring–damper physics utilities (forces, natural frequency, damping ratio)
- Numerical integration via SciPy (`solve_ivp`)
- Performance metrics: peak time, overshoot, settling time
- FastAPI service with validated request/response models
- Test suite with `pytest` (unit tests + API tests)
- Optional C++ library layout for analytical kernels (CMake), not required for the Python path

## Physical model

The second-order system


m / ddot{x} + c / dot{x} + kx = F(t)


is integrated in first-order form with state (x, v).  
Derived quantities:

- Undamped natural frequency: omega_n = sqrt(k / m)
- Damping ratio: zeta = c / (2 * sqrt(km))

Regimes: under-damped (zeta < 1), critically damped (zeta = 1), over-damped (zeta > 1).

## Project layout

```text
dynex/
├── src/app/           # Python package (API + physics + solvers)
├── tests/             # pytest
├── cpp/               # optional C++ numerical core (CMake)
├── frontend/          # future React client
├── pyproject.toml
└── README.md
```



## API examples

Base URL (local): `http://127.0.0.1:8000`

Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Health

```http
GET /health

Example response:
{ "status": "Ok" }
```

### System properties

```http
POST /system/properties
Content-Type: application/json
{
  "m": 1.0,
  "k": 4.0,
  "c": 0.5
}

Example response:
{
  "omega_n": 2.0,
  "zeta": 0.125
}
```

### Simulate — free response

```http
POST /simulate
Content-Type: application/json
{
  "m": 1.0,
  "k": 4.0,
  "c": 0.5,
  "x0": 1.0,
  "v0": 0.0,
  "t_start": 0.0,
  "t_end": 15.0,
  "n_points": 501,
  "force": {
    "mode": "free"
  }
}

Example response:
Returns time series t, x, v, plus omega_n, zeta, peak_time, overshoot, settling_time, and the echoed applied_force
```

### Simulate — step force

```http
POST /simulate
Content-Type: application/json
{
  "m": 1.0,
  "k": 4.0,
  "c": 0.5,
  "x0": 0.0,
  "v0": 0.0,
  "t_start": 0.0,
  "t_end": 20.0,
  "n_points": 501,
  "force": {
    "mode": "step",
    "F0": 1.0,
    "t_step": 0.0
  }
}

Example response: 
Returns all from above, plus for a unit step, displacement should approach the steady state x_infty = F_0 / k (here 0.25) as t becomes large.
```

### Simulate — harmonic force

```http
POST /simulate
Content-Type: application/json
{
  "m": 1.0,
  "k": 4.0,
  "c": 0.5,
  "x0": 0.0,
  "v0": 0.0,
  "t_start": 0.0,
  "t_end": 20.0,
  "n_points": 200,
  "force": {
    "mode": "harmonic",
    "F0": 1.0,
    "omega": 2.0,
    "phase": 0.0
  }
}

Example response: 
Returns similar from above, with one important note:
Settling time is defined relative to equilibrium (0). Under ongoing harmonic drive the response typically remains oscillatory, so settling time may be undefined (null/nan).
```

### Simulate — impulse (finite rectangular pulse)

DynexLab models an impulse as a short rectangular force pulse with magnitude
chosen so that the integrated force equals `J` (N·s):

F(t) = J / duration  for  t in [t_hit, t_hit + duration),  else 0.

When `duration` is much smaller than the natural period 2π/ωₙ, this
approaches an ideal impulse. After the pulse, the motion is free ring-down
(metrics use x_final = 0).

```http
POST /simulate
Content-Type: application/json
{
  "m": 1.0,
  "k": 4.0,
  "c": 0.5,
  "x0": 0.0,
  "v0": 0.0,
  "t_start": 0.0,
  "t_end": 20.0,
  "n_points": 200,
  "force": {
    "mode": "impulse",
    "J": 1.0,
    "t_hit": 1.0,
    "duration": 0.05
  }
}

**Note on pulse width:** The rectangular pulse lasts `duration` seconds
starting at `t_hit`. Choose `n_points` large enough that several samples
fall inside the pulse (rule of thumb: average step
`(t_end - t_start) / (n_points - 1)` should be smaller than `duration`,
ideally several times smaller). Very short pulses still work better with
finer grids because output is reported on `t_eval`.

Example response: 
Returns similar from above, with one important note:
Like in the case of harmonic force, x_final = 0.0 (pulse then free ring-down).
```


### Optional: `.env.example`

```text
ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173,http://localhost:3000,http://127.0.0.1:3000
```

# Terminal 1 — API
uvicorn app.main:app --reload --app-dir src

# Terminal 2 — UI
cd frontend && npm run dev
