<!--
  Slide 72. One box of gas at one instant, described at three levels. All views are built from the same particle snapshot.
    view  'micro'  molecules (+ one tagged molecule with r_i, v_i); optional light motion (animate), still frame in print mode
          'meso'   molecules dimmed, 4 × 4 cells; velocities of the molecules inside cells 1–3 gathered into local distributions
          'macro'  cell density (particle count) as background colour + mean velocity arrow per cell
    dist  show the three local velocity distributions under the box (meso)
    cell  outline the observation cell (same position in every view)
  The particle snapshot is illustrative (seeded random positions/velocities around a smooth density and flow field).
-->
<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useNav } from '@slidev/client'
import * as d3 from 'd3'

const p = withDefaults(defineProps<{ view?: 'micro' | 'meso' | 'macro', B?: number, animate?: boolean, dist?: boolean, cell?: boolean, tag?: boolean }>(),
  { view: 'micro', B: 250, animate: false, dist: false, cell: false, tag: false })
const { isPrintMode } = useNav()

// ---- snapshot (normalised box [0,1]², y up) ----
function rng(seed: number) { return () => { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296 } }
const r = rng(7)
const gauss = () => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(2 * Math.PI * r())
const rho = (x: number, y: number) => 0.25 + 0.75 * Math.exp(-((x - 0.3) ** 2 + (y - 0.3) ** 2) / 0.09)
const flow = (x: number, y: number) => [-(y - 0.5) * 1.3 + 0.25, (x - 0.5) * 1.3]
type P = { x: number, y: number, vx: number, vy: number }
const P0: P[] = []
while (P0.length < 150) {
  const x = 0.02 + 0.96 * r(), y = 0.02 + 0.96 * r()
  if (r() > rho(x, y)) continue
  const [ux, uy] = flow(x, y)
  P0.push({ x, y, vx: ux + 0.32 * gauss(), vy: uy + 0.32 * gauss() })
}
const G = 4
const cellOf = (q: P) => [Math.min(G - 1, Math.floor(q.x * G)), Math.min(G - 1, Math.floor(q.y * G))]
const CELLS = [[1, 2], [0, 0], [3, 1]] // cell 1 = observation cell
const inCell = (c: number[]) => P0.filter(q => { const k = cellOf(q); return k[0] === c[0] && k[1] === c[1] })
const TAG = P0.reduce((b, q, i) => (Math.hypot(q.x - 0.62, q.y - 0.72) < Math.hypot(P0[b].x - 0.62, P0[b].y - 0.72) ? i : b), 0)

const S = computed(() => p.B / 1)
const X = (v: number) => v * S.value
const Y = (v: number) => (1 - v) * S.value
const cw = computed(() => S.value / G)
const AR = computed(() => cw.value * 0.32) // arrow length per unit speed

const cells = computed(() => d3.range(G * G).map((i) => {
  const c = [i % G, Math.floor(i / G)], ps = inCell(c)
  const mx = d3.mean(ps, q => q.vx) ?? 0, my = d3.mean(ps, q => q.vy) ?? 0
  return { c, n: ps.length, mx, my }
}))
const nMax = computed(() => d3.max(cells.value, d => d.n) ?? 1)

// ---- optional motion (micro only, never in print mode) ----
const live = ref<P[]>(P0.map(q => ({ ...q })))
let raf = 0, last = 0
function step(now: number) {
  const dt = Math.min(0.05, (now - (last || now)) / 1000) * 0.12; last = now
  const ps = live.value, rad = 0.012
  for (const q of ps) {
    q.x += q.vx * dt; q.y += q.vy * dt
    if (q.x < rad || q.x > 1 - rad) { q.vx *= -1; q.x = Math.min(1 - rad, Math.max(rad, q.x)) }
    if (q.y < rad || q.y > 1 - rad) { q.vy *= -1; q.y = Math.min(1 - rad, Math.max(rad, q.y)) }
  }
  for (let i = 0; i < ps.length; i++) for (let j = i + 1; j < ps.length; j++) { // equal-mass elastic collisions
    const a = ps[i], b = ps[j], dx = b.x - a.x, dy = b.y - a.y, d2 = dx * dx + dy * dy
    if (d2 > 4 * rad * rad || d2 === 0) continue
    const rv = (b.vx - a.vx) * dx + (b.vy - a.vy) * dy
    if (rv >= 0) continue
    const k = rv / d2; a.vx += k * dx; a.vy += k * dy; b.vx -= k * dx; b.vy -= k * dy
  }
  live.value = [...ps]
  raf = requestAnimationFrame(step)
}
const moving = computed(() => p.animate && p.view === 'micro' && !isPrintMode.value)
function sync() {
  cancelAnimationFrame(raf); last = 0
  if (moving.value) raf = requestAnimationFrame(step)
  else live.value = P0.map(q => ({ ...q }))
}
onMounted(sync); watch(moving, sync); onBeforeUnmount(() => cancelAnimationFrame(raf))
const pts = computed(() => (p.view === 'micro' ? live.value : P0))
const tagged = computed(() => pts.value[TAG])
</script>

<template>
  <div class="gb">
    <svg :viewBox="`-4 -4 ${B + 8} ${B + 8}`" :width="B + 8" :height="B + 8" class="box">
      <defs>
        <marker id="p4g-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="context-stroke" /></marker>
      </defs>
      <!-- macro: density + mean velocity -->
      <g v-if="view === 'macro'">
        <rect v-for="d in cells" :key="`d${d.c}`" :x="X(d.c[0] / G)" :y="Y((d.c[1] + 1) / G)" :width="cw" :height="cw"
              :fill="d3.interpolateBlues(0.08 + 0.72 * d.n / nMax)" />
        <line v-for="d in cells" :key="`u${d.c}`" :x1="X((d.c[0] + 0.5) / G) - d.mx * AR * 0.9" :y1="Y((d.c[1] + 0.5) / G) + d.my * AR * 0.9"
              :x2="X((d.c[0] + 0.5) / G) + d.mx * AR * 0.9" :y2="Y((d.c[1] + 0.5) / G) - d.my * AR * 0.9"
              stroke="var(--navy)" stroke-width="2.2" marker-end="url(#p4g-a)" />
      </g>
      <!-- cell grid -->
      <g v-if="view !== 'micro'">
        <line v-for="i in G - 1" :key="`gx${i}`" :x1="i * cw" :x2="i * cw" y1="0" :y2="B" stroke="var(--fg-muted)" stroke-dasharray="3 3" stroke-width="0.8" />
        <line v-for="i in G - 1" :key="`gy${i}`" :y1="i * cw" :y2="i * cw" x1="0" :x2="B" stroke="var(--fg-muted)" stroke-dasharray="3 3" stroke-width="0.8" />
      </g>
      <!-- molecules -->
      <g v-if="view !== 'macro'" :opacity="view === 'meso' ? 0.22 : 1">
        <circle v-for="(q, i) in pts" :key="i" :cx="X(q.x)" :cy="Y(q.y)" r="3.1" fill="#5b6675" />
      </g>
      <!-- meso: velocity arrows of molecules inside cells 1–3 -->
      <g v-if="view === 'meso'">
        <template v-for="(c, k) in (dist ? CELLS : [CELLS[0]])" :key="`m${k}`">
          <g v-for="(q, i) in inCell(c)" :key="i">
            <circle :cx="X(q.x)" :cy="Y(q.y)" r="2.6" fill="var(--c-focus)" />
            <line :x1="X(q.x)" :y1="Y(q.y)" :x2="X(q.x) + q.vx * AR" :y2="Y(q.y) - q.vy * AR" stroke="var(--c-focus)" stroke-width="1.3" marker-end="url(#p4g-a)" />
          </g>
          <rect v-if="k > 0" :x="X(c[0] / G)" :y="Y((c[1] + 1) / G)" :width="cw" :height="cw" fill="none" stroke="var(--fg-muted)" stroke-width="1.6" />
          <text :x="X(c[0] / G) + 4" :y="Y((c[1] + 1) / G) + 13" class="cn">{{ k + 1 }}</text>
        </template>
      </g>
      <!-- micro: tagged molecule -->
      <g v-if="view === 'micro' && tag">
        <line :x1="0" :y1="B" :x2="X(tagged.x)" :y2="Y(tagged.y)" stroke="var(--fg-muted)" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#p4g-a)" />
        <line :x1="X(tagged.x)" :y1="Y(tagged.y)" :x2="X(tagged.x) + tagged.vx * cw * 0.55" :y2="Y(tagged.y) - tagged.vy * cw * 0.55"
              stroke="var(--c-focus)" stroke-width="2.4" marker-end="url(#p4g-a)" />
        <circle :cx="X(tagged.x)" :cy="Y(tagged.y)" r="5.5" fill="var(--c-focus)" stroke="#fff" stroke-width="1.5" />
        <text :x="X(tagged.x) / 2 - 18" :y="(B + Y(tagged.y)) / 2" class="p4g-ml" fill="var(--fg-muted)">rᵢ</text>
        <text :x="X(tagged.x) + tagged.vx * cw * 0.55 + 4" :y="Y(tagged.y) - tagged.vy * cw * 0.55 - 4" class="p4g-ml" fill="var(--c-focus)">vᵢ</text>
      </g>
      <!-- observation cell -->
      <rect v-if="cell" :x="X(CELLS[0][0] / G)" :y="Y((CELLS[0][1] + 1) / G)" :width="cw" :height="cw" fill="none" stroke="var(--c-focus)" stroke-width="2.6" />
      <rect x="0" y="0" :width="B" :height="B" fill="none" stroke="var(--navy)" stroke-width="2" />
    </svg>
    <!-- local velocity distributions -->
    <div v-if="view === 'meso' && dist" class="dists">
      <div v-for="(c, k) in CELLS" :key="k" class="dd">
        <svg viewBox="-34 -34 68 68" width="64" height="64">
          <circle r="31" fill="none" stroke="var(--rule)" />
          <line x1="-31" x2="31" stroke="var(--rule)" /><line y1="-31" y2="31" stroke="var(--rule)" />
          <line v-for="(q, i) in inCell(c)" :key="i" x1="0" y1="0" :x2="q.vx * 20" :y2="-q.vy * 20" stroke="var(--c-focus)" stroke-width="1.3" marker-end="url(#p4g-a)" />
        </svg>
        <div class="dl"><Tex :e="`f(\\mathbf x_${k + 1},\\mathbf v)`" /></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.gb { display: flex; flex-direction: column; align-items: center; gap: 2px; }
.box { display: block; overflow: visible; }
.cn { font-size: 11px; font-weight: 700; fill: var(--fg-muted); }
.p4g-ml { font-size: 15px; font-weight: 700; font-style: italic; paint-order: stroke; stroke: #fff; stroke-width: 3px; }
.dists { display: flex; gap: 14px; }
.dd { display: flex; flex-direction: column; align-items: center; font-size: 12px; }
.dl { margin-top: -2px; }
</style>
