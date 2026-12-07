import pytest
import numpy as np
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
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, force_mode="step", F0=1.0).success is True


def test_forced_response_displacement():
    result = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, force_mode="step", F0=1.0)
    assert result.x[0] == pytest.approx(0.0)


def test_forced_response_omega_n_zeta():
    result = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, force_mode="step", F0=1.0)
    assert result.omega_n == pytest.approx(2.0)
    assert result.zeta == pytest.approx(0.125)


def test_forced_response_final_displacement_convergence():
    result = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=20.0, n_points=100, force_mode="step", F0=1.0)
    assert abs(result.x[-1] - 1.0 / 4.0) < 1e-2


def test_harmonic_response_success():
    result = simulate_forced_response(
        m=1.0, c=0.5, k=4.0,
        x0=0.0, v0=0.0,
        t_start=0.0, t_end=20.0, n_points=200,
        force_mode="harmonic",
        F0=1.0, omega=2.0, phase=0.0,
    )
    assert result.success is True
    assert result.x[0] == pytest.approx(0.0)
    assert result.omega_n == pytest.approx(2.0)


def test_peak_displacements_near_and_far_from_resonance():
    """
    Checks that peak absolute displacement near resonance is significantly larger than far from resonance
    """
    c_light_damping = 0.08
    omega_near_resonance = 1.98
    omega_off_resonance = 6.0
    long_enough_time = 60.0
    enough_cycles_for_resonance = 2000
    margin = 3.0

    result_near_resonance = simulate_forced_response(
        m=1.0, c=c_light_damping, k=4.0,
        x0=0.0, v0=0.0,
        t_start=0.0, t_end=long_enough_time, n_points=enough_cycles_for_resonance,
        force_mode="harmonic",
        F0=1.0, omega=omega_near_resonance, phase=0.0,
    )
    result_off_resonance = simulate_forced_response(
        m=1.0, c=c_light_damping, k=4.0,
        x0=0.0, v0=0.0,
        t_start=0.0, t_end=long_enough_time, n_points=enough_cycles_for_resonance,
        force_mode="harmonic",
        F0=1.0, omega=omega_off_resonance, phase=0.0,
    )
    assert np.max(np.abs(result_near_resonance.x)) > margin * \
        np.max(np.abs(result_off_resonance.x))


def test_impulse_response_success():
    margin = 3.0
    result_without_pulse = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=5.0, n_points=1000,
        force_mode="impulse", J=0.0, t_hit=1.0, duration=0.5
    )
    result_with_pulse = simulate_forced_response(
        m=1.0, c=0.5, k=4.0, x0=0.0, v0=0.0, t_start=0.0, t_end=5.0, n_points=1000,
        force_mode="impulse", J=1.0, t_hit=1.0, duration=0.5
    )
    assert np.max(np.abs(result_with_pulse.x)) > max(
        1e-4, margin * np.max(np.abs(result_without_pulse.x)))


def test_monotonic_smoke_check():
    common_params = dict(
        m=1.0,
        c=0.5,
        k=4.0,
        x0=0.0,
        v0=0.0,
        t_start=0.0,
        t_end=5.0,
        n_points=1000,
        force_mode="impulse",
        t_hit=1.0,
        duration=0.5,
    )
    result_small = simulate_forced_response(**common_params, J=0.5)
    result_med = simulate_forced_response(**common_params, J=1.0)
    result_large = simulate_forced_response(**common_params, J=-2.0)

    assert np.max(np.abs(result_med.x)) > np.max(np.abs(result_small.x))
    assert np.max(np.abs(result_large.x)) > np.max(np.abs(result_med.x))


def test_impulse_rejects_non_positive_duration():
    with pytest.raises(ValueError, match="duration"):
        simulate_forced_response(
            m=1.0, c=0.5, k=4.0,
            x0=0.0, v0=0.0,
            t_start=0.0, t_end=5.0, n_points=100,
            force_mode="impulse",
            J=1.0, t_hit=1.0, duration=0.0,
        )

# pytest tests/test_ode.py -v     - Runs the tests
