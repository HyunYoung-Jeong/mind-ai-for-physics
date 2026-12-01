<!--
  S2 · what a classical solver does with the PDE.
  kind="fdm": grid points on a rod, the 3-point stencil (1, −2, 1)/Δx² at node i.
  kind="fem": a plate with a hole meshed into triangles, a piecewise-linear field u_h, and the support of one hat function φ_j.
  Both are SCHEMATIC (seeded geometry, closed-form field), not solver output.
-->
<script setup lang="ts">
import * as d3 from 'd3'

const props = withDefaults(defineProps<{ kind: 'fdm' | 'fem', w?: number }>(), { w: 280 })

// ---------- FDM ----------
const FW = 280, FH = 150
const N = 11
const xs = d3.range(N).map(i => i / (N - 1))
const u = (x: number) => Math.exp(-0.5 * ((x - 0.5) / 0.16) ** 2) * Math.sin(Math.PI * x)
const fx = d3.scaleLinear([0, 1], [16, FW - 16])
const fy = d3.scaleLinear([0, 1.05], [FH - 34, 14])
const curve = d3.line()(d3.range(0, 1.0001, 0.01).map(x => [fx(x), fy(u(x))] as [number, number]))
const I = 6
const W3 = [[I - 1, '1'], [I, '−2'], [I + 1, '1']] as const

// ---------- FEM ----------
const MW = 280, MH = 170
const HOLE = { x: 175, y: 85, r: 30 }
const rng = d3.randomLcg(11)
const pts: [number, number][] = []
for (let y = 8; y <= MH - 8; y += 20) {
  for (let x = 8; x <= MW - 8; x += 22) {
    const px = x === 8 || x > MW - 22 ? x : x + (rng() - 0.5) * 10
    const py = y === 8 || y > MH - 20 ? y : y + (rng() - 0.5) * 9
    if (Math.hypot(px - HOLE.x, py - HOLE.y) > HOLE.r + 7) pts.push([px, py])
  }
}
for (let k = 0; k < 20; k++) { const a = (2 * Math.PI * k) / 20; pts.push([HOLE.x + HOLE.r * Math.cos(a), HOLE.y + HOLE.r * Math.sin(a)]) }
const del = d3.Delaunay.from(pts)
const tris: number[][] = []
for (let t = 0; t < del.triangles.length / 3; t++) {
  const tri = [del.triangles[3 * t], del.triangles[3 * t + 1], del.triangles[3 * t + 2]]
  const cx = d3.mean(tri, i => pts[i][0])!, cy = d3.mean(tri, i => pts[i][1])!
  if (Math.hypot(cx - HOLE.x, cy - HOLE.y) > HOLE.r) tris.push(tri)
}
// closed-form "temperature": hot left edge, cool hole (schematic)
const field = pts.map(([x, y]) => Math.max(0, Math.min(1, 1 - x / MW * 0.9 - 0.25 * Math.exp(-(((Math.hypot(x - HOLE.x, y - HOLE.y) - HOLE.r) / 25) ** 2)) + 0.05 * Math.sin(y / 20))))
const col = (v: number) => d3.interpolateYlOrRd(0.1 + 0.8 * v)
const J = d3.minIndex(pts, ([x, y]) => Math.hypot(x - 95, y - 70))
const star = tris.filter(t => t.includes(J))
const triPath = (t: number[]) => `M${t.map(i => pts[i].join(',')).join('L')}Z`
</script>

<template>
  <svg v-if="kind === 'fdm'" :viewBox="`0 0 ${FW} ${FH}`" :width="w" :height="w * FH / FW">
    <line :x1="fx(0)" :x2="fx(1)" :y1="fy(0)" :y2="fy(0)" stroke="var(--grid)" class="is-grid" />
    <path :d="curve" fill="none" stroke="var(--c-field)" stroke-width="1.5" opacity="0.45" />
    <g v-for="(x, i) in xs" :key="i">
      <line :x1="fx(x)" :x2="fx(x)" :y1="fy(0)" :y2="fy(u(x))" stroke="var(--c-field)" stroke-width="1" stroke-dasharray="2 2" opacity="0.5" />
      <circle :cx="fx(x)" :cy="fy(u(x))" r="4" :fill="Math.abs(i - I) <= 1 ? 'var(--c-focus)' : 'var(--c-field)'" />
    </g>
    <text v-for="[i, wt] in W3" :key="`w${i}`" :x="fx(xs[i])" :y="fy(0) + 14" text-anchor="middle" class="wt">{{ wt }}</text>
    <text v-for="[i] in W3" :key="`l${i}`" :x="fx(xs[i])" :y="FH - 4" text-anchor="middle" class="tk">{{ i === I ? 'i' : i < I ? 'i−1' : 'i+1' }}</text>
    <path :d="`M${fx(xs[1])},${fy(0) + 6} v4 H${fx(xs[2])} v-4`" fill="none" stroke="var(--fg-muted)" />
    <text :x="(fx(xs[1]) + fx(xs[2])) / 2" :y="fy(0) + 22" text-anchor="middle" class="tk">Δx</text>
  </svg>

  <svg v-else :viewBox="`0 0 ${MW} ${MH}`" :width="w" :height="w * MH / MW">
    <path v-for="(t, k) in tris" :key="k" :d="triPath(t)" :fill="col(d3.mean(t, i => field[i])!)" stroke="#fff" stroke-width="0.6" />
    <path v-for="(t, k) in star" :key="`s${k}`" :d="triPath(t)" fill="none" stroke="var(--navy)" stroke-width="2.5" />
    <circle :cx="pts[J][0]" :cy="pts[J][1]" r="3.5" fill="var(--c-focus)" />
    <text :x="pts[J][0] + 6" :y="pts[J][1] - 6" class="lb">φⱼ</text>
    <circle :cx="HOLE.x" :cy="HOLE.y" :r="HOLE.r" fill="#fff" stroke="var(--fg-muted)" stroke-width="1" />
  </svg>
</template>

<style scoped>
.wt { font-size: 12px; font-weight: 700; fill: var(--c-focus); }
.tk { font-size: 13px; fill: var(--fg-muted); }
.lb { font-size: 15px; font-weight: 700; fill: var(--navy); paint-order: stroke; stroke: #fff; stroke-width: 3px; }
</style>
