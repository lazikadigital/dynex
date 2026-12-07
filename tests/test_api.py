import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "Ok"}


def test_properties():
    response = client.post("/system/properties",
                           json={"m": 1.0, "c": 0.5, "k": 4.0})
    assert response.status_code == 200
    data = response.json()
    assert data["omega_n"] == pytest.approx(2.0)
    assert data["zeta"] == pytest.approx(0.125)


def test_free_simulate():
    response = client.post("simulate", json={"m": 1.0, "c": 0.5, "k": 4.0, "x0": 1.0,
                           "v0": 0.0, "t_start": 0.0, "t_end": 5.0, "n_points": 50, "force": {"mode": "free"}})
    assert response.status_code == 200
    data = response.json()
    assert data["t"][0] == pytest.approx(0.0)
    assert data["x"][0] == pytest.approx(1.0)


def test_step_simulate():
    response = client.post("simulate", json={"m": 1.0, "c": 0.5, "k": 4.0, "x0": 0.0,
                           "v0": 0.0, "t_start": 0.0, "t_end": 20.0, "n_points": 100, "force": {"mode": "step", "F0": 1.0, "t_step": 1.0}})
    assert response.status_code == 200
    data = response.json()
    assert data["t"][0] == pytest.approx(0.0)
    assert data["x"][0] == pytest.approx(0.0)
    assert abs(data["x"][-1] - 1.0 / 4.0) < 1e-2


def test_harmonic_simulate():
    response = client.post("/simulate", json={
        "m": 1.0, "k": 4.0, "c": 0.5,
        "x0": 0.0, "v0": 0.0,
        "t_start": 0.0, "t_end": 20.0, "n_points": 200,
        "force": {
            "mode": "harmonic",
            "F0": 1.0,
            "omega": 2.0,
            "phase": 0.0
        }
    })
    assert response.status_code == 200
    data = response.json()
    assert data["applied_force"]["mode"] == "harmonic"
    assert len(data["x"]) == 200


def test_impulse_simulate():
    response = client.post("/simulate", json={
        "m": 1.0, "k": 4.0, "c": 0.5,
        "x0": 0.0, "v0": 0.0,
        "t_start": 0.0, "t_end": 5.0, "n_points": 1000,
        "force": {
            "mode": "impulse",
            "J": 1.0,
            "t_hit": 1.0,
            "duration": 0.5,
        }    
    })

    assert response.status_code == 200
    data = response.json()
    assert data["applied_force"]["mode"] == "impulse"



# pytest tests/test_api.py -v - Runs the tests
