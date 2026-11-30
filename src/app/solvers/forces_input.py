def step_force(t: float, F0: float = 1.0, t_step: float = 0.0) -> float:
    """F = F0 for t >= t_step, else 0."""
    return F0 if t >= t_step else 0.0
