import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))


from pathlib import Path
import pandas as pd
from src.black_hole import BlackHole, default_black_hole
from src.visualize import save_orbit_path, save_orbit_timeseries

def load_bh():
    cfg = Path("config/black_hole_config.json")
    return BlackHole.from_json(cfg) if cfg.exists() else default_black_hole()

def main():
    results = Path("results")
    csv_path = results / "c_orbit.csv"
    if not csv_path.exists():
        raise FileNotFoundError("Run: cd c && make && ./black_hole_orbit ../results/c_orbit.csv")
    bh = load_bh()
    df = pd.read_csv(csv_path)
    df["name"] = "c_integrator_orbit"
    save_orbit_path(df, bh, results / "c_orbit_path.png", title="C integrator orbit based on black hole model")
    save_orbit_timeseries(df, bh, results / "c_orbit_timeseries.png")
    print("Saved C integrator plots.")

if __name__ == "__main__":
    main()
