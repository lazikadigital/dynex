from pydantic import BaseModel, Field
from typing import Literal, Annotated


class SystemParams(BaseModel):
    m: float = Field(gt=0.0, description="Mass (kg)")
    k: float = Field(gt=0.0, description="Stiffness (N/m)")
    c: float = Field(ge=0.0, description="Damping coefficient (Ns/m)")


class SystemProperties(BaseModel):
    omega_n: float = Field(description="Natural frequency (rad/s)")
    zeta: float = Field(description="Damping ratio")


class FreeForce(BaseModel):
    mode: Literal["free"] = "free"


class StepForce(BaseModel):
    mode: Literal["step"] = "step"
    F0: float = Field(description="Step force magnitude (N)")
    t_step: float = Field(0.0, ge=0.0, description="Time step is applied (s)")


class HarmonicForce(BaseModel):
    mode: Literal["harmonic"] = "harmonic"
    F0: float = Field(1.0, description="Force amplitude (N)")
    omega: float = Field(gt=0.0, description="Driving frequency (rad/s)")
    phase: float = Field(0.0, description="Phase (rad)")


class ImpulseForce(BaseModel):
    mode: Literal["impulse"] = "impulse"
    J: float = Field(description="Impulse (integrated force) in N·s")
    t_hit: float = Field(0.0, ge=0.0, description="Pulse start time (s)")
    duration: float = Field(
        gt=0.0,
        description="Pulse width Δt (s); F = J/Δt on the interval",
    )


ForceConfig = Annotated[
    FreeForce | StepForce | HarmonicForce | ImpulseForce,
    Field(discriminator="mode"),
]


class SimulationRequest(BaseModel):
    m: float = Field(gt=0.0, description="Mass (kg)")
    k: float = Field(gt=0.0, description="Stiffness (N/m)")
    c: float = Field(ge=0.0, description="Damping coefficient (Ns/m)")
    x0: float = Field(0.0, description="Initial displacement (m)")
    v0: float = Field(0.0, description="Initial velocity (m/s)")
    t_start: float = Field(0.0, description="Start time (s)")
    t_end: float = Field(gt=0.0, description="End time (s)")
    n_points: int = Field(
        gt=2, description="Number of time points for simulation")
    force: ForceConfig


class SimulationResponse(BaseModel):
    t: list[float] = Field(description="Time points (s)")
    x: list[float] = Field(description="Displacement response (m)")
    v: list[float] = Field(description="Velocity response (m/s)")
    omega_n: float = Field(description="Natural frequency (rad/s)")
    zeta: float = Field(description="Damping ratio")
    peak_time: float = Field(description="Time to peak response (s)")
    overshoot: float = Field(description="absolute overshoot")
    settling_time: float = Field(description="Settling time (s)")
    applied_force: ForceConfig
