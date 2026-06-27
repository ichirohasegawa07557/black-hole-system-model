from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import imageio.v2 as imageio

from src.black_hole import BlackHole, default_black_hole


def setup_axes(ax, bh: BlackHole, limit: float = 25.0):
    horizon = plt.Circle((0, 0), bh.event_horizon_radius, color="black", zorder=5)
    shadow = plt.Circle((0, 0), bh.photon_sphere_radius, color="black", alpha=0.30, zorder=4)
    photon = plt.Circle((0, 0), bh.photon_sphere_radius, fill=False, color="orange", linestyle="--", linewidth=1.2, label="photon sphere")
    isco = plt.Circle((0, 0), bh.isco_radius, fill=False, color="gray", linestyle=":", linewidth=1.2, label="ISCO")
    ax.add_patch(shadow)
    ax.add_patch(horizon)
    ax.add_patch(photon)
    ax.add_patch(isco)
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("x / M")
    ax.set_ylabel("y / M")
    ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.5)


def save_black_hole_model(bh: BlackHole, output_path: str | Path):
    rng = np.random.default_rng(0)
    fig, ax = plt.subplots(figsize=(7, 7), facecolor="black")
    ax.set_facecolor("black")

    # Background stars.
    stars = rng.uniform(-25, 25, size=(160, 2))
    star_size = rng.uniform(2, 12, size=len(stars))
    ax.scatter(stars[:, 0], stars[:, 1], s=star_size, c="white", alpha=0.45, linewidths=0)

    # Accretion disk as tilted ellipses.
    for r, alpha, lw in [(12, 0.18, 8), (10, 0.28, 7), (8, 0.40, 6), (6.2, 0.55, 5)]:
        theta = np.linspace(0, 2*np.pi, 600)
        x = r * np.cos(theta)
        y = 0.35 * r * np.sin(theta)
        color = plt.cm.inferno(min(1.0, 1.2/r))
        ax.plot(x, y, color=color, alpha=alpha + 0.15, linewidth=lw, solid_capstyle="round")

    # Shadow, photon sphere, horizon.
    shadow = plt.Circle((0, 0), bh.photon_sphere_radius * 1.35, color="black", zorder=10)
    photon_glow = plt.Circle((0, 0), bh.photon_sphere_radius, fill=False, color="orange", linewidth=4, alpha=0.9, zorder=11)
    horizon = plt.Circle((0, 0), bh.event_horizon_radius, color="black", zorder=12)
    ax.add_patch(shadow)
    ax.add_patch(photon_glow)
    ax.add_patch(horizon)

    # Labels.
    ax.text(0, -bh.event_horizon_radius - 1.0, "event horizon", color="white", ha="center", fontsize=9)
    ax.text(0, bh.photon_sphere_radius + 0.8, "photon sphere", color="orange", ha="center", fontsize=9)
    ax.text(0, bh.isco_radius + 0.8, "ISCO", color="gray", ha="center", fontsize=9)

    isco = plt.Circle((0, 0), bh.isco_radius, fill=False, color="gray", linestyle=":", linewidth=1.2, zorder=11)
    ax.add_patch(isco)

    ax.set_xlim(-18, 18)
    ax.set_ylim(-18, 18)
    ax.set_aspect("equal")
    ax.set_title("Black hole model: horizon, photon sphere, ISCO", color="white")
    ax.tick_params(colors="white")
    for spine in ax.spines.values():
        spine.set_color("white")
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180, facecolor="black")
    plt.close(fig)


def save_potential_plot(bh: BlackHole, output_path: str | Path):
    r = np.linspace(bh.event_horizon_radius * 1.05, 30, 500)
    phi = bh.pseudo_potential(r)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(r, phi)
    ax.axvline(bh.event_horizon_radius, color="black", linestyle="--", label="event horizon")
    ax.axvline(bh.photon_sphere_radius, color="orange", linestyle="--", label="photon sphere")
    ax.axvline(bh.isco_radius, color="gray", linestyle=":", label="ISCO")
    ax.set_xlabel("radius / M")
    ax.set_ylabel("pseudo potential")
    ax.set_title("Paczynski-Wiita pseudo-relativistic potential")
    ax.grid(True, linestyle="--", linewidth=0.4)
    ax.legend()
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def save_orbit_path(df: pd.DataFrame, bh: BlackHole, output_path: str | Path, title: str = "Black-hole orbit", limit: float = 25.0):
    fig, ax = plt.subplots(figsize=(7, 7))
    setup_axes(ax, bh, limit=limit)
    ax.plot(df["x"], df["y"], linewidth=1.5, label=str(df["name"].iloc[0]))
    ax.scatter(df["x"].iloc[0], df["y"].iloc[0], marker="o", label="start")
    ax.scatter(df["x"].iloc[-1], df["y"].iloc[-1], marker="x", label="end")
    ax.set_title(title)
    ax.legend(loc="upper right")
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def save_orbit_timeseries(df: pd.DataFrame, bh: BlackHole, output_path: str | Path):
    fig, axes = plt.subplots(2, 1, figsize=(8, 7), sharex=True)
    axes[0].plot(df["time"], df["radius"])
    axes[0].axhline(bh.event_horizon_radius, color="black", linestyle="--", label="event horizon")
    axes[0].axhline(bh.isco_radius, color="gray", linestyle=":", label="ISCO")
    axes[0].set_ylabel("radius / M")
    axes[0].legend()
    axes[0].grid(True, linestyle="--", linewidth=0.4)

    axes[1].plot(df["time"], df["energy"], label="pseudo energy")
    axes[1].set_xlabel("time / M")
    axes[1].set_ylabel("energy")
    axes[1].grid(True, linestyle="--", linewidth=0.4)
    axes[1].legend()

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def save_orbit_gif(df: pd.DataFrame, bh: BlackHole, output_path: str | Path, limit: float = 25.0, every: int = 45):
    frames = []
    idxs = list(range(0, len(df), every))
    if idxs[-1] != len(df) - 1:
        idxs.append(len(df) - 1)
    for idx in idxs:
        fig, ax = plt.subplots(figsize=(6, 6))
        setup_axes(ax, bh, limit=limit)
        ax.plot(df["x"].iloc[:idx+1], df["y"].iloc[:idx+1], linewidth=1.4)
        ax.scatter([df["x"].iloc[idx]], [df["y"].iloc[idx]], s=40)
        ax.set_title(f"{df['name'].iloc[0]} | t={df['time'].iloc[idx]:.1f}")
        fig.tight_layout()
        fig.canvas.draw()
        img = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy()
        frames.append(img)
        plt.close(fig)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    imageio.mimsave(output_path, frames, duration=0.08)


def save_orbit_gallery(dfs: list[pd.DataFrame], bh: BlackHole, output_path: str | Path):
    fig, axes = plt.subplots(2, 2, figsize=(10, 10))
    axes = axes.ravel()
    for ax, df in zip(axes, dfs):
        limit = max(14.0, min(35.0, float(df["radius"].max()) * 1.1))
        setup_axes(ax, bh, limit=limit)
        ax.plot(df["x"], df["y"], linewidth=1.2)
        ax.set_title(str(df["name"].iloc[0]))
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def save_disk_frame(frame: pd.DataFrame, bh: BlackHole, output_path: str | Path, limit: float = 25.0):
    fig, ax = plt.subplots(figsize=(7, 7))
    setup_axes(ax, bh, limit=limit)
    sc = ax.scatter(frame["x"], frame["y"], c=frame["brightness"], s=8, cmap="inferno", alpha=0.85)
    ax.set_title("Accretion disk tracer particles")
    fig.colorbar(sc, ax=ax, label="brightness proxy")
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


def save_disk_gif(frames: list[pd.DataFrame], bh: BlackHole, output_path: str | Path, limit: float = 25.0, every: int = 5):
    imgs = []
    for frame in frames[::every]:
        fig, ax = plt.subplots(figsize=(6, 6))
        setup_axes(ax, bh, limit=limit)
        ax.scatter(frame["x"], frame["y"], c=frame["brightness"], s=7, cmap="inferno", alpha=0.85)
        ax.set_title(f"Accretion disk | frame {int(frame['frame'].iloc[0])}")
        fig.tight_layout()
        fig.canvas.draw()
        img = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].copy()
        imgs.append(img)
        plt.close(fig)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    imageio.mimsave(output_path, imgs, duration=0.07)
