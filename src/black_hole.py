from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import json
import numpy as np
import pandas as pd


@dataclass
class BlackHole:
    """Schwarzschild-style black hole in geometric units."""
    mass: float = 1.0
    G: float = 1.0
    c: float = 1.0
    name: str = "Schwarzschild_M1"

    @property
    def gravitational_radius(self) -> float:
        return self.G * self.mass / self.c**2

    @property
    def event_horizon_radius(self) -> float:
        return 2.0 * self.gravitational_radius

    @property
    def photon_sphere_radius(self) -> float:
        return 3.0 * self.gravitational_radius

    @property
    def isco_radius(self) -> float:
        return 6.0 * self.gravitational_radius

    def pseudo_potential(self, radius: np.ndarray | float) -> np.ndarray | float:
        """Paczynski-Wiita potential: Phi = -GM/(r-rs)."""
        r = np.asarray(radius)
        rs = self.event_horizon_radius
        return -self.G * self.mass / np.maximum(r - rs, 1e-9)

    def acceleration(self, position: np.ndarray) -> np.ndarray:
        r = float(np.linalg.norm(position))
        if r <= self.event_horizon_radius * 1.001:
            return np.zeros(2)
        direction = -position / (r + 1e-12)
        magnitude = self.G * self.mass / ((r - self.event_horizon_radius) ** 2)
        return magnitude * direction

    def circular_velocity(self, radius: float) -> float:
        return float(np.sqrt(self.G * self.mass * radius / ((radius - self.event_horizon_radius) ** 2)))

    def parameter_table(self) -> pd.DataFrame:
        rows = [
            ("name", self.name),
            ("mass", self.mass),
            ("G", self.G),
            ("c", self.c),
            ("gravitational_radius", self.gravitational_radius),
            ("event_horizon_radius", self.event_horizon_radius),
            ("photon_sphere_radius", self.photon_sphere_radius),
            ("isco_radius", self.isco_radius),
        ]
        return pd.DataFrame(rows, columns=["parameter", "value"])

    def to_json(self, path: str | Path) -> None:
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        data = asdict(self)
        data.update({
            "gravitational_radius": self.gravitational_radius,
            "event_horizon_radius": self.event_horizon_radius,
            "photon_sphere_radius": self.photon_sphere_radius,
            "isco_radius": self.isco_radius,
        })
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    @staticmethod
    def from_json(path: str | Path) -> "BlackHole":
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return BlackHole(
            mass=float(data.get("mass", 1.0)),
            G=float(data.get("G", 1.0)),
            c=float(data.get("c", 1.0)),
            name=str(data.get("name", "Schwarzschild_M1")),
        )


def default_black_hole() -> BlackHole:
    return BlackHole()
