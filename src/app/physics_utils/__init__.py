"""Physics utilities for DynexLab.

Public API
----------
- spring_force, damper_force
- natural_frequency, damping_ratio
- MassSpringSystem,
- peak_time, overshoot, settling_time
"""

from .forces import (
    spring_force,
    damper_force,
    natural_frequency,
    damping_ratio,
)
from .systems import MassSpringSystem
from .metrics import (
    peak_time,
    overshoot,
    settling_time
)

__all__ = [
    "spring_force",
    "damper_force",
    "natural_frequency",
    "damping_ratio",
    "MassSpringSystem",
    "peak_time",
    "overshoot",
    "settling_time"
]
