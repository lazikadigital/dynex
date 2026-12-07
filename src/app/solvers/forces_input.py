import math


def step_force(t: float, F0: float = 1.0, t_step: float = 0.0) -> float:
    """F = F0 for t >= t_step, else 0."""
    return F0 if t >= t_step else 0.0


def harmonic_force(
    t: float,
    F0: float = 1.0,
    omega: float = 2.0,
    phase: float = 0.0,
) -> float:
    """F(t) = F0 * cos(ω t + φ). Scalar t for solve_ivp."""
    return F0 * math.cos(omega * t + phase)


def pulse_force(
    t: float,
    J: float,
    t_hit: float,
    duration: float,
) -> float:
    """Rectangular pulse with ∫F dt = J over [t_hit, t_hit + duration).

    For short duration relative to the simulation grid, prefer a finer
    n_points (or a longer duration) so the pulse is visible on t_eval.
    """
    if duration <= 0:
        return 0.0
    if t_hit <= t < t_hit + duration:
        return J / duration
    return 0.0
