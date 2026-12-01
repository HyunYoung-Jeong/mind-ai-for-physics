// Exact solution of the 1D heat equation on the rod used in Part II (PinnDomain rod concept, DeepONetRod demo):
//   u_t = κ u_xx on x ∈ [0, 1],  u(0,t) = u(1,t) = 0 (ends held cold),  u(x,0) = g(x)
//   u(x,t) = Σ_n b_n e^{−κ(nπ)²t} sin(nπx),   b_n = 2 ∫_0^1 g(x) sin(nπx) dx
// Everything here is closed-form or quadrature; nothing is a trained model.

export const KAPPA = 1

export type Fn = (x: number) => number

/** Gaussian bump tapered by sin(πx) so that g(0) = g(1) = 0 (compatible with the cold ends). */
export const bump = (c: number, s: number, amp = 1): Fn =>
  x => amp * Math.exp(-0.5 * ((x - c) / s) ** 2) * Math.sin(Math.PI * x)

/** Sine-series coefficients b_1..b_N by trapezoidal quadrature on M intervals. */
export function sineCoeffs(g: Fn, N = 60, M = 800): number[] {
  const b: number[] = []
  for (let n = 1; n <= N; n++) {
    let s = 0
    for (let i = 0; i <= M; i++) {
      const x = i / M
      const w = i === 0 || i === M ? 0.5 : 1
      s += w * g(x) * Math.sin(n * Math.PI * x)
    }
    b.push((2 * s) / M)
  }
  return b
}

/** Field from coefficients b (b[0] is mode 1), each mode decayed to time t. */
export const fromCoeffs = (b: number[], t = 0, kappa = KAPPA): Fn => (x) => {
  let u = 0
  for (let k = 0; k < b.length; k++) {
    const n = k + 1
    u += b[k] * Math.exp(-kappa * (n * Math.PI) ** 2 * t) * Math.sin(n * Math.PI * x)
  }
  return u
}

export const samples = (f: Fn, n = 201): [number, number][] =>
  Array.from({ length: n }, (_, i) => { const x = i / (n - 1); return [x, f(x)] })

// self-check (run: node --experimental-strip-types utils/heat.ts): projecting a pure mode must recover it
if (typeof process !== 'undefined' && process.argv?.[1]?.endsWith('heat.ts')) {
  const b = sineCoeffs(x => Math.sin(3 * Math.PI * x), 6)
  console.assert(Math.abs(b[2] - 1) < 1e-4 && Math.abs(b[0]) < 1e-4, 'mode projection failed', b)
  const u = fromCoeffs([0, 0, 1], 0.01)(0.5)
  console.assert(Math.abs(u - Math.exp(-((3 * Math.PI) ** 2) * 0.01) * Math.sin(1.5 * Math.PI)) < 1e-12, 'decay failed')
  console.log('heat.ts ok', b.map(v => v.toFixed(4)).join(' '))
}
