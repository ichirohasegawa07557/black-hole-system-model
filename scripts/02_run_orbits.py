import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))


from pathlib import Path
import pandas as pd
from src.black_hole import BlackHole, default_black_hole
from src.orbits import OrbitConfig, default_orbits, simulate_orbit, orbit_summary
from src.visualize import save_orbit_gallery, save_orbit_gif, save_orbit_path, save_orbit_timeseries

def load_bh():
    cfg = Path("config/black_hole_config.json")
    return BlackHole.from_json(cfg) if cfg.exists() else default_black_hole()

def main():
    results = Path("results")
    results.mkdir(exist_ok=True)
    bh = load_bh()

    dfs, summaries = [], []
    for ic in default_orbits():
        df = simulate_orbit(ic, bh, OrbitConfig(steps=2600))
        df.to_csv(results / f"{ic.name}.csv", index=False)
        dfs.append(df)
        summaries.append(orbit_summary(df))

    pd.DataFrame(summaries).to_csv(results / "orbit_summary.csv", index=False)
    save_orbit_gallery(dfs, bh, results / "orbit_gallery.png")

    single = dfs[0]
    single.to_csv(results / "single_orbit.csv", index=False)
    save_orbit_path(single, bh, results / "single_orbit_path.png", title="Orbit based on the created black hole")
    save_orbit_timeseries(single, bh, results / "single_orbit_timeseries.png")
    save_orbit_gif(single, bh, results / "single_orbit.gif")
    print(pd.DataFrame(summaries))

if __name__ == "__main__":
    main()
