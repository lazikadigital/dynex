from fastapi import APIRouter
from fastapi import HTTPException

from .models import SystemParams, SystemProperties, SimulationRequest, SimulationResponse
from app.physics_utils import natural_frequency, damping_ratio
from app.solvers.ode import simulate_free_response, simulate_forced_response


router = APIRouter()


@router.get("/health")
async def health() -> dict[str, str]:
    return {"status": "Ok"}


@router.post("/system/properties", response_model=SystemProperties)
async def system_properties(params: SystemParams) -> SystemProperties:
    """Calculate natural frequency and damping ratio for a mass-spring-damper system."""
    return SystemProperties(
        omega_n=natural_frequency(params.m, params.k),
        zeta=damping_ratio(params.m, params.c, params.k)
    )


@router.post("/simulate", response_model=SimulationResponse)
async def simulate(request: SimulationRequest) -> SimulationResponse:
    """Simulate the response of a mass-spring-damper system."""
    if request.t_end <= request.t_start:
        raise HTTPException(
            status_code=422, detail="t_end must be greater than t_start")

    if request.force.mode == "free":
        result = simulate_free_response(
            m=request.m,
            c=request.c,
            k=request.k,
            x0=request.x0,
            v0=request.v0,
            t_start=request.t_start,
            t_end=request.t_end,
            n_points=request.n_points
        )
    elif request.force.mode == "step":
        result = simulate_forced_response(
            m=request.m,
            c=request.c,
            k=request.k,
            x0=request.x0,
            v0=request.v0,
            t_start=request.t_start,
            t_end=request.t_end,
            n_points=request.n_points,
            force_mode="step",
            F0=request.force.F0,
            t_step=request.force.t_step
        )
    elif request.force.mode == "harmonic":
        result = simulate_forced_response(
            m=request.m,
            c=request.c,
            k=request.k,
            x0=request.x0,
            v0=request.v0,
            t_start=request.t_start,
            t_end=request.t_end,
            n_points=request.n_points,    
            force_mode="harmonic",
            F0=request.force.F0,
            omega=request.force.omega,
            phase=request.force.phase,
        )    
    elif request.force.mode == "impulse":   
        result = simulate_forced_response(
            m=request.m,
            c=request.c,
            k=request.k,
            x0=request.x0,
            v0=request.v0,
            t_start=request.t_start,
            t_end=request.t_end,
            n_points=request.n_points,    
            force_mode="impulse",
            J=request.force.J,
            t_hit=request.force.t_hit,
            duration=request.force.duration
        )
    else:
        raise HTTPException(status_code=400, detail="Invalid force mode")

    if not result.success:
        raise HTTPException(status_code=500, detail="Simulation failed")

    return SimulationResponse(
        t=result.t,
        x=result.x,
        v=result.v,
        omega_n=result.omega_n,
        zeta=result.zeta,
        peak_time=result.peak_time,
        overshoot=result.overshoot,
        settling_time=result.settling_time,
        applied_force=request.force
    )
