<!--
  Exponential-decay chart shared by slide 43 (vector field vs flow map) and slides 67/69 (same curve, reused).
  u(t) = y0 · 2^(−t / half), default 20 K halving every 1 min.
  All overlays are props, so the picture is a pure function of the props (click-state contract).
    curve        draw u(t) on [curveFrom, curveTo]           curveColor: CSS color, curveDash
    points       [{ t, kind }]  kind: 'obs' teal ● | 'truth' black ● | 'now' teal ● (big) | 'future' magenta ○ (big)
    tangentAt    short tangent at t, with tangentLabel        tangentDim: fade it
    tangentLabelOffset  [dx, dy] of the label from the point (default up-right, above the Δt guide line)
    drop         { t0, t1, label }: Δt bracket t0→t1 and a vertical arrow at t1 from u(t0) down to u(t1)
    dropColor    color of the drop arrow + label (default magenta)
    labels       show axis names, units and tick numbers (false hides them all, slide 67 ①–③)
-->
<script setup lang="ts">
import { computed } from 'vue'
import * as d3 from 'd3'

type Pt = { t: number, kind: 'obs' | 'truth' | 'now' | 'future' }
const p = withDefaults(defineProps<{
  width?: number
  height?: number
  xMax?: number
  yMax?: number
  y0?: number
  half?: number
  labels?: boolean
  xLabel?: string
  yLabel?: string
  xTicks?: number[]
  yTicks?: number[]
  curve?: boolean
  curveFrom?: number
  curveTo?: number
  curveColor?: string
  curveDash?: boolean
  points?: Pt[]
  tangentAt?: number | null
  tangentLabel?: string
  tangentDim?: boolean
  tangentLabelOffset?: [number, number]
  drop?: { t0: number, t1: number, label?: string } | null
  dropColor?: string
}>(), {
  width: 520, height: 300, xMax: 4, yMax: 24, y0: 20, half: 1,
  labels: true, xLabel: 'Time (min)', yLabel: 'Temperature difference (K)',
  curve: true, curveFrom: 0, curveColor: 'var(--fg)', curveDash: false,
  points: () => [], tangentAt: null, tangentLabel: '', tangentDim: false, tangentLabelOffset: () => [12, -12], drop: null, dropColor: 'var(--c-learned)',
})

const M = { l: 62, r: 16, t: 14, b: 46 }
const x = computed(() => d3.scaleLinear([0, p.xMax], [M.l, p.width - M.r]))
const y = computed(() => d3.scaleLinear([0, p.yMax], [p.height - M.b, M.t]))
const u = (t: number) => p.y0 * 2 ** (-t / p.half)
const k = computed(() => Math.LN2 / p.half)

const path = computed(() => {
  const to = p.curveTo ?? p.xMax
  return d3.line()(d3.range(0, 201).map((i) => {
    const t = p.curveFrom + (to - p.curveFrom) * i / 200
    return [x.value(t), y.value(u(t))] as [number, number]
  }))
})
const xt = computed(() => p.xTicks ?? d3.range(0, p.xMax + 1e-9, 1))
const yt = computed(() => p.yTicks ?? [0, 5, 10, 15, 20])

// tangent: slope du/dt = −k u, drawn ±0.45 in t around the point
const tangent = computed(() => {
  if (p.tangentAt == null) return null
  const t = p.tangentAt, s = -k.value * u(t), h = 0.4, a = Math.max(0, t - h)
  return { x1: x.value(a), y1: y.value(u(t) + s * (a - t)), x2: x.value(t + h), y2: y.value(u(t) + s * h), lx: x.value(t) + p.tangentLabelOffset[0], ly: y.value(u(t)) + p.tangentLabelOffset[1] }
})
const dropG = computed(() => {
  if (!p.drop) return null
  const { t0, t1 } = p.drop
  return { x0: x.value(t0), x1: x.value(t1), ya: y.value(u(t0)), yb: y.value(u(t1)), yb2: y.value(0) + 0 }
})
</script>

<template>
  <svg :viewBox="`0 0 ${width} ${height}`" :width="width" :height="height" class="cc">
    <defs>
      <marker id="cc-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M0,0L10,5L0,10z" :fill="dropColor" />
      </marker>
    </defs>
    <!-- axes -->
    <line :x1="M.l" :x2="width - M.r" :y1="y(0)" :y2="y(0)" class="ax" />
    <line :x1="M.l" :x2="M.l" :y1="y(0)" :y2="M.t" class="ax" />
    <template v-if="labels">
      <g v-for="t in xt" :key="`x${t}`">
        <line :x1="x(t)" :x2="x(t)" :y1="y(0)" :y2="y(0) + 5" class="ax" />
        <text :x="x(t)" :y="y(0) + 19" text-anchor="middle" class="tk">{{ t }}</text>
      </g>
      <g v-for="v in yt" :key="`y${v}`">
        <line :x1="M.l - 5" :x2="M.l" :y1="y(v)" :y2="y(v)" class="ax" />
        <text :x="M.l - 9" :y="y(v) + 4.5" text-anchor="end" class="tk">{{ v }}</text>
      </g>
      <text :x="(M.l + width - M.r) / 2" :y="height - 6" text-anchor="middle" class="al">{{ xLabel }}</text>
      <text :transform="`translate(15,${(M.t + y(0)) / 2}) rotate(-90)`" text-anchor="middle" class="al">{{ yLabel }}</text>
    </template>

    <path v-if="curve" :d="path" fill="none" :stroke="curveColor" stroke-width="2.6" :stroke-dasharray="curveDash ? '7 5' : undefined" />

    <!-- tangent (vector field) -->
    <g v-if="tangent" class="fade" :style="{ opacity: tangentDim ? 0.18 : 1 }">
      <line :x1="tangent.x1" :y1="tangent.y1" :x2="tangent.x2" :y2="tangent.y2" stroke="var(--c-field)" stroke-width="2.4" />
      <text :x="tangent.lx" :y="tangent.ly" class="lb" fill="var(--c-field)">{{ tangentLabel }}</text>
    </g>

    <!-- finite-time drop (flow map) -->
    <g v-if="dropG">
      <line :x1="dropG.x0" :x2="dropG.x1" :y1="dropG.ya" :y2="dropG.ya" stroke="var(--fg-muted)" stroke-dasharray="3 3" />
      <line :x1="dropG.x1" :x2="dropG.x1" :y1="dropG.ya" :y2="dropG.yb - 7" :stroke="dropColor" stroke-width="2.6" marker-end="url(#cc-ar)" />
      <text :x="dropG.x1 + 8" :y="(dropG.ya + dropG.yb) / 2 + 5" class="lb" :fill="dropColor">{{ drop?.label }}</text>
      <path :d="`M${dropG.x0},${y(0) - 10} v6 H${dropG.x1} v-6`" fill="none" stroke="var(--fg-muted)" />
      <text :x="(dropG.x0 + dropG.x1) / 2" :y="y(0) - 14" text-anchor="middle" class="tk">Δt = 1 min</text>
    </g>

    <!-- points -->
    <g v-for="(q, i) in points" :key="`p${i}`">
      <circle v-if="q.kind === 'obs'" :cx="x(q.t)" :cy="y(u(q.t))" r="4.5" fill="var(--c-field)" />
      <circle v-else-if="q.kind === 'truth'" :cx="x(q.t)" :cy="y(u(q.t))" r="3.6" fill="var(--fg)" />
      <circle v-else-if="q.kind === 'now'" :cx="x(q.t)" :cy="y(u(q.t))" r="7" fill="var(--c-field)" stroke="#fff" stroke-width="2" />
      <circle v-else :cx="x(q.t)" :cy="y(u(q.t))" r="7" fill="#fff" stroke="var(--c-learned)" stroke-width="2.6" />
    </g>
    <slot :x="x" :y="y" :u="u" />
  </svg>
</template>

<style scoped>
.cc { display: block; overflow: visible; }
.ax { stroke: var(--fg-muted); stroke-width: 1.2; }
.tk { font-size: 12.5px; fill: var(--fg-muted); }
.al { font-size: 14px; fill: var(--fg); font-weight: 600; }
.lb { font-size: 14.5px; font-weight: 700; paint-order: stroke; stroke: #fff; stroke-width: 4px; }
.fade { transition: opacity var(--t-fast); }
</style>
