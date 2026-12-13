# /// script
# requires-python = ">=3.11"
# dependencies = ["torch", "numpy"]
# ///
"""PINN single-instance demo (Part 1, slide 17): one PINN per initial condition.

Periodic heat equation u_t = alpha u_xx, x in [0, 2pi), alpha = 1, observed at T = 0.2.
Two initial temperature profiles a_1, a_2. For each, a fresh tanh MLP (t, sin x, cos x) -> u
is trained on MSE_u (initial condition) + MSE_f (residual); periodicity is built into the input.
Reference: exact Fourier-series solution. Metric: relative L2 error at t = T.

Run: uv run --python 3.12 experiments/pinn_heat.py  ->  data/demos/pinn_heat.json
"""
import json, math, os
from pathlib import Path
import numpy as np
import torch

ALPHA, T = 1.0, 0.2
STEPS = int(os.environ.get("STEPS", 8000))
NX = 128
torch.manual_seed(0)
torch.set_default_dtype(torch.float64)

def a1(x): return np.exp(2.0 * (np.cos(x - 2.2) - 1.0))                                   # one hot spot
def a2(x): return 0.9 * np.exp(4.0 * (np.cos(x - 1.3) - 1.0)) + 0.6 * np.exp(6.0 * (np.cos(x - 4.4) - 1.0))  # two hot spots

def exact(a, t, x, K=64):
    """Fourier-series solution: each mode k decays as exp(-alpha k^2 t)."""
    xs = np.linspace(0, 2 * np.pi, 1024, endpoint=False)
    c = np.fft.rfft(a(xs)) / len(xs)
    k = np.arange(len(c))[:K]
    c = c[:K] * np.exp(-ALPHA * k ** 2 * t)
    u = c[0].real + 2 * (c[1:, None] * np.exp(1j * k[1:, None] * x[None, :])).real.sum(0)
    return u

def train(a, seed):
    torch.manual_seed(seed)
    net = torch.nn.Sequential(torch.nn.Linear(3, 48), torch.nn.Tanh(), torch.nn.Linear(48, 48), torch.nn.Tanh(),
                              torch.nn.Linear(48, 48), torch.nn.Tanh(), torch.nn.Linear(48, 1))
    f = lambda t, x: net(torch.cat([t / T, torch.sin(x), torch.cos(x)], 1))
    x0 = torch.linspace(0, 2 * math.pi, NX + 1)[:-1, None]
    u0 = torch.tensor(a(x0.numpy()))
    opt = torch.optim.Adam(net.parameters(), 2e-3)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, STEPS)
    g = torch.Generator().manual_seed(seed)
    hist = []
    for it in range(STEPS):
        tc = (torch.rand(2000, 1, generator=g) * T).requires_grad_()
        xc = (torch.rand(2000, 1, generator=g) * 2 * math.pi).requires_grad_()
        u = f(tc, xc)
        ut, ux = torch.autograd.grad(u.sum(), (tc, xc), create_graph=True)
        uxx = torch.autograd.grad(ux.sum(), xc, create_graph=True)[0]
        mse_f = ((ut - ALPHA * uxx) ** 2).mean()
        mse_u = ((f(torch.zeros_like(x0), x0) - u0) ** 2).mean()
        loss = mse_u + mse_f
        opt.zero_grad(); loss.backward(); opt.step(); sched.step()
        if it % 50 == 0 or it == STEPS - 1: hist.append([it, float(loss)])
    xs = np.linspace(0, 2 * np.pi, NX + 1)
    with torch.no_grad():
        pred = f(torch.full((NX + 1, 1), T), torch.tensor(xs)[:, None]).numpy().ravel()
    ref = exact(a, T, xs)
    rel = float(np.linalg.norm(pred - ref) / np.linalg.norm(ref))
    return dict(x=xs.round(5).tolist(), a=a(xs).round(5).tolist(), pred=pred.round(5).tolist(),
                ref=ref.round(5).tolist(), rel_l2=rel, loss=hist)

if __name__ == "__main__":
    out = dict(alpha=ALPHA, T=T, steps=STEPS, rows=[train(a1, 1), train(a2, 2)])
    for r in out["rows"]: print(f"rel L2 at T: {r['rel_l2']:.2e}, final loss {r['loss'][-1][1]:.2e}")
    assert all(r["rel_l2"] < 0.02 for r in out["rows"]), "PINN did not converge"
    p = Path(__file__).resolve().parent.parent / "data/demos/pinn_heat.json"
    p.write_text(json.dumps(out)); print("wrote", p)
