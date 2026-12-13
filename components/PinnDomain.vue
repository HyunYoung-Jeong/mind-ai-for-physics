<!--
  Continuous-time PINN on viscous Burgers: the (t, x) domain, t ∈ [0, 1] across, x ∈ [−1, 1] up.
  The SVG uses the pixel frame of Raissi et al. Part I Fig. 1 (top panel, 1612 × 500 crop), so at step 4 the
  paper's predicted field fades in on exactly the same axes.
  step: 0 empty axes + IC/BC edges   1 × = 100 IC/BC data points (seeded, schematic positions)
        2–3 + interior collocation points (schematic; the paper uses N_f = 10,000)   4 paper panel: PINN prediction
-->
<script setup lang="ts">
import { computed } from 'vue'
import * as d3 from 'd3'

const props = defineProps<{ step: number }>()
const s = computed(() => props.step)
const base = import.meta.env.BASE_URL
const W = 1612, H = 500
const X0 = 253, X1 = 1383, Y0 = 62, Y1 = 380           // frame of the paper panel
const tx = d3.scaleLinear([0, 0.99], [X0, X1])
const xy = d3.scaleLinear([1, -1], [Y0, Y1])

const rng = d3.randomLcg(3)
const data: [number, number][] = Array.from({ length: 100 }, (_, k) => {
  const r = rng()
  if (k < 50) return [0, -1 + 2 * rng()]                // initial condition, t = 0
  return [0.03 + 0.95 * r, k % 2 ? 1 : -1]              // boundaries x = ±1
})
const colloc: [number, number][] = Array.from({ length: 160 }, () => [0.02 + 0.95 * rng(), -0.94 + 1.88 * rng()])
const cross = (t: number, x: number, r = 11) => `M${tx(t) - r},${xy(x) - r}L${tx(t) + r},${xy(x) + r}M${tx(t) - r},${xy(x) + r}L${tx(t) + r},${xy(x) - r}`
</script>

<template>
  <div class="pd">
    <svg :viewBox="`0 0 ${W} ${H}`" class="layer" :style="{ opacity: s >= 4 ? 0 : 1 }">
      <rect :x="X0" :y="Y0" :width="X1 - X0" :height="Y1 - Y0" fill="#fafbfc" stroke="var(--fg)" stroke-width="3" />
      <g class="tk">
        <g v-for="t in [0, 0.2, 0.4, 0.6, 0.8]" :key="`t${t}`">
          <line :x1="tx(t)" :x2="tx(t)" :y1="Y1" :y2="Y1 + 12" stroke="var(--fg)" stroke-width="3" />
          <text :x="tx(t)" :y="Y1 + 56" text-anchor="middle">{{ t.toFixed(1) }}</text>
        </g>
        <g v-for="x in [1, 0.5, 0, -0.5, -1]" :key="`x${x}`">
          <line :x1="X0 - 12" :x2="X0" :y1="xy(x)" :y2="xy(x)" stroke="var(--fg)" stroke-width="3" />
          <text :x="X0 - 22" :y="xy(x) + 14" text-anchor="end">{{ x.toFixed(1).replace('-', '−') }}</text>
        </g>
        <text :x="(X0 + X1) / 2" :y="H - 8" text-anchor="middle" class="ax">t</text>
        <text x="40" :y="(Y0 + Y1) / 2 + 14" text-anchor="middle" class="ax">x</text>
      </g>

      <!-- IC / BC edges -->
      <line :x1="X0" :x2="X0" :y1="Y0" :y2="Y1" stroke="var(--c-physics)" stroke-width="12" />
      <line :x1="X0" :x2="X1" :y1="Y0" :y2="Y0" stroke="var(--c-physics)" stroke-width="12" />
      <line :x1="X0" :x2="X1" :y1="Y1" :y2="Y1" stroke="var(--c-physics)" stroke-width="12" />
      <g v-if="s === 0" class="lab">
        <text :x="X0 + 30" :y="(Y0 + Y1) / 2 + 16" class="c-physics">initial condition at t = 0</text>
        <text :x="X1 - 20" :y="Y0 + 60" text-anchor="end" class="c-physics">boundary x = 1</text>
        <text :x="X1 - 20" :y="Y1 - 30" text-anchor="end" class="c-physics">boundary x = −1</text>
      </g>

      <!-- collocation points -->
      <g class="layer" :style="{ opacity: s >= 2 ? 1 : 0 }">
        <circle v-for="([t, x], i) in colloc" :key="i" :cx="tx(t)" :cy="xy(x)" r="9" fill="var(--c-error)" fill-opacity="0.8" />
      </g>
      <!-- IC/BC data points -->
      <g class="layer" :style="{ opacity: s >= 1 ? 1 : 0 }">
        <path v-for="([t, x], i) in data" :key="i" :d="cross(t, x)" stroke="var(--fg)" stroke-width="5" />
      </g>

    </svg>
    <img :src="`${base}figures/part-i/pinn_burgers_top.png`" alt="Raissi et al. Fig. 1 (top): PINN prediction u(t, x) for viscous Burgers with the 100 IC/BC data points"
         class="layer" :style="{ opacity: s >= 4 ? 1 : 0 }">
  </div>
  <div class="lg">
    <span class="layer" :style="{ opacity: s >= 1 && s < 4 ? 1 : 0 }"><b>×</b> data <Tex e="N_u=100" /></span>
    <span class="layer c-err" :style="{ opacity: s >= 2 && s < 4 ? 1 : 0 }">● residual points <Tex e="N_f=10{,}000" /> <i>(not all drawn)</i></span>
  </div>
</template>

<style scoped>
.lg { display: flex; flex-direction: column; align-items: center; font-size: 13.5px; margin-top: 2px; }
.lg span { white-space: nowrap; }
.lg i { color: var(--fg-muted); font-style: normal; } .c-err { color: var(--c-error); }
.pd { position: relative; width: 100%; aspect-ratio: 1612 / 500; }
.pd > svg, .pd > img { position: absolute; inset: 0; width: 100%; height: 100%; }
.tk text { font-size: 44px; fill: var(--fg); font-family: var(--font-sans); }
.tk .ax { font-size: 54px; font-style: italic; }
.lab text { font-size: 46px; font-weight: 600; fill: var(--fg); }
.lab .sm { font-size: 40px; font-weight: 500; }
.lab .muted { fill: var(--fg-muted); }
.c-physics { fill: var(--c-physics) !important; } .c-error { fill: var(--c-error) !important; }
</style>
