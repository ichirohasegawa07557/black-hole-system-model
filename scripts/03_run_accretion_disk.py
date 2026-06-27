import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))


from pathlib import Path
import pandas as pd
from src.black_hole import BlackHole, default_black_hole
from src.disk import DiskConfig, simulate_disk
from src.visualize import save_disk_frame, save_disk_gif

def load_bh():
    cfg = Path("config/black_hole_config.json")
    return BlackHole.from_json(cfg) if cfg.exists() else default_black_hole()

def main():
    results = Path("results")
    results.mkdir(exist_ok=True)
    bh = load_bh()
    frames = simulate_disk(bh, DiskConfig(n_particles=90, frames=70))
    pd.concat(frames).to_csv(results / "accretion_disk_particles.csv", index=False)
    save_disk_frame(frames[-1], bh, results / "accretion_disk_final.png")
    save_disk_gif(frames, bh, results / "accretion_disk.gif")
    print("Saved accretion disk animation based on the created black hole.")

if __name__ == "__main__":
    main()
