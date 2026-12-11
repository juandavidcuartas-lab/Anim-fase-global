# Gauge phase animation

A short animation that shows **why a local U(1) symmetry requires a gauge field**.

It was made for the Classical Mechanics *Action Principle Symposium* (Universidad del Valle, 2026), in the talk *From Noether's theorem to quarks*.

<p align="center"><img src="docs/local_phase.png" width="640" alt="Local phase: neighbouring differences change"></p>

## What it shows

A row of arrows, each one the phase of a complex field ψ at one point. Below, a bar chart of the difference between neighbouring phases (the discrete analogue of ∂ψ).

1. **Global symmetry** (ψ → e^{iα}ψ, same α everywhere): every arrow rotates together and the differences do not change, so the Lagrangian is invariant.
2. **Local symmetry** (ψ → e^{iα(x)}ψ): every point rotates by a different angle and the differences change. This is the extra ∂_μα term that breaks the invariance (bars turn red).
3. **With a gauge field** (D_μ = ∂_μ + iqA_μ): the gold segments are the correction that A_μ adds between neighbours. The covariant difference stays fixed again (bars turn green).

| Global | Local | With A<sub>μ</sub> |
|---|---|---|
| ![](docs/global_phase.png) | ![](docs/local_phase.png) | ![](docs/with_gauge_field.png) |

The rendered video is in [`media/fase_global_vs_local.mp4`](media/fase_global_vs_local.mp4) (21 s, 1280×720, no sound).

> **Note.** This is a pedagogical cartoon, not a simulation of a field theory. The gold segments show the *size* of the correction, not its direction. The on-screen text is in Spanish.

## Run it

Requires Python 3, `numpy`, `matplotlib` and `ffmpeg` (matplotlib uses it to write the MP4).

```bash
pip install -r requirements.txt
python gauge_phase_animation.py
```

It writes `fase_global_vs_local.mp4` and three sample frames (`f_A.png`, `f_B.png`, `f_C.png`) in the current folder.

## Tweaking

At the top of the script: `N` (number of points), `T_A`, `T_B`, `T_C` (duration of each stage, in seconds), and the colour constants.

## Author

Juan David Cuartas Sánchez — Physics, Universidad del Valle (Cali, Colombia).
License: MIT.
