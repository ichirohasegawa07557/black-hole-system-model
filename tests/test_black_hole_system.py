import numpy as np
from src.black_hole import BlackHole, default_black_hole
from src.orbits import OrbitInitialCondition, OrbitConfig, simulate_orbit, classify_orbit, orbit_summary
from src.disk import DiskConfig, simulate_disk

def test_black_hole_radii():
    bh = default_black_hole()
    assert bh.event_horizon_radius == 2.0
    assert bh.photon_sphere_radius == 3.0
    assert bh.isco_radius == 6.0

def test_black_hole_potential_negative():
    bh = BlackHole()
    assert bh.pseudo_potential(10.0) < 0

def test_circular_velocity_positive():
    bh = BlackHole()
    assert bh.circular_velocity(10.0) > 0

def test_acceleration_shape():
    bh = BlackHole()
    a = bh.acceleration(np.array([10.0, 0.0]))
    assert a.shape == (2,)

def test_orbit_runs():
    df = simulate_orbit(OrbitInitialCondition(), default_black_hole(), OrbitConfig(steps=100))
    assert len(df) > 10
    assert np.isfinite(df["radius"]).all()

def test_orbit_summary():
    df = simulate_orbit(OrbitInitialCondition(), default_black_hole(), OrbitConfig(steps=100))
    assert "classification" in orbit_summary(df)
    assert isinstance(classify_orbit(df), str)

def test_disk_runs():
    frames = simulate_disk(default_black_hole(), DiskConfig(n_particles=10, frames=5))
    assert len(frames) == 5
    assert len(frames[0]) == 10

def test_parameter_table():
    bh = default_black_hole()
    table = bh.parameter_table()
    assert "event_horizon_radius" in table["parameter"].values

def test_json_roundtrip(tmp_path):
    bh = default_black_hole()
    path = tmp_path / "bh.json"
    bh.to_json(path)
    loaded = BlackHole.from_json(path)
    assert loaded.event_horizon_radius == bh.event_horizon_radius
