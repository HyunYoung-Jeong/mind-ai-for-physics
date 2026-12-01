# Trained demos (Part II)

Three small models trained for real. Their results are saved as JSON in `data/demos/` and imported by the slide components, so the deck works offline: no Python or training happens during the talk.

| Slide | Component | Experiment | Result file |
|---|---|---|---|
| 15 · What does the residual add between observations? | `components/PinnBurgersDemo.vue` | `pinn_burgers.py` | `data/demos/pinn_burgers.json` |
| 25 · Can one trained network answer a new initial condition? | `components/FnoBurgersDemo.vue` | `fno_burgers.py` | `data/demos/fno_burgers.json` |
| 27 · How do local updates become a trajectory? | `components/MgnWaveDemo.vue` | `mgn_wave.py` | `data/demos/mgn_wave.json` |

## Reproduce

Each script declares its dependencies inline (PEP 723), and [uv](https://docs.astral.sh/uv/) installs them into a cached environment. Run from the project root (CPU only, Apple M5 Pro timings):

```sh
uv run --python 3.12 experiments/fno_burgers.py   # ~32 min (1200 solver runs + 2 × 15k steps)
uv run --python 3.12 experiments/pinn_burgers.py  # ~6 min; run after fno_burgers (it reads its JSON for a cross-reference)
uv run --python 3.12 experiments/mgn_wave.py      # ~17 min (TRAIN_STEPS=20 for a smoke test)
npm run build                                     # or: npm run dev
```

All seeds are fixed, but PyTorch on another machine may differ in the last digits.

## Baselines and what the results show

| Demo | Baseline (one sentence) | Shared metric | What the results actually show |
|---|---|---|---|
| **PINN**: viscous Burgers, the same problem and initial field as the FNO demo's test 3; as in Raissi et al., data = initial condition only (u₀ at 128 points), periodic BC built into the input | The same tanh MLP (same seed, same IC data) trained on MSE_u alone, without the residual MSE_f. | Relative L² error against the spectral reference on a 51 × 128 (t, x) grid | Everything after t = 0 comes from the residual: the PINN steepens the front like the reference (max slope 14 → 75 at t = 0.25) and is right at T = 0.5 to rel. L² 0.0009; the data-only model fits u₀ and then essentially freezes it (slope stays 14), off by 1.7 at T because it keeps the initial amplitude while the true field decays. |
| **FNO**: viscous Burgers, ν = 0.01, map u₀ ↦ u(T = 0.5) | A plain 1D CNN of similar size (105k vs 140k parameters) with the same input, output, data, loss and optimizer, whose layers only mix nearby grid points. | Mean relative L² error on 200 held-out test fields (also the training loss for both) | The FNO predicts held-out fields almost exactly (test rel. L² 0.0026), including the sharp front and two shapes outside the training distribution (0.0007 and 0.0016); the CNN reaches only 0.17 on the test set and 0.13 even on its training data, so it underfits rather than memorizes. |
| **MeshGraphNet**: membrane wave around a rigid cylinder, 847-node mesh, 100-step rollout | The same encoder/decoder MLPs with no message passing, so each node sees only its own state; same data, same one-step loss. | RMSE against the finite-element reference over interior nodes, one step from the true state and along the rollout | One step looks identical for both (4.0e-4 vs 4.0e-3 RMSE); after 100 self-fed steps MeshGraphNet still tracks the reflected wave pattern (RMSE 0.024, about ⅓ of the wave's RMS of 0.062), while the node-only model never propagates the pulse and its error equals the wave's own size (0.066). |

## Design notes

- The x-axis of every learning curve is the **training step**. Physical time is labelled separately: `t ∈ [0, T]` for the PINN, `T = 0.5` only for the FNO (no time slider, since the model predicts nothing in between), and rollout step `n` with `t = t₀ + n·0.02` for MeshGraphNet.
- Each slide follows the deck's click-state contract: clicks drive deterministic presets. The sliders, chips and ▶ are live extras that reset on the next click, and they hand keyboard focus back to Slidev after use.
- MeshGraphNet replaces CylinderFlow with a smaller system that keeps the cylinder geometry, so it trains locally in minutes. Training adds input noise as in Pfaff et al. (σ = 3·10⁻⁴), with the target corrected so the model learns to undo it. An earlier run with σ = 3·10⁻³ swamped the acceleration signal and plateaued 3.5× higher.
- The PINN and FNO demos share one problem (ν = 0.01, periodic, T = 0.5) and one initial field (GRF sample 1171, the FNO's held-out test 3). `pinn_burgers.py` imports the FNO script's field generator and solver, so the references are identical (max difference 3·10⁻⁸). The FNO slide shows the callback: on this one field the PINN is more accurate at T (rel. L² 0.0009 vs the FNO's 0.0021), but it trained 30k steps for that field alone and must retrain for a new u₀, while the FNO answers any u₀ in one forward pass.
