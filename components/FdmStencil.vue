<!--
  Slide 6 · FDM on a heated rod: zoom on three grid points i−1, i, i+1 with stencil weights 1, −2, 1
  (same order and colours as the three terms of the difference formula). Schematic temperature profile.
-->
<script setup lang="ts">
import * as d3 from 'd3'

const W = 420, H = 210
const prof = (x: number) => 0.85 * Math.exp(-((x - 0.3) ** 2) / 0.06) + 0.1
const rod = d3.range(0, 1.0001, 0.02)
const col = (v: number) => d3.interpolateInferno(0.1 + 0.85 * v)
const zx = d3.scaleLinear([0.42, 0.62], [70, 350])
const zy = d3.scaleLinear([0, 1], [178, 70])
const curve = d3.line()(d3.range(0.42, 0.6201, 0.002).map(x => [zx(x), zy(prof(x))] as [number, number]))!
const P = [{ x: 0.45, l: 'i-1', w: '1', c: 'var(--c-field)' }, { x: 0.52, l: 'i', w: '−2', c: 'var(--c-focus)' }, { x: 0.59, l: 'i+1', w: '1', c: 'var(--c-field)' }]
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
    <defs><linearGradient id="fd-rod"><stop v-for="t in rod" :key="t" :offset="t" :stop-color="col(prof(t))" /></linearGradient></defs>
    <!-- whole rod with grid ticks -->
    <rect x="40" y="10" width="340" height="18" rx="3" fill="url(#fd-rod)" stroke="#5a6470" />
    <line v-for="k in 21" :key="k" :x1="40 + (k - 1) * 17" :x2="40 + (k - 1) * 17" y1="28" y2="34" stroke="#5a6470" />
    <path :d="`M${40 + 0.42 * 340},34 L${zx(0.42)},60 M${40 + 0.62 * 340},34 L${zx(0.62)},60`" stroke="var(--fg-muted)" stroke-dasharray="3 3" />
    <rect :x="40 + 0.42 * 340" y="8" :width="0.2 * 340" height="22" fill="none" stroke="var(--fg-muted)" stroke-dasharray="3 3" />
    <!-- zoom -->
    <rect x="62" y="60" width="296" height="122" fill="#fafbfc" stroke="var(--rule)" />
    <path :d="curve" fill="none" stroke="var(--fg-muted)" stroke-width="1.6" />
    <g v-for="p in P" :key="p.l">
      <line :x1="zx(p.x)" :x2="zx(p.x)" :y1="zy(prof(p.x))" y2="178" :stroke="p.c" stroke-dasharray="3 3" />
      <circle :cx="zx(p.x)" :cy="zy(prof(p.x))" r="6" :fill="p.c" />
      <text :x="zx(p.x)" :y="zy(prof(p.x)) - 12" text-anchor="middle" class="ul" :fill="p.c">u<tspan dy="5" style="font-size: 11px">{{ p.l.replace('-', '−') }}</tspan></text>
      <text :x="zx(p.x)" y="200" text-anchor="middle" class="wt" :fill="p.c">{{ p.w }}</text>
    </g>
    <path :d="`M${zx(0.45)},188 H${zx(0.52)}`" stroke="var(--fg-muted)" />
    <text :x="(zx(0.45) + zx(0.52)) / 2" y="186" text-anchor="middle" class="dx">Δx</text>
    <text x="20" y="200" class="wl">weights</text>
  </svg>
</template>

<style scoped>
.ul { font-size: 16px; font-style: italic; font-weight: 700; font-family: "KaTeX_Main", serif; }
.wt { font-size: 17px; font-weight: 700; }
.dx { font-size: 12px; fill: var(--fg-muted); }
.wl { font-size: 12px; fill: var(--fg-muted); }
</style>
