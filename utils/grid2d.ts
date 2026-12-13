// 2D periodic temperature fields on [0,1)^2 for slides 20 and 22 (illustrations, closed form, not a trained model).
// Initial field: two Gaussian hot spots of different size and position (periodic images summed).
// Heat equation u_t = α ∇²u: each Gaussian of variance s² becomes variance s² + 2αT with amplitude × s²/(s² + 2αT).

const SPOTS = [{ x: 0.33, y: 0.62, s: 0.11, A: 1 }, { x: 0.7, y: 0.32, s: 0.06, A: 0.9 }]
export const TWO_ALPHA_T = 0.006

export function temp(x: number, y: number, t2 = 0): number {
  let u = 0
  for (const p of SPOTS) {
    const s2 = p.s * p.s + t2, a = p.A * (p.s * p.s) / s2
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) {
      const dx = x - p.x - i, dy = y - p.y - j
      u += a * Math.exp(-(dx * dx + dy * dy) / (2 * s2))
    }
  }
  return u
}

/** sample f at cell centres of an n × n grid, row-major, row 0 at the top (y = 1) */
export const sample = (n: number, f: (x: number, y: number) => number) =>
  Array.from({ length: n * n }, (_, k) => f(((k % n) + 0.5) / n, 1 - (Math.floor(k / n) + 0.5) / n))

/** paint values as one flat colour per cell (nearest-neighbour, CSS image-rendering: pixelated) */
export function paint(cv: HTMLCanvasElement | null, n: number, vals: number[], cmap: (t: number) => string, lo: number, hi: number) {
  if (!cv) return
  cv.width = n; cv.height = n
  const ctx = cv.getContext('2d')!
  vals.forEach((v, k) => { ctx.fillStyle = cmap(Math.max(0, Math.min(1, (v - lo) / (hi - lo)))); ctx.fillRect(k % n, Math.floor(k / n), 1, 1) })
}
