# Trained demo (Part 1)

One small model is trained for real; its result is saved as JSON in `data/demos/` and imported by the slide component, so the deck works offline.

| Slide | Component | Experiment | Result file |
|---|---|---|---|
| 17 · PINN Limitations · Single-Instance Learning | `components/OperatorRows.vue` | `pinn_heat.py` | `data/demos/pinn_heat.json` |

## Reproduce

The script declares its dependencies inline (PEP 723); [uv](https://docs.astral.sh/uv/) installs them. Run from the project root (CPU, about 2 minutes):

```sh
uv run --python 3.12 experiments/pinn_heat.py
```

## Setup and result

Periodic heat equation u_t = α u_xx on [0, 2π), α = 1, observed at T = 0.2. For each of two initial temperature profiles a fresh tanh MLP (t, sin x, cos x) → u is trained on MSE_u (initial condition, 128 points) + MSE_f (residual at 2,000 random collocation points per step), 8,000 Adam steps. Relative L² error at T against the exact Fourier-series solution: 1.7·10⁻⁴ (a₁) and 6.9·10⁻⁴ (a₂). The point of the slide: the trained network maps (t, x) → u, so a new initial condition needs a new training run.

The earlier Part II demos (Burgers PINN/FNO, membrane-wave MeshGraphNet) were removed with the old Part 1 slides; they remain in git history before this change.
