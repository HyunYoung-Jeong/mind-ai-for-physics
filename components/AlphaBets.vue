<!--
  S20/S21 · the two "bets" on late-time α. SCHEMATIC frame: only literature bands (ledger R8)
  and the self-similar windows (R6, R7) are drawn. No model or data curves — those are shown
  only from the paper's own Fig. 8.
-->
<script setup lang="ts">
import * as d3 from 'd3'

withDefaults(defineProps<{ windows?: boolean }>(), { windows: false })
const W = 640, H = 260
const x = d3.scaleLinear([0, 70], [52, W - 12])
const y = d3.scaleLinear([0, 0.15], [H - 34, 26])
const bands = [
  { lo: 0.02, hi: 0.03, label: 'bet A · follows the simulation  α ≈ 0.02–0.03' },
  { lo: 0.06, hi: 0.07, label: 'bet B · follows the tank  α ≈ 0.06–0.07' },
]
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
    <g class="is-grid" stroke="var(--grid)">
      <line :x1="x(0)" :x2="x(70)" :y1="y(0)" :y2="y(0)" /><line :x1="x(0)" :x2="x(0)" :y1="y(0)" :y2="y(0.15)" />
    </g>
    <text v-for="v in [0, 0.05, 0.1, 0.15]" :key="v" :x="x(0) - 6" :y="y(v) + 4" text-anchor="end" class="tk">{{ v }}</text>
    <text v-for="t in [0, 10, 20, 30, 40, 50, 60, 70]" :key="t" :x="x(t)" :y="H - 16" text-anchor="middle" class="tk">{{ t }}</text>
    <text :x="x(70)" :y="H - 2" text-anchor="end" class="ax">t (rollout step)</text>
    <text :x="x(0) - 4" :y="y(0.15) - 10" class="ax">α (late-time)</text>

    <g v-for="b in bands" :key="b.lo">
      <rect :x="x(0)" :y="y(b.hi)" :width="x(70) - x(0)" :height="y(b.lo) - y(b.hi)" fill="var(--c-focus)" opacity="0.22" />
      <text :x="x(1.5)" :y="y(b.hi) - 6" class="lb">{{ b.label }}</text>
    </g>

    <g v-if="windows" class="muted">
      <line :x1="x(50)" :x2="x(50)" :y1="y(0)" :y2="y(0.15)" stroke="var(--fg-muted)" stroke-dasharray="5 4" />
      <text :x="x(51)" :y="y(0.13)" class="tk">DNS self-similar t ≳ 50</text>
      <rect :x="x(25)" :y="y(0.15)" :width="x(42) - x(25)" :height="y(0) - y(0.15)" fill="var(--fg)" opacity="0.05" />
      <text :x="x(25.5)" :y="y(0.145)" class="tk">tank window 25–42</text>
    </g>
  </svg>
</template>

<style scoped>
.tk { font-size: 12px; fill: var(--fg-muted); }
.ax { font-size: 15px; fill: var(--fg-muted); font-style: italic; }
.lb { font-size: 15px; fill: var(--c-focus); }
</style>
