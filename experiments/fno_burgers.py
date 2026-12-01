# /// script
# requires-python = ">=3.11"
# dependencies = ["torch", "numpy"]
# ///
"""FNO demo: what does it mean to learn a solution operator?

1D viscous Burgers u_t + (u^2/2)_x = nu u_xx on the periodic interval [0,1), nu = NU.
Operator to learn: G_T: u0 -> u(T, .) at a fixed final time T. Initial fields u0 are drawn from
the Gaussian random field used in the FNO paper, N(0, 625(-Laplacian + 25 I)^-2).
Reference: pseudo-spectral solver (N_FINE points, 2/3 dealiasing, integrating factor + RK4),
subsampled to the N = 128 model grid.

Model: FNO (4 Fourier layers, width 32, 16 modes). Baseline: a plain 1D CNN of similar size
(6 conv layers, kernel 9, width 48): same input, output, data, loss and optimiser, but each layer
only mixes nearby grid points. Both minimise the mean relative L2 error, which is also the metric.

Run: uv run experiments/fno_burgers.py   ->  data/demos/fno_burgers.json
"""
import json, math, time
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn

NU, T_FINAL = 0.01, 0.5
N_FINE, N = 1024, 128
N_TRAIN, N_TEST = 1000, 200
EPOCHS, BATCH = 300, 20
torch.manual_seed(0)
np.random.seed(0)


# ---------------- data ----------------
def grf(n, rng):
    k = np.fft.rfftfreq(N_FINE, d=1.0 / N_FINE)
    amp = 25.0 * (4 * np.pi**2 * k**2 + 25.0) ** -1  # sqrt(625)(4 pi^2 k^2 + 25)^-1
    amp[0] = 0.0
    c = (rng.standard_normal((n, len(k))) + 1j * rng.standard_normal((n, len(k)))) * amp
    return np.fft.irfft(c, n=N_FINE) * N_FINE / np.sqrt(2)


def solve(u0, T=T_FINAL, dt=2e-4):
    """Batched pseudo-spectral Burgers, integrating factor for diffusion, RK4 for advection."""
    u = torch.tensor(u0, dtype=torch.float64)
    k = torch.fft.rfftfreq(N_FINE, d=1.0 / N_FINE, dtype=torch.float64) * 2 * math.pi
    dealias = (torch.arange(len(k)) < N_FINE // 3).double()
    E, E2 = torch.exp(-NU * k**2 * dt), torch.exp(-NU * k**2 * dt / 2)

    def nl(vh):  # -(u^2/2)_x in Fourier space
        v = torch.fft.irfft(vh * dealias, n=N_FINE)
        return -0.5j * k * torch.fft.rfft(v * v)

    vh = torch.fft.rfft(u)
    for _ in range(int(round(T / dt))):
        a = nl(vh)
        b = nl(E2 * (vh + dt / 2 * a))
        c = nl(E2 * vh + dt / 2 * b)
        d = nl(E * vh + dt * E2 * c)
        vh = E * vh + dt / 6 * (E * a + 2 * E2 * (b + c) + d)
    return torch.fft.irfft(vh, n=N_FINE).numpy()


def sub(u):
    return u[..., :: N_FINE // N]


# ---------------- models ----------------
class SpectralConv(nn.Module):
    def __init__(self, w, modes):
        super().__init__()
        self.modes = modes
        self.R = nn.Parameter(torch.randn(w, w, modes, dtype=torch.cfloat) / (w * w))

    def forward(self, v):
        vh = torch.fft.rfft(v)
        out = torch.zeros(v.shape[0], v.shape[1], vh.shape[-1], dtype=torch.cfloat, device=v.device)
        out[..., : self.modes] = torch.einsum("bik,iok->bok", vh[..., : self.modes], self.R)
        return torch.fft.irfft(out, n=v.shape[-1])


class FNO(nn.Module):
    def __init__(self, w=32, modes=16, layers=4):
        super().__init__()
        self.P = nn.Conv1d(2, w, 1)  # input channels: u0(x), x
        self.K = nn.ModuleList(SpectralConv(w, modes) for _ in range(layers))
        self.W = nn.ModuleList(nn.Conv1d(w, w, 1) for _ in range(layers))
        self.Q = nn.Sequential(nn.Conv1d(w, 128, 1), nn.GELU(), nn.Conv1d(128, 1, 1))

    def forward(self, a):
        v = self.P(a)
        for i, (K, W) in enumerate(zip(self.K, self.W)):
            v = K(v) + W(v)
            if i < len(self.K) - 1:
                v = nn.functional.gelu(v)
        return self.Q(v)


class CNN(nn.Module):
    def __init__(self, w=48, k=9, layers=6):
        super().__init__()
        mods, c = [], 2
        for _ in range(layers):
            mods += [nn.Conv1d(c, w, k, padding=k // 2, padding_mode="circular"), nn.GELU()]
            c = w
        mods += [nn.Conv1d(w, 1, 1)]
        self.net = nn.Sequential(*mods)

    def forward(self, a):
        return self.net(a)


def rel_l2(pred, y):
    return (torch.linalg.norm(pred - y, dim=-1) / torch.linalg.norm(y, dim=-1)).squeeze(-1)


def inputs(u0):
    x = torch.linspace(0, 1, N + 1)[:-1].expand(u0.shape[0], N)
    return torch.stack([torch.tensor(u0, dtype=torch.float32), x], 1)


def train(model, Xtr, Ytr, Xte, Yte, name):
    torch.manual_seed(1)
    opt = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-4)
    steps_per_epoch = len(Xtr) // BATCH
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, total_steps=EPOCHS * steps_per_epoch)
    curve, step = [], 0
    for ep in range(EPOCHS):
        if ep % 5 == 0:
            with torch.no_grad():
                curve.append([step, float(rel_l2(model(Xte), Yte).mean()), float(rel_l2(model(Xtr[:200]), Ytr[:200]).mean())])
        perm = torch.randperm(len(Xtr))
        for i in range(steps_per_epoch):
            idx = perm[i * BATCH:(i + 1) * BATCH]
            opt.zero_grad()
            loss = rel_l2(model(Xtr[idx]), Ytr[idx]).mean()
            loss.backward()
            opt.step()
            sched.step()
            step += 1
        if ep % 50 == 0:
            print(f"  {name} epoch {ep:4d} test relL2 {curve[-1][1]:.4f}", flush=True)
    with torch.no_grad():
        e = rel_l2(model(Xte), Yte)
        curve.append([step, float(e.mean()), float(rel_l2(model(Xtr[:200]), Ytr[:200]).mean())])
    return e, curve


if __name__ == "__main__":
    t0 = time.time()
    rng = np.random.default_rng(0)
    u0 = grf(N_TRAIN + N_TEST, rng)
    # two hand-made shapes outside the training distribution (shown, never trained on)
    xf = np.arange(N_FINE) / N_FINE
    ood = np.stack([0.8 * np.sin(2 * np.pi * xf), 1.2 * np.exp(-0.5 * ((xf - 0.4) / 0.08) ** 2) - 1.2 * 0.08 * np.sqrt(2 * np.pi)])
    uT = solve(np.concatenate([u0, ood]))
    print(f"solver done ({time.time() - t0:.0f}s); |u0| max {np.abs(u0).max():.2f}, |uT| max {np.abs(uT).max():.2f}")
    a, y = sub(np.concatenate([u0, ood])), sub(uT)
    X, Y = inputs(a), torch.tensor(y, dtype=torch.float32)[:, None]
    Xtr, Ytr = X[:N_TRAIN], Y[:N_TRAIN]
    Xte, Yte = X[N_TRAIN:N_TRAIN + N_TEST], Y[N_TRAIN:N_TRAIN + N_TEST]
    Xood, Yood = X[N_TRAIN + N_TEST:], Y[N_TRAIN + N_TEST:]

    fno, cnn = FNO(), CNN()
    nparam = lambda m: sum(p.numel() * (2 if p.is_complex() else 1) for p in m.parameters())
    print("params: FNO", nparam(fno), "CNN", nparam(cnn))
    e_fno, c_fno = train(fno, Xtr, Ytr, Xte, Yte, "fno")
    e_cnn, c_cnn = train(cnn, Xtr, Ytr, Xte, Yte, "cnn")
    print(f"test rel L2: FNO {e_fno.mean():.4f}  CNN {e_cnn.mean():.4f}  ({time.time() - t0:.0f}s)")

    # held-out examples for the slide: test cases at the 10/30/50/70/90th FNO-error percentile + 2 OOD shapes
    order = torch.argsort(e_fno).tolist()
    pick = [order[int(q * (N_TEST - 1))] for q in (0.1, 0.3, 0.5, 0.7, 0.9)]
    with torch.no_grad():
        Xs = torch.cat([Xte[pick], Xood]); Ys = torch.cat([Yte[pick], Yood])
        pf, pc = fno(Xs), cnn(Xs)
        ef, ec = rel_l2(pf, Ys), rel_l2(pc, Ys)
    r = lambda v: np.round(np.asarray(v), 4).tolist()
    labels = [f"test #{i + 1}" for i in range(5)] + ["sine (outside training set)", "single bump (outside training set)"]
    cases = [{"label": labels[i], "ood": i >= 5, "u0": r(Xs[i, 0]), "ref": r(Ys[i, 0]), "fno": r(pf[i, 0]), "cnn": r(pc[i, 0]),
              "err_fno": round(float(ef[i]), 4), "err_cnn": round(float(ec[i]), 4)} for i in range(len(labels))]
    out = {
        "about": "FNO vs CNN on 1D viscous Burgers, map u0 -> u(T); generated by experiments/fno_burgers.py",
        "nu": NU, "T": T_FINAL, "n": N, "n_train": N_TRAIN, "n_test": N_TEST, "epochs": EPOCHS,
        "params": {"fno": nparam(fno), "cnn": nparam(cnn)},
        "test_err": {"fno": round(float(e_fno.mean()), 4), "cnn": round(float(e_cnn.mean()), 4),
                     "fno_med": round(float(e_fno.median()), 4), "cnn_med": round(float(e_cnn.median()), 4)},
        "cases": cases,
        "curve": {"fno": r(c_fno), "cnn": r(c_cnn)},
    }
    p = Path(__file__).resolve().parent.parent / "data/demos/fno_burgers.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, separators=(",", ":")))
    print("wrote", p, f"{p.stat().st_size / 1e3:.0f} kB")
