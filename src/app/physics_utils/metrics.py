import numpy as np
import math


def peak_time(t: np.ndarray, x: np.ndarray) -> float:
    """Time at which |x| is maximum."""
    # find index for max absolute displacement
    max_index = np.argmax(np.abs(x))
    # find and return corresponding time
    return t[max_index]


def overshoot(x: np.ndarray, x_final: float = 0.0) -> float:
    """Maximum absolute deviation from x_final."""
    return np.max(np.abs(x - x_final))


def settling_time(
    t: np.ndarray,
    x: np.ndarray,
    band: float = 0.05,
    x_final: float = 0.0,
) -> float:
    """
    First time after which |x - x_final| stays within
    ±band * peak(|x - x_final|).
    Return math.nan (or float('nan')) if never settled.
    """
    peak = np.max(np.abs(x - x_final))
    if peak == 0.0:
        return t[0]

    threshold = band * peak
    outside = np.abs(x - x_final) > threshold

    if not np.any(outside):
        return t[0]          # already inside from the start

    last_outside_idx = np.where(outside)[0][-1]

    if last_outside_idx == len(t) - 1:
        return math.nan        # still outside at the final time

    # last index outside the band, then next sample
    return t[last_outside_idx + 1]
