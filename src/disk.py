from __future__ import annotations

from dataclasses import dataclass
import numpy as np
import pandas as pd

from src.black_hole import BlackHole, default_black_hole


@dataclass
class DiskConfig:
    n_particles: int = 90
    frames: int = 70
    dt: float = 0.35
    outer_radius: float = 22.0
    seed: int = 42


def initialize_disk(bh: BlackHole, config: DiskConfig):
    rng = np.random.default_rng(config.seed)
    u = rng.random(config.n_particles)
    inner = bh.isco_radius * 1.02
    radii = inner + (config.outer_radius - inner) * (u ** 1.8)
    theta = rng.uniform(0, 2 * np.pi, size=config.n_particles)
    brightness = 1.0 / np.sqrt(radii)
    return radii, theta, brightness


def simulate_disk(bh: BlackHole | None = None, config: DiskConfig | None = None):
    bh = bh or default_black_hole()
    config = config or DiskConfig()
    radii, theta, brightness = initialize_disk(bh, config)
    frames = []

    for frame in range(config.frames):
        omega = np.sqrt(bh.G * bh.mass / (radii ** 3))
        theta = theta + config.dt * omega * (1.0 + 0.15 * np.exp(-(radii - bh.isco_radius)))
        x = radii * np.cos(theta)
        y = radii * np.sin(theta)
        frames.append(pd.DataFrame({
            "frame": frame,
            "particle": np.arange(config.n_particles),
            "radius": radii,
            "theta": theta,
            "x": x,
            "y": y,
            "brightness": brightness,
        }))
    return frames
