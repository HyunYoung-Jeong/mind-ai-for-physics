# /// script
# requires-python = ">=3.11"
# dependencies = ["torch", "numpy", "scipy"]
# ///
"""MeshGraphNet demo: how do local updates become a trajectory?

System: transverse wave on a membrane, u_tt = c^2 Laplacian(u), on [0, 1.8] x [0, 1] with a rigid
cylinder (centre (0.6, 0.5), radius 0.12). u = 0 on the outer edge and on the cylinder.
Mesh: seeded jittered points, finer ring around the cylinder, scipy Delaunay (~CylinderFlow-like).
Reference: P1 finite elements (cotangent stiffness, lumped mass), leapfrog with dt_sub = DT / SUB.

Learned simulator (MeshGraphNet-style, Pfaff et al. 2021): node features [u, v, node type],
edge features [dx, dy, |d|, u_j - u_i]; encoder -> L message-passing blocks -> decoder predicts
the per-node acceleration a = u_{n+1} - 2u_n + u_{n-1} for one model step DT.
Integrate: u_{n+1} = 2u_n - u_{n-1} + a; boundary nodes are reset to 0 (given node type).
Training noise on u_n as in the paper, with the target corrected so the model learns to undo it.

Baseline: the same encoder/decoder MLPs with NO message passing (each node sees only its own
u, v, type), trained on the same pairs with the same loss.

Run: uv run experiments/mgn_wave.py   ->  data/demos/mgn_wave.json
"""
import json, math, os, time
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
from scipy.spatial import Delaunay

LX, LY = 1.8, 1.0
CYL = (0.6, 0.5, 0.12)
H = 0.05
C = 1.0
DT, SUB = 0.02, 4
N0, ROLL = 5, 100  # test rollout starts at reference step N0, runs ROLL model steps
N_TRAJ, N_STEPS = 48, N0 + ROLL
LATENT, L_MP = 64, 6
TRAIN_STEPS, BATCH = int(os.environ.get("TRAIN_STEPS", 12000)), 4
NOISE = 3e-4
rng = np.random.default_rng(0)
torch.manual_seed(0)


# ---------------- mesh ----------------
def make_mesh():
    cx, cy, r = CYL
    pts = []
    for ring, n in ((r, 32), (r + 0.035, 36)):  # rings first so the spacing filter keeps them
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * (ring > r)) / n
            pts.append((cx + ring * math.cos(a), cy + ring * math.sin(a)))
    for y in np.linspace(0, LY, round(LY / (0.87 * H)) + 1):
        for x in np.linspace(0, LX, round(LX / H) + 1):
            on_edge = x < 1e-9 or y < 1e-9 or x > LX - 1e-9 or y > LY - 1e-9
            jx, jy = (0, 0) if on_edge else rng.uniform(-0.3, 0.3, 2) * H
            px, py = min(max(x + jx, 0), LX), min(max(y + jy, 0), LY)
            if math.hypot(px - cx, py - cy) > r + 0.035 + 0.6 * H and min((math.hypot(px - qx, py - qy) for qx, qy in pts), default=1) > 0.55 * H:
                pts.append((px, py))
    pts = np.array(pts)
    # keep right/top edges exactly on the boundary
    pts[:, 0] = np.clip(pts[:, 0], 0, LX); pts[:, 1] = np.clip(pts[:, 1], 0, LY)
    tri = Delaunay(pts).simplices
    cen = pts[tri].mean(1)
    tri = tri[np.hypot(cen[:, 0] - cx, cen[:, 1] - cy) > r]
    # drop slivers created along the straight outer edges
    a = pts[tri]
    area = 0.5 * np.abs((a[:, 1, 0] - a[:, 0, 0]) * (a[:, 2, 1] - a[:, 0, 1]) - (a[:, 2, 0] - a[:, 0, 0]) * (a[:, 1, 1] - a[:, 0, 1]))
    tri = tri[area > 1e-6]
    used = np.unique(tri)
    remap = -np.ones(len(pts), int); remap[used] = np.arange(len(used))
    pts, tri = pts[used], remap[tri]
    d = np.hypot(pts[:, 0] - cx, pts[:, 1] - cy)
    bnd = (pts[:, 0] < 1e-9) | (pts[:, 1] < 1e-9) | (pts[:, 0] > LX - 1e-9) | (pts[:, 1] > LY - 1e-9) | (d < r + 1e-6)
    return pts, tri, bnd


def cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def fem(pts, tri):
    n = len(pts)
    K = np.zeros((n, n)); M = np.zeros(n)
    for t in tri:
        P = pts[t]
        area = 0.5 * abs(cross2(P[1] - P[0], P[2] - P[0]))
        M[t] += area / 3
        for i in range(3):
            j, k = t[(i + 1) % 3], t[(i + 2) % 3]
            e1, e2 = pts[j] - pts[t[i]], pts[k] - pts[t[i]]
            cot = np.dot(e1, e2) / abs(cross2(e1, e2))
            K[j, k] -= 0.5 * cot; K[k, j] -= 0.5 * cot
            K[j, j] += 0.5 * cot; K[k, k] += 0.5 * cot
    return K, M


def simulate(u0, K, M, bnd, n_steps):
    """Leapfrog from rest; returns u at every model step (n_steps + 1, N)."""
    A = -(C**2) * K / M[:, None]
    dt = DT / SUB
    u = u0.copy(); u[bnd] = 0
    up = u + 0.5 * dt**2 * (A @ u); up[bnd] = 0  # release from rest: u(-dt) = u(dt) = u0 + dt^2/2 A u0
    out = [u.copy()]
    for _ in range(n_steps):
        for _ in range(SUB):
            un = 2 * u - up + dt**2 * (A @ u); un[bnd] = 0
            up, u = u, un
        out.append(u.copy())
    return np.array(out)


def pulse(pts, k):
    cx, cy, r = CYL
    u = np.zeros(len(pts))
    for _ in range(k):
        while True:
            p = rng.uniform([0.15, 0.15], [LX - 0.15, LY - 0.15])
            if math.hypot(p[0] - cx, p[1] - cy) > r + 0.15:
                break
        s, amp = rng.uniform(0.05, 0.09), rng.uniform(0.6, 1.0) * rng.choice([-1, 1])
        u += amp * np.exp(-((pts[:, 0] - p[0]) ** 2 + (pts[:, 1] - p[1]) ** 2) / (2 * s**2))
    return u


# ---------------- model ----------------
def mlp(i, o, ln=True):
    m = [nn.Linear(i, LATENT), nn.ReLU(), nn.Linear(LATENT, LATENT), nn.ReLU(), nn.Linear(LATENT, o)]
    if ln:
        m.append(nn.LayerNorm(o))
    return nn.Sequential(*m)


class MGN(nn.Module):
    def __init__(self, n_mp):
        super().__init__()
        self.n_mp = n_mp
        self.enc_n = mlp(4, LATENT)
        self.dec = mlp(LATENT, 1, ln=False)
        if n_mp:
            self.enc_e = mlp(4, LATENT)
            self.edge = nn.ModuleList(mlp(3 * LATENT, LATENT) for _ in range(n_mp))
            self.node = nn.ModuleList(mlp(2 * LATENT, LATENT) for _ in range(n_mp))

    def forward(self, xn, xe, snd, rcv):
        h = self.enc_n(xn)
        if self.n_mp:
            e = self.enc_e(xe)
            for fe, fn in zip(self.edge, self.node):
                e = e + fe(torch.cat([e, h[snd], h[rcv]], -1))
                agg = torch.zeros_like(h).index_add_(0, rcv, e)
                h = h + fn(torch.cat([h, agg], -1))
        return self.dec(h)


if __name__ == "__main__":
    t0 = time.time()
    pts, tri, bnd = make_mesh()
    K, M = fem(pts, tri)
    N = len(pts)
    ed = set()
    for t in tri:
        for i in range(3):
            a, b = t[i], t[(i + 1) % 3]
            ed.add((a, b)); ed.add((b, a))
    ed = np.array(sorted(ed))
    snd, rcv = torch.tensor(ed[:, 0]), torch.tensor(ed[:, 1])
    print(f"mesh: {N} nodes, {len(tri)} triangles, {len(ed) // 2} edges, {bnd.sum()} boundary nodes")

    trajs = np.array([simulate(pulse(pts, int(rng.integers(1, 3))), K, M, bnd, N_STEPS) for _ in range(N_TRAJ + 1)])
    train_tr, test_tr = trajs[:N_TRAJ], trajs[N_TRAJ]
    print(f"simulated {N_TRAJ + 1} trajectories ({time.time() - t0:.0f}s); max |u| {np.abs(trajs).max():.2f}")

    P = torch.tensor(pts, dtype=torch.float32)
    rel = P[rcv] - P[snd]
    geo = torch.cat([rel, rel.norm(dim=1, keepdim=True)], 1)
    typ = torch.tensor(bnd, dtype=torch.float32)[:, None]
    inner = torch.tensor(~bnd)

    def feats(u, up):  # u, up: (B, N) tensors
        v = u - up
        ty = typ[:, 0].expand_as(u)
        xn = torch.stack([u, v, ty, 1 - ty], -1)
        du = (u[:, rcv] - u[:, snd])[..., None]
        xe = torch.cat([geo.expand(u.shape[0], -1, -1), du], -1)
        return xn, xe

    T = torch.tensor(train_tr, dtype=torch.float32)  # (traj, step, N)
    acc = T[:, 2:] - 2 * T[:, 1:-1] + T[:, :-2]
    xn_all, xe_all = feats(T[:, 1:-1].reshape(-1, N), T[:, :-2].reshape(-1, N))
    stats = {
        "xn": (xn_all.reshape(-1, 4).mean(0), xn_all.reshape(-1, 4).std(0) + 1e-8),
        "xe": (xe_all.reshape(-1, 4).mean(0), xe_all.reshape(-1, 4).std(0) + 1e-8),
        "a": (acc[..., ~bnd].mean(), acc[..., ~bnd].std()),
    }
    stats["xn"][0][2:] = 0; stats["xn"][1][2:] = 1  # leave the one-hot node type as is
    del xn_all, xe_all

    def step(model, u, up):
        """One model step for a batch (B, N): returns u_next with boundary nodes reset to 0."""
        xn, xe = feats(u, up)
        xn = (xn - stats["xn"][0]) / stats["xn"][1]
        xe = (xe - stats["xe"][0]) / stats["xe"][1]
        B = u.shape[0]
        off = (torch.arange(B) * N)[:, None]
        a = model(xn.reshape(B * N, 4), xe.reshape(-1, 4), (snd + off).reshape(-1), (rcv + off).reshape(-1)).reshape(B, N)
        a = a * stats["a"][1] + stats["a"][0]
        un = 2 * u - up + a
        return torch.where(inner, un, torch.zeros_like(un)), a

    test = torch.tensor(test_tr, dtype=torch.float32)

    def rollout(model):
        with torch.no_grad():
            up, u = test[N0 - 1:N0], test[N0:N0 + 1]
            frames = [u[0]]
            for _ in range(ROLL):
                un, _ = step(model, u, up)
                up, u = u, un
                frames.append(u[0])
        return torch.stack(frames).numpy()

    def onestep_rmse(model):  # mean over all (step) pairs of the held-out trajectory, from TRUE states
        with torch.no_grad():
            un, _ = step(model, test[1:-1], test[:-2])
            return float(((un - test[2:]) ** 2)[:, inner].mean().sqrt())

    def train(model, name):
        torch.manual_seed(1)
        opt = torch.optim.Adam(model.parameters(), lr=1e-3)
        sched = torch.optim.lr_scheduler.ExponentialLR(opt, 0.1 ** (1 / TRAIN_STEPS))
        curve = []
        nt, ns = T.shape[0], T.shape[1] - 2
        for it in range(TRAIN_STEPS + 1):
            if it % 200 == 0:
                curve.append([it, onestep_rmse(model)])
            if it == TRAIN_STEPS:
                break
            ti, si = torch.randint(nt, (BATCH,)), torch.randint(ns, (BATCH,)) + 1
            u, up, un_true = T[ti, si], T[ti, si - 1], T[ti, si + 1]
            u_noisy = u + NOISE * torch.randn_like(u) * inner
            target = un_true - 2 * u_noisy + up  # acceleration that brings the noisy state back on track
            _, a = step(model, u_noisy, up)
            loss = (((a - target) / stats["a"][1]) ** 2)[:, inner].mean()
            opt.zero_grad(); loss.backward(); opt.step(); sched.step()
            if it % 2000 == 0:
                print(f"  {name} it {it:6d} loss {loss.item():.3e} one-step RMSE {curve[-1][1]:.2e} ({time.time() - t0:.0f}s)", flush=True)
        return curve

    mgn, base = MGN(L_MP), MGN(0)
    c_mgn = train(mgn, "mgn")
    c_base = train(base, "node-only")
    r_mgn, r_base = rollout(mgn), rollout(base)
    ref = test_tr[N0:N0 + ROLL + 1]
    rmse = lambda X: np.sqrt(((X - ref) ** 2)[:, ~bnd].mean(1))
    e_mgn, e_base = rmse(r_mgn), rmse(r_base)
    scale = float(np.sqrt((ref[:, ~bnd] ** 2).mean()))
    print(f"one-step RMSE: MGN {c_mgn[-1][1]:.2e} node-only {c_base[-1][1]:.2e}")
    print(f"rollout RMSE at steps 1/25/50/100: MGN {e_mgn[[1, 25, 50, 100]].round(4)} node-only {e_base[[1, 25, 50, 100]].round(4)}  (signal RMS {scale:.3f})")

    q = lambda v, d=3: np.round(np.asarray(v, dtype=float), d).tolist()
    out = {
        "about": "MeshGraphNet vs node-only MLP on a membrane wave around a cylinder; generated by experiments/mgn_wave.py",
        "dt": DT, "sub": SUB, "c": C, "n0": N0, "roll": ROLL, "L": L_MP, "latent": LATENT,
        "n_traj": N_TRAJ, "n_steps": N_STEPS, "train_steps": TRAIN_STEPS, "cyl": list(CYL), "lx": LX, "ly": LY,
        "pts": q(pts, 4), "tri": tri.tolist(), "bnd": bnd.astype(int).tolist(),
        "ref": q(ref), "mgn": q(r_mgn), "base": q(r_base),
        "rmse": {"mgn": q(e_mgn, 5), "base": q(e_base, 5), "signal": round(scale, 4)},
        "onestep": {"mgn": c_mgn[-1][1], "base": c_base[-1][1]},
        "curve": {"mgn": q(c_mgn, 6), "base": q(c_base, 6)},
    }
    p = Path(__file__).resolve().parent.parent / "data/demos/mgn_wave.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, separators=(",", ":")))
    print("wrote", p, f"{p.stat().st_size / 1e3:.0f} kB  ({time.time() - t0:.0f}s)")
