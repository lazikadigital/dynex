import pytest
from app.physics_utils import (
    spring_force,
    damper_force,
    MassSpringSystem
)


def test_mass_spring_system_properties():
    sys = MassSpringSystem(m=1.0, k=4.0, c=0.5)
    assert sys.m == 1.0
    assert sys.k == 4.0
    assert sys.c == 0.5
    assert sys.omega_n == pytest.approx(2.0)
    assert sys.zeta == pytest.approx(0.125)


def test_force_method_matches_pure_functions():
    sys = MassSpringSystem(m=1.0, k=4.0, c=0.5)
    x, v = 0.5, 0.1
    expected = spring_force(sys.k, x) + damper_force(sys.c, v)
    assert sys.force(x, v) == pytest.approx(expected)


def test_invalid_mass_raises():
    with pytest.raises(ValueError, match="positive"):
        MassSpringSystem(m=-1.0, k=2.0)


def test_invalid_damping_raises():
    sys = MassSpringSystem(m=1.0, k=10.0, c=0.1)
    with pytest.raises(ValueError, match="non-negative"):
        sys.c = -0.1


# pytest tests/test_systems.py -v - Runs the tests
