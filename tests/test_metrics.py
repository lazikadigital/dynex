import numpy as np
import pytest
from app.physics_utils import peak_time, overshoot, settling_time


def test_peak_time_simple():
    t = np.array([0.0, 1.0, 2.0, 3.0])
    x = np.array([0.0, 2.0, -3.0, 0.5])  # peak |x| at t=2
    assert peak_time(t, x) == pytest.approx(2.0)


def test_overshoot():
    x = np.array([0.0, 1.2, 0.8, 1.0])
    assert overshoot(x, x_final=1.0) == pytest.approx(1.0)


def test_settling_time_finds_last_exit():
    t = np.linspace(0.0, 10.0, 11)
    x = np.array([1.0, 0.5, 0.2, 0.08, 0.12, 0.04, 0.03, 0.02, 0.01, 0.0, 0.0])
    # With band=0.05 and peak=1 → threshold=0.05; last outside around t where |x|>0.05
    ts = settling_time(t, x, band=0.05, x_final=0.0)
    # adjust if your grid/logic differs slightly; assert finite and ordered
    assert ts == pytest.approx(5.0)


# pytest tests/test_metrics.py -v - Runs the tests
