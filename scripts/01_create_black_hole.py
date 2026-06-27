import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))


from pathlib import Path
from src.black_hole import default_black_hole
from src.visualize import save_black_hole_model, save_potential_plot

def main():
    results = Path("results")
    config = Path("config")
    results.mkdir(exist_ok=True)
    config.mkdir(exist_ok=True)

    bh = default_black_hole()
    bh.parameter_table().to_csv(results / "black_hole_parameters.csv", index=False)
    bh.to_json(config / "black_hole_config.json")
    save_black_hole_model(bh, results / "black_hole_model.png")
    save_potential_plot(bh, results / "black_hole_potential.png")
    print("Created black hole model and configuration.")

if __name__ == "__main__":
    main()
