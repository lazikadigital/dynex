# Dynex

**Dynex** is a lightweight interactive scientific and engineering simulator.  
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

\[
m\ddot{x} + c\dot{x} + kx = F(t)
\]

is integrated in first-order form with state \((x, v)\).  
Derived quantities:

- Undamped natural frequency: \(\omega_n = \sqrt{k/m}\)
- Damping ratio: \(\zeta = c / (2\sqrt{km})\)

Regimes: underdamped (\(\zeta < 1\)), critically damped (\(\zeta = 1\)), overdamped (\(\zeta > 1\)).

## Project layout

```text
dynex/
├── src/app/           # Python package (API + physics + solvers)
├── tests/             # pytest
├── cpp/               # optional C++ numerical core (CMake)
├── frontend/          # future React client
├── pyproject.toml
└── README.md
