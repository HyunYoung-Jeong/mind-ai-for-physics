<!--
  PINN concept on the heated rod (ends held at 0) and its space–time domain.
  step (prop, defaults to $clicks):  0 rod + initial temperature g(x), empty (t, x) domain
                   1 one query point (t, x) → the network (drawn on the slide)
                   2 collocation points (where the residual is evaluated) + IC / BC edges
                   4 domain filled with the EXACT solution = the target a trained PINN must match
  The heatmap is the exact sine-series solution (utils/heat.ts), not a trained network.
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import * as d3 from 'd3'
import { bump, fromCoeffs, samples, sineCoeffs } from '../utils/heat'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const T_MAX = 0.06
const g = bump(0.5, 0.09)
const b = sineCoeffs(g, 60)

const W = 400, H = 330
const x = d3.scaleLinear([0, 1], [46, W - 14])
const yt = d3.scaleLinear([0, T_MAX], [H - 34, 92])          // domain: t upward
const color = (v: number) => d3.interpolateInferno(0.08 + 0.9 * Math.max(0, Math.min(1, v)))

// domain heatmap, rendered once to an image (deterministic, export-safe)
const heat = (() => {
  if (typeof document === 'undefined') return ''
  const nx = 120, nt = 70
  const c = document.createElement('canvas'); c.width = nx; c.height = nt
  const ctx = c.getContext('2d')!
  for (let j = 0; j < nt; j++) {
    const t = T_MAX * (1 - j / (nt - 1))
    const u = fromCoeffs(b, t)
    for (let i = 0; i < nx; i++) { ctx.fillStyle = color(u(i / (nx - 1))); ctx.fillRect(i, j, 1, 1) }
  }
  return c.toDataURL()
})()

const rod = samples(g, 60)
const rng = d3.randomLcg(7)
const colloc = Array.from({ length: 46 }, () => [0.04 + 0.92 * rng(), T_MAX * (0.05 + 0.92 * rng())])
const q = [0.32, 0.028] // the query point shown at step 1: [x, t]
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
    <!-- rod at t = 0 -->
    <g>
      <rect v-for="([xx, v], i) in rod" :key="i" :x="x(xx) - 3.5" y="22" width="7.6" height="26" :fill="color(v)" />
      <rect :x="x(0) - 14" y="18" width="12" height="34" rx="2" fill="var(--c-field)" />
      <rect :x="x(1) + 2" y="18" width="12" height="34" rx="2" fill="var(--c-field)" />
      <text :x="x(0) - 8" y="66" text-anchor="middle" class="sm c-field">0°</text>
      <text :x="x(1) + 8" y="66" text-anchor="middle" class="sm c-field">0°</text>
      <text :x="x(0.5)" y="14" text-anchor="middle" class="sm muted">rod heated in the middle: g(x)</text>
    </g>

    <!-- domain frame -->
    <rect :x="x(0)" :y="yt(T_MAX)" :width="x(1) - x(0)" :height="yt(0) - yt(T_MAX)" fill="none" stroke="var(--grid)" class="is-grid" />
    <image v-if="heat" :href="heat" :x="x(0)" :y="yt(T_MAX)" :width="x(1) - x(0)" :height="yt(0) - yt(T_MAX)"
           preserveAspectRatio="none" class="layer" :style="{ opacity: s >= 4 ? 1 : 0 }" />
    <text :x="x(1)" :y="H - 8" text-anchor="end" class="ax">x</text>
    <text :x="x(0) - 10" :y="yt(T_MAX) + 4" text-anchor="end" class="ax">t</text>
    <text :x="x(0) - 8" :y="yt(0) + 4" text-anchor="end" class="sm muted">0</text>
    <text :x="x(0)" :y="H - 8" class="sm muted">0</text>
    <text :x="x(1) - 12" :y="H - 8" text-anchor="end" class="sm muted">1</text>

    <!-- IC / BC edges -->
    <g class="layer" :style="{ opacity: s >= 2 ? 1 : 0 }">
      <line :x1="x(0)" :x2="x(1)" :y1="yt(0)" :y2="yt(0)" stroke="var(--c-physics)" stroke-width="4" />
      <line :x1="x(0)" :x2="x(0)" :y1="yt(0)" :y2="yt(T_MAX)" stroke="var(--c-physics)" stroke-width="4" />
      <line :x1="x(1)" :x2="x(1)" :y1="yt(0)" :y2="yt(T_MAX)" stroke="var(--c-physics)" stroke-width="4" />
      <text :x="x(0.5)" :y="yt(0) + 16" text-anchor="middle" class="sm c-physics">IC: u(0, x) = g(x)</text>
      <text :x="x(1) - 6" :y="yt(T_MAX) + 16" text-anchor="end" class="sm c-physics halo">BC: u = 0</text>
    </g>

    <!-- collocation points -->
    <g class="layer" :style="{ opacity: s >= 2 && s < 4 ? 1 : s >= 4 ? 0.5 : 0 }">
      <circle v-for="([cx, ct], i) in colloc" :key="i" :cx="x(cx)" :cy="yt(ct)" r="3.2" fill="var(--c-error)" />
    </g>

    <!-- one query point -->
    <g class="layer" :style="{ opacity: s >= 1 ? 1 : 0 }">
      <circle :cx="x(q[0])" :cy="yt(q[1])" r="6" fill="var(--c-focus)" stroke="#fff" stroke-width="1.5" />
      <text :x="x(q[0]) + 10" :y="yt(q[1]) - 8" class="sm c-focus halo">(t, x)</text>
    </g>

    <text v-if="s >= 4" :x="x(0.5)" :y="yt(T_MAX) - 8" text-anchor="middle" class="sm muted">exact solution = the target a trained PINN must fit</text>
    <text v-else-if="s >= 2" :x="x(0.5)" :y="yt(T_MAX) - 8" text-anchor="middle" class="sm c-error">● collocation points: residual evaluated here</text>
  </svg>
</template>

<style scoped>
.sm { font-size: 12.5px; }
.ax { font-size: 15px; font-style: italic; fill: var(--fg-muted); }
.sm.c-field { fill: var(--c-field); } .sm.c-physics { fill: var(--c-physics); } .sm.c-error { fill: var(--c-error); }
.sm.c-focus { fill: var(--c-focus); font-weight: 600; } .sm.muted { fill: var(--fg-muted); }
.halo { paint-order: stroke; stroke: #fff; stroke-width: 2px; stroke-linejoin: round; }
</style>
