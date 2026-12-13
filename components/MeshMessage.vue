<!--
  The plate with a hole / flow around a cylinder on one seeded triangular mesh (utils/mesh.ts). SCHEMATIC.
  state:
    plain   mesh only                     fem     FEM: node j, its triangles (support of φ_j)
    grid    regular Cartesian grid with a staircase hole (the true boundary dashed)
    select  node i + its neighbours and edges        zoom   zoom on i: two edges of different length (Case A / B)
    node    node i only                    edge    node i + one neighbour j + edge e_ij
    msg1    message along one edge j → i   msgall  messages from every neighbour
    agg     messages summed at i           hop1..hop3  receptive field after 1..3 message-passing rounds
  label: text inside the hole ('' = none). flow: draw the inflow arrow (CylinderFlow).
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useNav } from '@slidev/client'
import { useTransition, TransitionPresets } from '@vueuse/core'
import * as d3 from 'd3'
import { W, H, OB, pts, tris, edges, nbr, I, hop, NEAR, FAR, J, patch, holeBoundary } from '../utils/mesh'

const props = withDefaults(defineProps<{ state?: string, label?: string, flow?: boolean, width?: number }>(), { state: 'plain', label: '', flow: false, width: W })
const { isPrintMode } = useNav()
const st = computed(() => props.state)
const nbrs = [...nbr[I]]
const J2 = NEAR // neighbour j used on the "edge" / "msg1" states
const graphOn = computed(() => !['plain', 'fem', 'grid'].includes(st.value))
const hopN = computed(() => (st.value.startsWith('hop') ? Number(st.value.slice(3)) : 0))

// zoom: tween the viewBox (parameter, not geometry)
const zoomTarget = computed(() => (st.value === 'zoom' ? 1 : 0))
const z = useTransition(zoomTarget, { duration: 700, easing: TransitionPresets.easeInOutCubic, disabled: isPrintMode })
const vb = computed(() => {
  const [cx, cy] = pts[I], zw = 170, zh = zw * H / W
  const k = z.value
  const x0 = k * (cx - zw / 2), y0 = k * (cy - zh / 2 + 6)
  return `${x0} ${y0} ${W + k * (zw - W)} ${H + k * (zh - H)}`
})
const sc = computed(() => 1 + z.value * (W / 170 - 1)) // keep strokes/text constant while zoomed

// FEM patch outline
const patchColor = 'var(--c-learned)'
// Cartesian grid with a staircase hole
const N = 28, cell = W / N, NY = Math.round(H / cell)
const gridCells = d3.range(N * NY).map(k => ({ i: k % N, j: Math.floor(k / N) }))
  .filter(({ i, j }) => Math.hypot((i + 0.5) * cell - OB.x, (j + 0.5) * cell * (H / (NY * cell)) - OB.y) >= OB.r)
const cellH = H / NY
const hole = holeBoundary().map(p => p.join(',')).join(' ')

const hopFill = (h: number) => (h === 0 ? 'var(--c-focus)' : 'var(--c-learned)')
const hopOp = (h: number) => (h > hopN.value ? 0 : h === hopN.value ? 0.85 : 0.3)
const msgPath = (j: number) => {
  const [x1, y1] = pts[j], [x2, y2] = pts[I], f = 0.74
  return `M${x1},${y1} L${x1 + (x2 - x1) * f},${y1 + (y2 - y1) * f}`
}
// Case A / Case B labels: placed on the side of each edge that points away from node i
const zoomCases = [{ j: NEAR, name: 'Case A', d: '1 cm', g: '10 K/cm' }, { j: FAR, name: 'Case B', d: '2 cm', g: '5 K/cm' }].map((c) => {
  const vx = pts[c.j][0] - pts[I][0], vy = pts[c.j][1] - pts[I][1], n = Math.hypot(vx, vy)
  const right = vx >= 0
  return { ...c, anchor: right ? 'start' : 'end', dx: right ? 10 : -10, dy: vy >= 0 ? 22 : -12, ex: (-vy / n) * 16 * (right ? -1 : 1) + (right ? 6 : -6), ey: (vx / n) * 16 * (right ? -1 : 1) - 6 }
})
const mid = (p: number, q: number) => [(pts[p][0] + pts[q][0]) / 2, (pts[p][1] + pts[q][1]) / 2]
</script>

<template>
  <svg :viewBox="vb" :width="width" :height="width * H / W" class="mm">
    <defs>
      <marker id="mm-a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-learned)" /></marker>
      <marker id="mm-f" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--fg-muted)" /></marker>
      <clipPath id="mm-clip"><rect x="0" y="0" :width="W" :height="H" /></clipPath>
    </defs>
    <rect x="0" y="0" :width="W" :height="H" fill="none" stroke="var(--fg-muted)" stroke-width="1.2" />

    <!-- regular grid -->
    <g v-if="st === 'grid'">
      <rect v-for="(c, k) in gridCells" :key="k" :x="c.i * cell" :y="c.j * cellH" :width="cell" :height="cellH"
            fill="color-mix(in srgb, var(--c-field) 10%, white)" stroke="var(--c-field)" stroke-width="0.6" />
      <polygon :points="hole" fill="none" stroke="var(--c-focus)" stroke-width="2.5" stroke-dasharray="6 4" />
    </g>

    <!-- triangular mesh -->
    <g v-else clip-path="url(#mm-clip)">
      <g v-if="hopN">
        <circle v-for="[n, h] in [...hop.entries()]" :key="`h${n}`" :cx="pts[n][0]" :cy="pts[n][1]" r="10"
                :fill="hopFill(h)" :opacity="hopOp(h)" class="layer" />
      </g>
      <polygon v-for="(t, k) in (st === 'fem' ? patch : [])" :key="`pt${k}`" :points="t.map(p => pts[p].join(',')).join(' ')"
               :fill="patchColor" fill-opacity="0.28" />
      <line v-for="([p, q], k) in edges" :key="k" :x1="pts[p][0]" :y1="pts[p][1]" :x2="pts[q][0]" :y2="pts[q][1]"
            stroke="var(--c-field)" :stroke-width="1 / sc" :opacity="graphOn || st === 'fem' ? 0.32 : 0.6" />
      <polygon :points="hole" fill="#eef1f4" stroke="var(--fg-muted)" stroke-width="1.5" />
      <circle v-for="(p, k) in pts" :key="`p${k}`" :cx="p[0]" :cy="p[1]" :r="1.8 / sc" fill="var(--c-field)" :opacity="graphOn ? 0.45 : 0.8" />
    </g>
    <text v-if="label" :x="OB.x" :y="OB.y + 5" text-anchor="middle" class="sm muted">{{ label }}</text>
    <g v-if="flow">
      <path :d="`M14,${H / 2 - 40} l34,0`" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mm-f)" />
      <path :d="`M14,${H / 2 + 40} l34,0`" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mm-f)" />
      <text x="14" :y="H / 2 - 50" class="sm muted halo">inflow</text>
    </g>

    <!-- FEM node j -->
    <g v-if="st === 'fem'">
      <polygon v-for="(t, k) in patch" :key="`po${k}`" :points="t.map(p => pts[p].join(',')).join(' ')" fill="none" :stroke="patchColor" stroke-width="1.6" />
      <circle :cx="pts[J][0]" :cy="pts[J][1]" r="6" fill="var(--c-learned)" stroke="#fff" stroke-width="1.5" />
      <text :x="pts[J][0] + 9" :y="pts[J][1] - 9" class="lb c-learned halo">j</text>
    </g>

    <!-- graph states -->
    <g v-if="['select', 'msgall', 'agg'].includes(st)">
      <line v-for="j in nbrs" :key="`e${j}`" :x1="pts[j][0]" :y1="pts[j][1]" :x2="pts[I][0]" :y2="pts[I][1]" stroke="var(--c-field)" stroke-width="2.2" />
      <circle v-for="j in nbrs" :key="`n${j}`" :cx="pts[j][0]" :cy="pts[j][1]" r="5" fill="#fff" stroke="var(--c-field)" stroke-width="2" />
    </g>
    <g v-if="st === 'edge' || st === 'msg1'">
      <line :x1="pts[J2][0]" :y1="pts[J2][1]" :x2="pts[I][0]" :y2="pts[I][1]" stroke="var(--c-physics)" stroke-width="3" />
      <circle :cx="pts[J2][0]" :cy="pts[J2][1]" r="6" fill="#fff" stroke="var(--c-field)" stroke-width="2.5" />
      <text :x="pts[J2][0]" :y="pts[J2][1] - 11" text-anchor="middle" class="lb c-field halo">j</text>
      <text v-if="st === 'edge'" :x="mid(I, J2)[0] - 8" :y="mid(I, J2)[1] + 14" text-anchor="end" class="sm c-physics halo" font-weight="700">e<tspan dy="4" style="font-size: 10px">ij</tspan></text>
    </g>
    <g v-if="st === 'zoom'">
      <template v-for="(c, k) in zoomCases" :key="`z${k}`">
        <line :x1="pts[c.j][0]" :y1="pts[c.j][1]" :x2="pts[I][0]" :y2="pts[I][1]" stroke="var(--c-physics)" stroke-width="3" vector-effect="non-scaling-stroke" />
        <circle :cx="pts[c.j][0]" :cy="pts[c.j][1]" :r="7 / sc" fill="#fff" stroke="var(--c-field)" :stroke-width="2.5 / sc" />
        <text :x="pts[c.j][0] + c.dx / sc" :y="pts[c.j][1] + c.dy / sc" :text-anchor="c.anchor" :style="{ fontSize: `${15 / sc}px`, strokeWidth: `${4 / sc}px` }" class="zt halo">
          <tspan class="c-field" font-weight="700">T<tspan :style="{ fontSize: `${10 / sc}px` }" :dy="4 / sc">i</tspan><tspan :dy="-4 / sc"> + 10 K</tspan></tspan>
        </text>
        <text :x="(pts[c.j][0] + pts[I][0]) / 2 + c.ex / sc" :y="(pts[c.j][1] + pts[I][1]) / 2 + c.ey / sc" :text-anchor="c.anchor" :style="{ fontSize: `${15 / sc}px`, strokeWidth: `${4 / sc}px` }" class="zt halo">
          <tspan font-weight="700" class="c-physics">{{ c.name }}</tspan><tspan :x="(pts[c.j][0] + pts[I][0]) / 2 + c.ex / sc" :dy="18 / sc">{{ c.d }} → {{ c.g }}</tspan>
        </text>
      </template>
      <text :x="pts[I][0] + 12 / sc" :y="pts[I][1] + 20 / sc" :style="{ fontSize: `${15 / sc}px`, strokeWidth: `${4 / sc}px` }" class="zt c-focus halo" font-weight="700">T<tspan :style="{ fontSize: `${10 / sc}px` }" :dy="4 / sc">i</tspan></text>
    </g>
    <g v-if="st === 'msg1'">
      <path :d="msgPath(J2)" stroke="var(--c-learned)" stroke-width="3.5" marker-end="url(#mm-a)" />
    </g>
    <g v-if="st === 'msgall' || st === 'agg'">
      <path v-for="j in nbrs" :key="`m${j}`" :d="msgPath(j)" stroke="var(--c-learned)" stroke-width="3" marker-end="url(#mm-a)" />
      <circle v-if="st === 'agg'" :cx="pts[I][0]" :cy="pts[I][1]" r="15" fill="none" stroke="var(--c-learned)" stroke-width="2.5" />
    </g>
    <g v-if="graphOn">
      <circle :cx="pts[I][0]" :cy="pts[I][1]" :r="8 / sc" fill="var(--c-focus)" stroke="#fff" :stroke-width="2 / sc" />
      <text v-if="st !== 'zoom'" :x="pts[I][0] + 11" :y="pts[I][1] + 5" class="lb c-focus halo">i</text>
    </g>
  </svg>
</template>

<style scoped>
.mm { display: block; overflow: hidden; }
.zt { fill: var(--fg); }
.sm { font-size: 14px; } .lb { font-size: 17px; font-weight: 700; font-style: italic; }
.sm.muted { fill: var(--fg-muted); } .c-learned { fill: var(--c-learned); } .c-focus { fill: var(--c-focus); }
.c-field { fill: var(--c-field); } .c-physics { fill: var(--c-physics); }
.halo { paint-order: stroke; stroke: #fff; stroke-width: 4px; stroke-linejoin: round; }
</style>
