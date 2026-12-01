<!--
  S8 · MeshGraphNet-style message passing around a cylinder (SCHEMATIC mesh, seeded), CylinderFlow-like.
  step (prop, defaults to $clicks):  0 mesh + cylinder   1 encode: node i and its edges
                   2 process: edge messages into i       3 ×L blocks: 3-hop neighbourhood reaches i
                   4 decode + integrate → next state
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import * as d3 from 'd3'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const W = 560, H = 300
const OB = { x: 230, y: 150, r: 46 }
const inOb = (x: number, y: number, pad = 0) => Math.hypot(x - OB.x, y - OB.y) < OB.r + pad

// seeded points: jittered grid, denser near the obstacle, plus a ring on its boundary
const rng = d3.randomLcg(42)
const pts: [number, number][] = []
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

const del = d3.Delaunay.from(pts)
const tris: number[][] = []
for (let t = 0; t < del.triangles.length / 3; t++) {
  const [a, b, c] = [del.triangles[3 * t], del.triangles[3 * t + 1], del.triangles[3 * t + 2]]
  const cx = (pts[a][0] + pts[b][0] + pts[c][0]) / 3, cy = (pts[a][1] + pts[b][1] + pts[c][1]) / 3
  const long = Math.max(...[[a, b], [b, c], [c, a]].map(([p, q]) => Math.hypot(pts[p][0] - pts[q][0], pts[p][1] - pts[q][1])))
  if (!inOb(cx, cy) && long < 62) tris.push([a, b, c])
}
const nbr = pts.map(() => new Set<number>())
const edges = new Set<string>()
for (const [a, b, c] of tris) for (const [p, q] of [[a, b], [b, c], [c, a]]) { nbr[p].add(q); nbr[q].add(p); edges.add(p < q ? `${p}-${q}` : `${q}-${p}`) }
const edgeList = [...edges].map(e => e.split('-').map(Number))

// node i: closest to a spot just downstream of the obstacle
const I = d3.minIndex(pts, ([x, y]) => Math.hypot(x - (OB.x + OB.r + 26), y - (OB.y - 30)))
// hop distance from i (BFS)
const hop = new Map<number, number>([[I, 0]])
let frontier = [I]
for (let h = 1; h <= 3; h++) {
  const next: number[] = []
  for (const u of frontier) for (const v of nbr[u]) if (!hop.has(v)) { hop.set(v, h); next.push(v) }
  frontier = next
}
const hopFill = (h?: number) => (h === undefined ? 'transparent' : ['var(--c-focus)', 'var(--c-learned)', 'var(--c-learned)', 'var(--c-learned)'][h])
const hopOp = (h?: number) => (h === undefined ? 0 : [1, 0.9, 0.55, 0.25][h])
// one number per hop ring, on its right-most node (away from the cylinder)
const hopLabels = [1, 2, 3].map((h) => {
  const ns = [...hop].filter(([, k]) => k === h).map(([n]) => n)
  return { h, n: ns[d3.maxIndex(ns, n => pts[n][0])] }
})
const nbrs = [...nbr[I]]
const msgPath = (j: number) => {
  const [x1, y1] = pts[j], [x2, y2] = pts[I]
  const f = 0.78
  return `M${x1},${y1} L${x1 + (x2 - x1) * f},${y1 + (y2 - y1) * f}`
}
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
    <defs><marker id="mm-a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-learned)" /></marker></defs>
    <!-- hop shading (step 3) -->
    <g v-if="s >= 3">
      <circle v-for="[n, h] in [...hop.entries()].filter(([, h]) => h > 0)" :key="`h${n}`" :cx="pts[n][0]" :cy="pts[n][1]" r="9"
              :fill="hopFill(h)" :opacity="hopOp(h)" />
    </g>
    <!-- mesh -->
    <line v-for="([p, q], k) in edgeList" :key="k" :x1="pts[p][0]" :y1="pts[p][1]" :x2="pts[q][0]" :y2="pts[q][1]"
          stroke="var(--c-field)" stroke-width="1" :opacity="s >= 1 ? 0.3 : 0.55" />
    <circle :cx="OB.x" :cy="OB.y" :r="OB.r" fill="#e5e9ee" stroke="var(--fg-muted)" stroke-width="1.5" />
    <text :x="OB.x" :y="OB.y + 5" text-anchor="middle" class="sm muted">cylinder</text>
    <circle v-for="(p, k) in pts" :key="`p${k}`" :cx="p[0]" :cy="p[1]" r="1.8" fill="var(--c-field)" :opacity="s >= 1 ? 0.4 : 0.8" />

    <!-- node i and neighbours -->
    <g v-if="s >= 1">
      <line v-for="j in nbrs" :key="`e${j}`" :x1="pts[j][0]" :y1="pts[j][1]" :x2="pts[I][0]" :y2="pts[I][1]" stroke="var(--c-field)" stroke-width="2" />
      <circle v-for="j in nbrs" :key="`n${j}`" :cx="pts[j][0]" :cy="pts[j][1]" r="5" fill="#fff" stroke="var(--c-field)" stroke-width="2" />
    </g>
    <g v-if="s === 2">
      <path v-for="j in nbrs" :key="`m${j}`" :d="msgPath(j)" stroke="var(--c-learned)" stroke-width="3" marker-end="url(#mm-a)" />
      <text :x="W - 8" :y="H - 8" text-anchor="end" class="sm c-learned halo">edge message ← hᵢ, hⱼ, edge features</text>
    </g>
    <g v-if="s >= 1">
      <circle :cx="pts[I][0]" :cy="pts[I][1]" r="8" fill="var(--c-focus)" stroke="#fff" stroke-width="2" />
      <text :x="pts[I][0] + 12" :y="pts[I][1] + 4" class="lb c-focus halo">i</text>
    </g>
    <g v-if="s === 3">
      <text v-for="{ h, n } in hopLabels" :key="`hl${h}`" :x="pts[n][0] + 11" :y="pts[n][1] + 5" class="hl halo">{{ h }}</text>
    </g>
    <text v-if="s === 3" :x="W - 8" :y="H - 8" text-anchor="end" class="sm c-learned halo">same time step: 3 blocks → nodes 1, 2, 3 hops away reach i</text>
    <g v-if="s >= 4">
      <text :x="W - 8" :y="H - 8" text-anchor="end" class="sm c-focus halo">node i: sum messages → Δmomentum → next time step</text>
    </g>
  </svg>
</template>

<style scoped>
.sm { font-size: 14px; } .hl { font-size: 14px; font-weight: 700; fill: var(--c-learned); } .lb { font-size: 16px; font-weight: 700; }
.sm.muted { fill: var(--fg-muted); } .sm.c-learned { fill: var(--c-learned); } .sm.c-focus, .lb.c-focus { fill: var(--c-focus); }
.halo { paint-order: stroke; stroke: #fff; stroke-width: 4px; stroke-linejoin: round; }
</style>
