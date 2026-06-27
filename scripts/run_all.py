import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))


import subprocess
import sys

def run(cmd):
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)

def main():
    py = sys.executable
    run([py, "scripts/01_create_black_hole.py"])
    run([py, "scripts/02_run_orbits.py"])
    run([py, "scripts/03_run_accretion_disk.py"])
    print("Done. Results saved in results/.")

if __name__ == "__main__":
    main()
