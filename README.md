# Black Hole System Model Lab

This project first creates a **black hole model itself**, then builds orbit and accretion-disk animations based on that model.

The project is GitHub-ready and includes Python simulations, a C numerical integrator, visual assets, CSV outputs, GIF animations, Streamlit viewer, and tests.

## Core idea

The previous project started from orbits.  
This version starts from the object:

```text
BlackHole model
→ event horizon
→ photon sphere
→ ISCO
→ pseudo-relativistic potential
→ orbit simulation
→ accretion disk animation
→ C integrator output
```

## What is implemented

### 1. Black hole itself

`src/black_hole.py` defines a Schwarzschild-style black hole model in geometric units:

```text
G = M = c = 1
event horizon radius = 2M
photon sphere radius = 3M
ISCO radius = 6M
```

The first script creates:

```text
results/black_hole_model.png
results/black_hole_potential.png
results/black_hole_parameters.csv
config/black_hole_config.json
```

### 2. Orbit simulation based on that black hole

The orbit simulator reads the same model assumptions and integrates test-particle motion using a Paczynski-Wiita pseudo-relativistic potential:

```text
Phi(r) = -GM / (r - r_s)
```

This creates precessing, near-ISCO, plunging, and scattering-like paths.

### 3. Accretion disk animation

Tracer particles orbit between the ISCO and an outer disk radius. The animation uses the same black hole model, event horizon, photon-sphere guide, and ISCO.

### 4. C numerical integrator

A standalone C integrator is included in `c/`.

## Project structure

```text
black-hole-system-model-lab/
├── README.md
├── requirements.txt
├── app.py
├── config/
├── src/
│   ├── black_hole.py
│   ├── orbits.py
│   ├── disk.py
│   └── visualize.py
├── scripts/
│   ├── 01_create_black_hole.py
│   ├── 02_run_orbits.py
│   ├── 03_run_accretion_disk.py
│   ├── 04_plot_c_output.py
│   └── run_all.py
├── c/
│   ├── black_hole_orbit.c
│   └── Makefile
├── tests/
└── results/
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Run tests

```bash
python -m pytest -q
```

Expected result:

```text
9 passed
```

## Run all Python simulations

```bash
python scripts/run_all.py
```

## Run step by step

### Step 1: create the black hole itself

```bash
python scripts/01_create_black_hole.py
```

### Step 2: create orbits based on that black hole

```bash
python scripts/02_run_orbits.py
```

### Step 3: create accretion disk animation

```bash
python scripts/03_run_accretion_disk.py
```

### Step 4: run C integrator

```bash
cd c
make
./black_hole_orbit ../results/c_orbit.csv
cd ..
python scripts/04_plot_c_output.py
```

## Streamlit viewer

```bash
streamlit run app.py
```

## Generated outputs

```text
results/black_hole_model.png
results/black_hole_potential.png
results/black_hole_parameters.csv

results/orbit_gallery.png
results/single_orbit.gif
results/orbit_summary.csv

results/accretion_disk.gif
results/accretion_disk_final.png

results/c_orbit.csv
results/c_orbit_path.png
```

## Scientific note

This is an educational visualization project, not a full general-relativistic ray tracer.

It uses a Schwarzschild-style black hole model and a pseudo-relativistic potential that captures important qualitative features such as a horizon, photon sphere, ISCO, precessing orbits, and plunging trajectories.

## Suggested GitHub repository name

```text
black-hole-system-model-lab
```

## Suggested description

```text
A black-hole-first simulation project with Python/C orbit integration and accretion-disk animations.
```
