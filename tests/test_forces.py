import pytest
from app.physics_utils import (
    spring_force,
    damper_force,
    natural_frequency,
    damping_ratio,
)


def test_spring_force():
    assert spring_force(10.0, 0.5) == pytest.approx(-5.0)


def test_damper_force():
    assert damper_force(2.0, 0.3) == pytest.approx(-0.6)


def test_natural_frequency():
    assert natural_frequency(1.0, 4.0) == pytest.approx(2.0)


def test_damping_ratio():
    assert damping_ratio(1.0, 0.5, 4.0) == pytest.approx(0.125)


def test_natural_frequency_rejects_non_positive():
    with pytest.raises(ValueError):
        natural_frequency(0.0, 4.0)


def test_damping_ratio_rejects_non_positive():
    with pytest.raises(ValueError):
        damping_ratio(1.0, -0.5, 4.0)


# pytest tests/test_forces.py -v - Runs the tests
