<!--
  Compact learning curve from a REAL training run (data/demos/*.json, written by experiments/*.py).
  x = optimizer (training) step, never physical time. y = the shared evaluation metric, log scale.
  series: [{ label, color, pts: [[step, value], ...], dash? }]
-->
<script setup lang="ts">
import { computed } from 'vue'
import * as d3 from 'd3'

const props = withDefaults(defineProps<{
  series: { label: string, color: string, pts: number[][], dash?: boolean }[]
  ylabel: string
  width?: number
  height?: number
}>(), { width: 260, height: 150 })

const M = { l: 40, r: 8, t: 8, b: 30 }
const all = computed(() => props.series.flatMap(s => s.pts))
const x = computed(() => d3.scaleLinear([0, d3.max(all.value, p => p[0])!], [M.l, props.width - M.r]))
const y = computed(() => {
  const lo = d3.min(all.value, p => p[1])!, hi = d3.max(all.value, p => p[1])!
  return d3.scaleLog([10 ** Math.floor(Math.log10(lo)), 10 ** Math.ceil(Math.log10(hi))], [props.height - M.b, M.t])
})
const yt = computed(() => {
  const [a, b] = y.value.domain()
  return d3.range(Math.round(Math.log10(a)), Math.round(Math.log10(b)) + 1).map(e => 10 ** e)
})
const xt = computed(() => x.value.ticks(3))
const path = (pts: number[][]) => d3.line()(pts.map(p => [x.value(p[0]), y.value(p[1])] as [number, number]))
const fmtStep = (v: number) => (v >= 1000 ? `${v / 1000}k` : String(v))
const fmtY = (v: number) => (v >= 1 ? String(v) : `10${'⁻'}${String(-Math.log10(v)).replace(/\d/g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[+d])}`)
</script>

<template>
  <svg :viewBox="`0 0 ${width} ${height}`" :width="width" :height="height" class="lc">
    <g v-for="v in yt" :key="v">
      <line :x1="M.l" :x2="width - M.r" :y1="y(v)" :y2="y(v)" stroke="var(--grid)" class="is-grid" />
      <text :x="M.l - 4" :y="y(v) + 4" text-anchor="end">{{ fmtY(v) }}</text>
    </g>
    <text v-for="v in xt" :key="`x${v}`" :x="x(v)" :y="height - M.b + 13" text-anchor="middle">{{ fmtStep(v) }}</text>
    <text :x="(M.l + width - M.r) / 2" :y="height - 3" text-anchor="middle" class="ax">training step</text>
    <text :x="10" :y="(M.t + height - M.b) / 2" text-anchor="middle" class="ax" :transform="`rotate(-90 10 ${(M.t + height - M.b) / 2})`">{{ ylabel }}</text>
    <path v-for="s in series" :key="s.label" :d="path(s.pts)" fill="none" :stroke="s.color" stroke-width="2" :stroke-dasharray="s.dash ? '4 3' : undefined" />
  </svg>
</template>

<style scoped>
.lc text { font-size: 10.5px; fill: var(--fg-muted); font-variant-numeric: tabular-nums; }
.lc .ax { font-size: 11px; }
</style>
