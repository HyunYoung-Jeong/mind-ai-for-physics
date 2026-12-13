// One seeded triangular mesh of a rectangle with a circular hole, shared by every Part 1 slide that
// shows it: the plate with a hole (FEM, slide 6; grid vs mesh, slide 28) and the flow around a cylinder
// (MeshGraphNets, slides 29–30). Same seed → same mesh and the same selected node on every slide.
import * as d3 from 'd3'

export const W = 560, H = 300
export const OB = { x: 230, y: 150, r: 46 }
const inOb = (x: number, y: number, pad = 0) => Math.hypot(x - OB.x, y - OB.y) < OB.r + pad

const rng = d3.randomLcg(42)
export const pts: [number, number][] = []
for (let y = 12; y <= H - 12; y += 26) {
  for (let x = 12; x <= W - 12; x += 30) {
    const px = Math.min(W - 6, Math.max(6, x + (rng() - 0.5) * 16)), py = Math.min(H - 6, Math.max(6, y + (rng() - 0.5) * 14))
    if (!inOb(px, py, 6)) pts.push([px, py])
  }
}
for (let k = 0; k < 40; k++) {
  const a = (2 * Math.PI * k) / 40, rr = OB.r + 14 + 10 * rng()
  const px = OB.x + rr * Math.cos(a), py = OB.y + rr * Math.sin(a)
  if (!pts.some(([qx, qy]) => Math.hypot(qx - px, qy - py) < 11)) pts.push([px, py])
}
for (let k = 0; k < 28; k++) { const a = (2 * Math.PI * k) / 28; pts.push([OB.x + OB.r * Math.cos(a), OB.y + OB.r * Math.sin(a)]) }
// domain corners and edge midpoints so the outer boundary is the full rectangle
for (const p of [[0, 0], [W, 0], [0, H], [W, H]] as [number, number][]) pts.push(p)

const del = d3.Delaunay.from(pts)
export const tris: number[][] = []
for (let t = 0; t < del.triangles.length / 3; t++) {
  const [a, b, c] = [del.triangles[3 * t], del.triangles[3 * t + 1], del.triangles[3 * t + 2]]
  const cx = (pts[a][0] + pts[b][0] + pts[c][0]) / 3, cy = (pts[a][1] + pts[b][1] + pts[c][1]) / 3
  if (!inOb(cx, cy)) tris.push([a, b, c])
}
export const nbr = pts.map(() => new Set<number>())
const edgeSet = new Set<string>()
for (const [a, b, c] of tris) for (const [p, q] of [[a, b], [b, c], [c, a]]) { nbr[p].add(q); nbr[q].add(p); edgeSet.add(p < q ? `${p}-${q}` : `${q}-${p}`) }
export const edges = [...edgeSet].map(e => e.split('-').map(Number) as [number, number])

/** node i: just downstream of the hole (the node the MeshGraphNets slides follow) */
export const I = d3.minIndex(pts, ([x, y]) => Math.hypot(x - (OB.x + OB.r + 26), y - (OB.y - 30)))
/** hop distance from i (BFS) */
export const hop = new Map<number, number>([[I, 0]])
{
  let frontier = [I]
  for (let h = 1; h <= 3; h++) {
    const next: number[] = []
    for (const u of frontier) for (const v of nbr[u]) if (!hop.has(v)) { hop.set(v, h); next.push(v) }
    frontier = next
  }
}
export const dist = (p: number, q: number) => Math.hypot(pts[p][0] - pts[q][0], pts[p][1] - pts[q][1])
/** two neighbours of i: the nearest and one about twice as far (slide 29, Case A / Case B) */
export const NEAR = [...nbr[I]].reduce((m, j) => (dist(I, j) < dist(I, m) ? j : m))
export const FAR = [...nbr[I]].reduce((m, j) => (Math.abs(dist(I, j) - 2 * dist(I, NEAR)) < Math.abs(dist(I, m) - 2 * dist(I, NEAR)) ? j : m))
/** the FEM node j on slide 6: the mesh node closest to the upper-right of the hole */
export const J = d3.minIndex(pts, ([x, y]) => Math.hypot(x - (OB.x + 110), y - (OB.y - 60)))
export const patch = tris.filter(t => t.includes(J))
export const holeBoundary = (n = 64) => d3.range(n).map(k => [OB.x + OB.r * Math.cos(2 * Math.PI * k / n), OB.y + OB.r * Math.sin(2 * Math.PI * k / n)])
