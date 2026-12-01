// 2D fields for Part I (S1–S1d). Closed-form solutions of
//   ∂t u = D ∇²u − v·∇u − λu + S(x, t)   on the infinite plane (we show a window),
// with a Gaussian initial peak. Nothing here is a trained model.
//
// Gaussian initial condition u(x,0) = A exp(−|x−x0|²/(2σ0²)):
//   s²(t) = σ0² + 2Dt
//   u(x,t) = e^{−λt} · A σ0²/s² · exp(−|x − x0 − v t|² / (2 s²))
// Constant point-ish source of rate q at xs (Gaussian of width σs), by Duhamel's principle:
//   u_S(x,t) = ∫0^t q e^{−λ(t−τ)} · (1/(2π s_τ²)) exp(−|x − xs − v(t−τ)|²/(2 s_τ²)) dτ,  s_τ² = σs² + 2D(t−τ)
// (midpoint quadrature over τ).

import * as d3 from 'd3'

export interface Params {
  A?: number; x0?: [number, number]; s0?: number; D: number; t: number
  v?: [number, number]; lambda?: number
  source?: { q: number, xs: [number, number], ss: number, steps?: number } | null
}

export function field(p: Params): (x: number, y: number) => number {
  const A = p.A ?? 1, [x0, y0] = p.x0 ?? [0, 0], s0 = p.s0 ?? 0.15
  const [vx, vy] = p.v ?? [0, 0], lam = p.lambda ?? 0
  const s2 = s0 * s0 + 2 * p.D * p.t
  const cx = x0 + vx * p.t, cy = y0 + vy * p.t
  const amp = Math.exp(-lam * p.t) * A * (s0 * s0) / s2
  const src = p.source && p.t > 0 ? p.source : null
  const terms: { w: number, cx: number, cy: number, s2: number }[] = []
  if (src) {
    const n = src.steps ?? 40, dt = p.t / n
    for (let k = 0; k < n; k++) {
      const age = p.t - (k + 0.5) * dt              // time since this parcel was released
      const sa = src.ss * src.ss + 2 * p.D * age
      terms.push({ w: src.q * Math.exp(-lam * age) * dt / (2 * Math.PI * sa), cx: src.xs[0] + vx * age, cy: src.xs[1] + vy * age, s2: sa })
    }
  }
  return (x, y) => {
    let u = amp * Math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s2))
    for (const T of terms) u += T.w * Math.exp(-((x - T.cx) ** 2 + (y - T.cy) ** 2) / (2 * T.s2))
    return u
  }
}

/** total amount on the infinite plane: initial mass e^{−λt} + released source mass (exact) */
export function totalMass(p: Params): number {
  const A = p.A ?? 1, s0 = p.s0 ?? 0.15, lam = p.lambda ?? 0
  let m = A * 2 * Math.PI * s0 * s0 * Math.exp(-lam * p.t)
  if (p.source) m += lam > 0 ? p.source.q * (1 - Math.exp(-lam * p.t)) / lam : p.source.q * p.t
  return m
}

export type Cmap = (t: number) => string

/** Render f on the window [−w, w]² to a data URL (deterministic, export-safe). vmax fixes the color range. */
export function renderField(f: (x: number, y: number) => number, cmap: Cmap, vmax: number, n = 96, w = 1): string {
  if (typeof document === 'undefined') return ''
  const c = document.createElement('canvas'); c.width = n; c.height = n
  const ctx = c.getContext('2d')!
  const img = ctx.createImageData(n, n)
  for (let j = 0; j < n; j++) {
    for (let i = 0; i < n; i++) {
      const x = -w + (2 * w * (i + 0.5)) / n, y = w - (2 * w * (j + 0.5)) / n
      const col = d3.rgb(cmap(Math.max(0, Math.min(1, f(x, y) / vmax))))
      const o = 4 * (j * n + i)
      img.data[o] = col.r; img.data[o + 1] = col.g; img.data[o + 2] = col.b; img.data[o + 3] = 255
    }
  }
  ctx.putImageData(img, 0, 0)
  return c.toDataURL()
}

export const CMAPS: Record<string, Cmap> = {
  heat: t => d3.interpolateInferno(0.05 + 0.92 * t),
  holes: t => d3.interpolateBlues(0.04 + 0.92 * t),
  dye: t => d3.interpolatePuRd(0.03 + 0.92 * t),
  prob: t => d3.interpolateViridis(t),
}

// self-check: node --experimental-strip-types utils/fields.ts
if (typeof process !== 'undefined' && process.argv?.[1]?.endsWith('fields.ts')) {
  const s0 = 0.15, D = 0.02, th = (s0 * s0) / (2 * D)
  const f = field({ D, t: th, s0 })
  console.assert(Math.abs(f(0, 0) - 0.5) < 1e-12, 'height should halve at 2Dt = σ0²', f(0, 0))
  // mass check of the source term by grid quadrature on a large window
  const p: Params = { D, t: 1, s0, lambda: 0.5, source: { q: 0.3, xs: [0, 0], ss: 0.08, steps: 200 } }
  const g = field(p); let m = 0; const h = 0.02
  for (let x = -3; x < 3; x += h) for (let y = -3; y < 3; y += h) m += g(x, y) * h * h
  console.assert(Math.abs(m - totalMass(p)) / totalMass(p) < 2e-3, 'mass mismatch', m, totalMass(p))
  console.log('fields.ts ok', f(0, 0).toFixed(4), m.toFixed(5), totalMass(p).toFixed(5))
}
