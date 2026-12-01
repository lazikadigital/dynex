import numpy as np
from scipy.integrate import solve_ivp
from typing import Callable
from numpy.typing import ArrayLike, NDArray
from dataclasses import dataclass, field
import math


from app.physics_utils import natural_frequency, damping_ratio, peak_time, overshoot, settling_time
from .forces_input import step_force


@dataclass
class SimulationResult:
    success: bool
    omega_n: float
    zeta: float
    peak_time: float
    overshoot: float
    settling_time: float
    t: list[float] = field(default_factory=list)
    x: list[float] = field(default_factory=list)
    v: list[float] = field(default_factory=list)


def free_response_ode(
        t: float,
        y: np.ndarray,
        m: float,
        c: float,
        k: float
) -> np.ndarray:
    """Mass-spring-damper free response (F = 0).

    State vector y = [x, v]
    """
    x, v = y
    dxdt = v
    dvdt = (-c * v - k * x) / m
    return np.array([dxdt, dvdt])


def forced_ode(
    t: float,
    y: ArrayLike,
    m: float,
    c: float,
    k: float,
    F: Callable[[float], float],
) -> NDArray[np.float64]:
    """Mass-spring-damper external force present F(t).

    State vector y = [x, v]
    """
    x, v = y
    dxdt = v
    dvdt = (F(t) - c*v - k*x) / m
    return np.array([dxdt, dvdt])


def simulate_free_response(
    m: float,
    c: float,
    k: float,
    x0: float,
    v0: float,
    t_start: float,
    t_end: float,
    n_points: int,
    rtol: float = 1e-6,
    atol: float = 1e-8,
) -> SimulationResult:
    """Wrapper function that simulates the free response of a mass-spring-damper system using solve_ivp.

    and returns a FreeResponseResult dataclass containing the time, displacement, velocity, and success flag.
    """
    sol = solve_ivp(
        free_response_ode,
        t_span=(t_start, t_end),
        y0=[x0, v0],
        t_eval=np.linspace(t_start, t_end, n_points),
        args=(m, c, k),
        rtol=rtol,
        atol=atol,
    )
    if sol.success:
        return SimulationResult(
            success=True,
            omega_n=natural_frequency(m, k),
            zeta=damping_ratio(m, c, k),
            peak_time=peak_time(sol.t, sol.y[0]),
            overshoot=overshoot(sol.y[0], sol.y[0][-1]),
            settling_time=settling_time(
                sol.t, sol.y[0], band=0.05),
            t=sol.t.tolist(),
            x=sol.y[0].tolist(),
            v=sol.y[1].tolist(),
        )
    else:
        return SimulationResult(
            success=False,
            omega_n=natural_frequency(m, k),
            zeta=damping_ratio(m, c, k),
            peak_time=0.0,
            overshoot=0.0,
            settling_time=math.nan,
            t=sol.t.tolist(),
            x=[],
            v=[],
        )


def simulate_forced_response(
    m: float,
    c: float,
    k: float,
    x0: float,
    v0: float,
    t_start: float,
    t_end: float,
    n_points: int,
    F0: float = 1.0,
    t_step: float = 0.0,
    rtol: float = 1e-6,
    atol: float = 1e-8,
) -> SimulationResult:
    """Wrapper function that simulates the response of a mass-spring-damper system under 
    a step force using solve_ivp. Returns a SimulationResult dataclass containing the time, displacement, velocity, 
    and success flag.
   """
    sol = solve_ivp(
        forced_ode,
        t_span=(t_start, t_end),
        y0=[x0, v0],
        t_eval=np.linspace(t_start, t_end, n_points),
        args=(m, c, k, lambda t: step_force(t, F0=F0, t_step=t_step)),
        rtol=rtol,
        atol=atol,
    )
    if sol.success:
        return SimulationResult(
            success=True,
            omega_n=natural_frequency(m, k),
            zeta=damping_ratio(m, c, k),
            peak_time=peak_time(sol.t, sol.y[0]),
            overshoot=overshoot(sol.y[0], sol.y[0][-1]),
            settling_time=settling_time(
                sol.t, sol.y[0], band=0.05, x_final=F0 / k),
            t=sol.t.tolist(),
            x=sol.y[0].tolist(),
            v=sol.y[1].tolist(),
        )
    else:
        return SimulationResult(
            success=False,
            omega_n=natural_frequency(m, k),
            zeta=damping_ratio(m, c, k),
            peak_time=0.0,
            overshoot=0.0,
            settling_time=math.nan,
            t=sol.t.tolist(),
            x=[],
            v=[],
        )


# force_type: "step" | "harmonic" | "impulse" # WHEN I ADD HARMONIC AND IMPULSE FORCES.
