# Trained demos (Part II)

Three small models trained for real. Their results are saved as JSON in `data/demos/` and imported by the slide components, so the deck works offline: no Python or training happens during the talk.

| Slide | Component | Experiment | Result file |
|---|---|---|---|
| 15 · What does the residual add between observations? | `components/PinnStringDemo.vue` | `pinn_string.py` | `data/demos/pinn_string.json` |
| 25 · Can one trained network answer a new initial condition? | `components/FnoBurgersDemo.vue` | `fno_burgers.py` | `data/demos/fno_burgers.json` |
| 27 · How do local updates become a trajectory? | `components/MgnWaveDemo.vue` | `mgn_wave.py` | `data/demos/mgn_wave.json` |

## Reproduce

Each script declares its dependencies inline (PEP 723), and [uv](https://docs.astral.sh/uv/) installs them into a cached environment. Run from the project root (CPU only, Apple M5 Pro timings):

```sh
uv run --python 3.12 experiments/pinn_string.py   # ~4 min
uv run --python 3.12 experiments/fno_burgers.py   # ~32 min (1200 solver runs + 2 × 15k steps)
uv run --python 3.12 experiments/mgn_wave.py      # ~17 min (TRAIN_STEPS=20 for a smoke test)
npm run build                                     # or: npm run dev
```

All seeds are fixed, but PyTorch on another machine may differ in the last digits.

## Baselines and what the results show

| Demo | Baseline (one sentence) | Shared metric | What the results actually show |
|---|---|---|---|
| **PINN**: string u_tt = u_xx, released from rest, observed only for t ≤ 0.2 | The same tanh MLP (same seed, same observations) trained on the data loss MSE_u alone, without the residual MSE_f. | Relative L² error against the exact solution on a 101 × 101 (t, x) grid | With the residual, the string goes flat at t = 0.5 and swings through to the other side (rel. L² 0.075); the data-only model fits the observations to 10⁻⁶ but stays bowed upward and never crosses (rel. L² 0.79, 0.98 for t > 0.2). |
| **FNO**: viscous Burgers, ν = 0.01, map u₀ ↦ u(T = 0.5) | A plain 1D CNN of similar size (105k vs 140k parameters) with the same input, output, data, loss and optimizer, whose layers only mix nearby grid points. | Mean relative L² error on 200 held-out test fields (also the training loss for both) | The FNO predicts held-out fields almost exactly (test rel. L² 0.0026), including the sharp front and two shapes outside the training distribution (0.0007 and 0.0016); the CNN reaches only 0.17 on the test set and 0.13 even on its training data, so it underfits rather than memorizes. |
| **MeshGraphNet**: membrane wave around a rigid cylinder, 847-node mesh, 100-step rollout | The same encoder/decoder MLPs with no message passing, so each node sees only its own state; same data, same one-step loss. | RMSE against the finite-element reference over interior nodes, one step from the true state and along the rollout | One step looks identical for both (4.0e-4 vs 4.0e-3 RMSE); after 100 self-fed steps MeshGraphNet still tracks the reflected wave pattern (RMSE 0.024, about ⅓ of the wave's RMS of 0.062), while the node-only model never propagates the pulse and its error equals the wave's own size (0.066). |

## Design notes

- The x-axis of every learning curve is the **training step**. Physical time is labelled separately: `t` for the PINN, `T = 0.5` only for the FNO (no time slider, since the model predicts nothing in between), and rollout step `n` with `t = t₀ + n·0.02` for MeshGraphNet.
- Each slide follows the deck's click-state contract: clicks drive deterministic presets. The sliders, chips and ▶ are live extras that reset on the next click, and they hand keyboard focus back to Slidev after use.
- MeshGraphNet replaces CylinderFlow with a smaller system that keeps the cylinder geometry, so it trains locally in minutes. Training adds input noise as in Pfaff et al. (σ = 3·10⁻⁴), with the target corrected so the model learns to undo it. An earlier run with σ = 3·10⁻³ swamped the acceleration signal and plateaued 3.5× higher.
