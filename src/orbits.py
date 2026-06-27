from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import pandas as pd

from src.black_hole import BlackHole, default_black_hole


@dataclass
class OrbitInitialCondition:
    x: float = 11.0
    y: float = 0.0
    vx: float = 0.0
    vy: float = 0.31
    name: str = "bound_precessing"


@dataclass
class OrbitConfig:
    dt: float = 0.015
    steps: int = 2600
    escape_radius: float = 80.0


def pseudo_energy(bh: BlackHole, pos: np.ndarray, vel: np.ndarray) -> float:
    kinetic = 0.5 * float(np.dot(vel, vel))
    r = float(np.linalg.norm(pos))
    potential = float(bh.pseudo_potential(r))
    return kinetic + potential


def angular_momentum(pos: np.ndarray, vel: np.ndarray) -> float:
    return float(pos[0] * vel[1] - pos[1] * vel[0])


def simulate_orbit(
    ic: OrbitInitialCondition,
    bh: BlackHole | None = None,
    config: OrbitConfig | None = None,
) -> pd.DataFrame:
    bh = bh or default_black_hole()
    config = config or OrbitConfig()
    pos = np.array([ic.x, ic.y], dtype=float)
    vel = np.array([ic.vx, ic.vy], dtype=float)
    rows = []
    status = "running"

    for step in range(config.steps):
        r = float(np.linalg.norm(pos))
        if r <= bh.event_horizon_radius * 1.02:
            status = "plunged"
        elif r > config.escape_radius:
            status = "escaped"

        rows.append({
            "step": step,
            "time": step * config.dt,
            "x": pos[0],
            "y": pos[1],
            "vx": vel[0],
            "vy": vel[1],
            "radius": r,
            "energy": pseudo_energy(bh, pos, vel),
            "angular_momentum": angular_momentum(pos, vel),
            "status": status,
            "name": ic.name,
        })

        if status != "running":
            break

        a0 = bh.acceleration(pos)
        vel_half = vel + 0.5 * config.dt * a0
        pos_new = pos + config.dt * vel_half
        a1 = bh.acceleration(pos_new)
        vel_new = vel_half + 0.5 * config.dt * a1
        pos, vel = pos_new, vel_new

    return pd.DataFrame(rows)


def default_orbits() -> list[OrbitInitialCondition]:
    return [
        OrbitInitialCondition(x=11.0, y=0.0, vx=0.0, vy=0.31, name="bound_precessing"),
        OrbitInitialCondition(x=7.2, y=0.0, vx=0.0, vy=0.40, name="near_isco"),
        OrbitInitialCondition(x=5.0, y=0.0, vx=0.0, vy=0.32, name="plunging"),
        OrbitInitialCondition(x=18.0, y=-12.0, vx=-0.16, vy=0.22, name="scattering_like"),
    ]


def classify_orbit(df: pd.DataFrame) -> str:
    status = str(df["status"].iloc[-1])
    if status in {"plunged", "escaped"}:
        return status
    if float(df["radius"].std()) < 0.05:
        return "near_circular_bound"
    return "bound_precessing"


def orbit_summary(df: pd.DataFrame) -> dict:
    return {
        "name": str(df["name"].iloc[0]),
        "classification": classify_orbit(df),
        "steps": int(len(df)),
        "mean_radius": float(df["radius"].mean()),
        "min_radius": float(df["radius"].min()),
        "max_radius": float(df["radius"].max()),
        "mean_energy": float(df["energy"].mean()),
        "energy_std": float(df["energy"].std()),
        "mean_angular_momentum": float(df["angular_momentum"].mean()),
    }
