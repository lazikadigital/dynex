import pytest
from app.solvers import (
    simulate_free_response,
    simulate_forced_response,
)


def test_free_response_success():
    assert simulate_free_response(
        m=1.0, c=0.5, k=4.0, x0=1.0, v0=0.0, t_start=0.0, t_end=5.0, n_points=50).success is True


def test_free_response_displacement():
    assert simulate_free_response(
        m=1.0, c=0.5, k=4.0, x0=1.0, v0=0.0, t_start=0.0, t_end=5.0, n_points=50).x[0] == pytest.approx(1.0)


def test_free_response_omega_n_zeta():
    result = simulate_free_response(
        m=1.0, c=0.5, k=4.0, x0=1.0, v0=0.0, t_start=0.0, t_end=5.0, n_points=50)
    assert result.omega_n == pytest.approx(2.0)
    assert result.zeta == pytest.approx(0.125)


def test_forced_response_success():
    assert simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, F0=1.0).success is True


def test_forced_response_displacement():
    result = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, F0=1.0)
    assert result.x[0] == pytest.approx(0.0)


def test_forced_response_omega_n_zeta():
    result = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, F0=1.0)
    assert result.omega_n == pytest.approx(2.0)
    assert result.zeta == pytest.approx(0.125)


def test_forced_response_final_displacement_convergence():
    result = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, F0=1.0)
    assert abs(result.x[-1] - 1.0 / 4.0) < 1e-2


# pytest tests/test_ode.py -v - Runs the tests
