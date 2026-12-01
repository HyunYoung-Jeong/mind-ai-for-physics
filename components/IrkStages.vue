<!--
  S5 · discrete-time PINN. Top: the time axis t^0 < … < t^N with one interval [t^n, t^{n+1}] zoomed below.
  The zoom shows the step Δt and the stage times t^n + c_j Δt. SCHEMATIC: 5 stages drawn (the paper uses q = 500),
  curve shapes illustrative (smooth start → steep Burgers-like front).
  step: 0 axis, step, stages; data u^n, unknown end      1 network outputs at every stage + the end
        2 question (slide)                               3+ one stage (implicit midpoint): U_m, U_+ both trace back to u^n
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import * as d3 from 'd3'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const W = 430, H = 222, AX = 182
const t = d3.scaleLinear([0.1, 0.9], [58, W - 50])
const C = [0.1, 0.3, 0.5, 0.7, 0.9]                              // illustrative stage fractions c_j
const stageT = C.map(c => 0.1 + 0.8 * c)
const TOP = 26, top = d3.scaleLinear([0, 6], [40, W - 30])        // coarse axis t^0 … t^N
const TICKS = ['t⁰', 't¹', '…', 'tⁿ', 'tⁿ⁺¹', '…', 'tᴺ']
const icon = (k: number, cx: number, cy: number, w = 36, h = 26) => {
  const pts = d3.range(-1, 1.001, 0.05).map((x) => {
    const smooth = -Math.sin(Math.PI * x), steep = -Math.tanh(x / (0.04 + 0.5 * (1 - k))) * (1 - Math.abs(x)) * 1.1
    return [cx + (x * w) / 2, cy - (h / 2) * ((1 - k) * smooth + k * steep)] as [number, number]
  })
  return d3.line()(pts)
}
const back = (tt: number, lift: number) => {
  const x1 = t(tt), x0 = t(0.1) + 10
  return `M${x1},${AX - 48} C${x1},${AX - 48 - lift} ${x0 + 30},${AX - 48 - lift} ${x0},${AX - 54}`
}
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
    <defs><marker id="irk-a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-physics)" /></marker></defs>

    <!-- coarse time axis and the zoomed interval -->
    <line :x1="top(0) - 10" :x2="top(6) + 10" :y1="TOP" :y2="TOP" stroke="var(--grid)" class="is-grid" stroke-width="1.5" />
    <g v-for="(lb, i) in TICKS" :key="i">
      <line v-if="lb !== '…'" :x1="top(i)" :x2="top(i)" :y1="TOP - 4" :y2="TOP + 4" stroke="var(--fg-muted)" />
      <text :x="top(i)" :y="TOP - 9" text-anchor="middle" class="tk">{{ lb }}</text>
    </g>
    <line :x1="top(3)" :x2="top(4)" :y1="TOP" :y2="TOP" stroke="var(--c-focus)" stroke-width="3" />
    <path :d="`M${top(3)},${TOP + 5} L${t(0.1)},${TOP + 40} M${top(4)},${TOP + 5} L${t(0.9)},${TOP + 40}`" stroke="var(--c-focus)" stroke-dasharray="3 3" fill="none" opacity="0.6" />

    <!-- zoomed step -->
    <line :x1="t(0.1) - 18" :x2="t(0.9) + 22" :y1="AX" :y2="AX" stroke="var(--grid)" class="is-grid" stroke-width="1.5" />
    <text :x="t(0.9) + 28" :y="AX + 4" class="ax">t</text>
    <line :x1="t(0.1)" :x2="t(0.1)" :y1="AX - 6" :y2="AX + 6" stroke="var(--fg-muted)" />
    <line :x1="t(0.9)" :x2="t(0.9)" :y1="AX - 6" :y2="AX + 6" stroke="var(--fg-muted)" />
    <text :x="t(0.1)" :y="AX + 20" text-anchor="middle" class="tk">tⁿ = 0.1</text>
    <text :x="t(0.9)" :y="AX + 20" text-anchor="middle" class="tk">tⁿ⁺¹ = 0.9</text>
    <path :d="`M${t(0.1)},${AX + 27} v4 H${t(0.9)} v-4`" fill="none" stroke="var(--fg-muted)" />
    <text :x="t(0.5)" :y="AX + 30" text-anchor="middle" class="tk" style="paint-order: stroke; stroke: #fff; stroke-width: 4px">one step Δt</text>
    <g v-for="(tt, j) in stageT" :key="`d${j}`" :opacity="s >= 3 && j !== 2 ? 0.25 : 1">
      <circle :cx="t(tt)" :cy="AX" r="3.2" fill="var(--c-learned)" />
    </g>
    <text v-if="s < 3" :x="t(0.5)" :y="AX - 8" text-anchor="middle" class="lb c-learned">stages tⁿ + cⱼΔt</text>
    <text v-else :x="t(0.5)" :y="AX - 8" text-anchor="middle" class="lb c-learned">midpoint c = ½</text>

    <!-- data at t^n -->
    <path :d="icon(0, t(0.1), AX - 34)" fill="none" stroke="var(--c-field)" stroke-width="3" stroke-dasharray="1 3" stroke-linecap="round" />
    <text :x="t(0.1) - 22" :y="AX - 34" text-anchor="end" class="lb c-field">uⁿ</text>
    <text :x="t(0.1)" :y="AX - 10" text-anchor="middle" class="tk c-field" style="fill: var(--c-field)">data</text>
    <text v-if="s < 1" :x="t(0.9)" :y="AX - 26" text-anchor="middle" class="q">?</text>

    <!-- network outputs: all stages, then only U_m and U_+ -->
    <g class="layer" :style="{ opacity: s >= 1 ? 1 : 0 }">
      <g v-for="(tt, j) in stageT" :key="j" :opacity="s >= 3 && j !== 2 ? 0 : 1">
        <path :d="icon(C[j] * 0.85, t(tt), AX - 34, 30, 22)" fill="none" stroke="var(--c-learned)" stroke-width="2" stroke-dasharray="4 2" />
      </g>
      <path :d="icon(1, t(0.9), AX - 34)" fill="none" stroke="var(--c-learned)" stroke-width="3" />
      <text v-if="s >= 3" :x="t(0.5) + 19" :y="AX - 30" class="lb c-learned">Uₘ</text>
      <text :x="t(0.9) + 20" :y="AX - 30" class="lb c-learned">U₊</text>
    </g>

    <!-- both trace back to the same snapshot -->
    <g class="layer" :style="{ opacity: s >= 3 ? 1 : 0 }">
      <path :d="back(0.5, 40)" fill="none" stroke="var(--c-physics)" stroke-width="2" marker-end="url(#irk-a)" />
      <path :d="back(0.9, 80)" fill="none" stroke="var(--c-physics)" stroke-width="2" marker-end="url(#irk-a)" />
      <text :x="t(0.36)" :y="AX - 82" text-anchor="middle" class="lb c-physics">− ½Δt Kₘ</text>
      <text :x="t(0.6)" :y="AX - 116" text-anchor="middle" class="lb c-physics">− Δt Kₘ</text>
    </g>
  </svg>
</template>

<style scoped>
.ax { font-size: 13px; font-style: italic; fill: var(--fg-muted); }
.tk { font-size: 14px; fill: var(--fg-muted); }
.lb { font-size: 12.5px; }
.lb.c-field { fill: var(--c-field); } .lb.c-learned { fill: var(--c-learned); } .lb.c-physics { fill: var(--c-physics); }
.q { font-size: 28px; font-weight: 700; fill: var(--c-focus); }
</style>
