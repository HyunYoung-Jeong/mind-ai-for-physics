<!--
  Slide 70. The same 5 × 4 rectangular lattice graph G = (V, E), read as mathematics or as three physical models.
    mode   'plain' | 'ising' (spins black / white) | 'temp' (temperature colours) | 'spring' (masses + springs)
    hlV / hlE   highlight all vertices / all edges     path   highlight one path between two distant vertices
    vtx    highlight the vertex VI (same position in every copy)     edge   highlight the edge VI–VJ
  Vertex positions and neighbours never change between modes.
-->
<script setup lang="ts">
import { computed } from 'vue'
import * as d3 from 'd3'

const p = withDefaults(defineProps<{ mode?: 'plain' | 'ising' | 'temp' | 'spring', hlV?: boolean, hlE?: boolean, path?: boolean, vtx?: boolean, edge?: boolean, s?: number }>(),
  { mode: 'plain', hlV: false, hlE: false, path: false, vtx: false, edge: false, s: 56 })

const C = 5, R = 4, pad = 18
const W = computed(() => (C - 1) * p.s + 2 * pad)
const H = computed(() => (R - 1) * p.s + 2 * pad)
const V = d3.range(R).flatMap(r => d3.range(C).map(c => ({ c, r, id: r * C + c })))
const E = V.flatMap(v => [v.c < C - 1 ? [v.id, v.id + 1] : null, v.r < R - 1 ? [v.id, v.id + C] : null].filter(Boolean) as number[][])
const VI = 1 * C + 2, VJ = VI + 1 // highlighted vertex and its right neighbour
const DISP = [18, -12] // displacement of mass VI (spring mode)
const pos = (id: number, moved = true) => {
  const v = V[id]
  const d = moved && p.mode === 'spring' && id === VI ? DISP : [0, 0]
  return [pad + v.c * p.s + d[0], pad + v.r * p.s + d[1]]
}
// path from bottom-left to top-right corner
const PATH = [15, 16, 17, 12, 13, 8, 9, 4]
const onPath = (a: number, b: number) => PATH.some((v, i) => i > 0 && ((PATH[i - 1] === a && v === b) || (PATH[i - 1] === b && v === a)))
const isHlEdge = (a: number, b: number) => p.edge && a === VI && b === VJ

const SPIN = '1101000110100101100101100'.split('') // illustrative spin pattern, row-major (20 used)
const temp = (id: number) => { const v = V[id]; return 1 - Math.hypot(v.c - 0.6, v.r - 0.8) / 4.6 }
const tcol = (id: number) => d3.interpolateRdYlBu(1 - temp(id))

function spring(a: number[], b: number[]) {
  const n = 6, dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, amp = 3.5
  const pts = [a, [a[0] + ux * 9, a[1] + uy * 9]]
  for (let i = 0; i < n; i++) {
    const t = 9 + (L - 18) * (i + 0.5) / n, sgn = i % 2 ? -1 : 1
    pts.push([a[0] + ux * t - uy * amp * sgn, a[1] + uy * t + ux * amp * sgn])
  }
  pts.push([b[0] - ux * 9, b[1] - uy * 9], b)
  return d3.line()(pts as [number, number][])!
}
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H" class="lat">
    <defs>
      <marker id="p4l-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--fg)" /></marker>
    </defs>
    <!-- edges -->
    <g v-for="[a, b] in E" :key="`${a}-${b}`">
      <line v-if="isHlEdge(a, b) || (path && onPath(a, b)) || hlE" :x1="pos(a)[0]" :y1="pos(a)[1]" :x2="pos(b)[0]" :y2="pos(b)[1]"
            stroke="var(--c-focus)" stroke-opacity="0.35" stroke-width="11" stroke-linecap="round" />
      <path v-if="mode === 'spring'" :d="spring(pos(a), pos(b))" fill="none" stroke="var(--fg-muted)" stroke-width="1.4" />
      <line v-else :x1="pos(a)[0]" :y1="pos(a)[1]" :x2="pos(b)[0]" :y2="pos(b)[1]"
            :stroke="(path && onPath(a, b)) || hlE || isHlEdge(a, b) ? 'var(--c-focus)' : 'var(--fg-muted)'" stroke-width="2" />
    </g>
    <!-- equilibrium position + displacement arrow -->
    <g v-if="mode === 'spring'">
      <circle :cx="pos(VI, false)[0]" :cy="pos(VI, false)[1]" r="8" fill="none" stroke="var(--fg-muted)" stroke-dasharray="2 2" />
    </g>
    <!-- vertices -->
    <g v-for="v in V" :key="v.id">
      <circle v-if="(vtx && v.id === VI) || hlV || (path && PATH.includes(v.id))" :cx="pos(v.id)[0]" :cy="pos(v.id)[1]" r="14"
              fill="var(--c-focus)" fill-opacity="0.28" />
      <circle v-if="mode === 'plain'" :cx="pos(v.id)[0]" :cy="pos(v.id)[1]" r="6.5"
              :fill="hlV || (path && PATH.includes(v.id)) ? 'var(--c-focus)' : 'var(--navy)'" />
      <circle v-else-if="mode === 'ising'" :cx="pos(v.id)[0]" :cy="pos(v.id)[1]" r="9" :fill="SPIN[v.id] === '1' ? '#18252e' : '#fff'" stroke="#18252e" stroke-width="1.6" />
      <circle v-else-if="mode === 'temp'" :cx="pos(v.id)[0]" :cy="pos(v.id)[1]" r="9" :fill="tcol(v.id)" stroke="var(--fg-muted)" stroke-width="1" />
      <circle v-else :cx="pos(v.id)[0]" :cy="pos(v.id)[1]" r="8" fill="#5b6675" />
    </g>
    <line v-if="mode === 'spring'" :x1="pos(VI, false)[0]" :y1="pos(VI, false)[1]" :x2="pos(VI)[0] - 1" :y2="pos(VI)[1] + 1"
          stroke="var(--fg)" stroke-width="2" marker-end="url(#p4l-ar)" />
  </svg>
</template>

<style scoped>
.lat { display: block; overflow: visible; }
</style>
