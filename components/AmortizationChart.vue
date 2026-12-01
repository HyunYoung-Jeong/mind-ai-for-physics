<!--
  S2 · when does a surrogate pay off?  C_classical = N·C_solve,  C_surrogate = C_data + C_train + N·C_infer.
  ILLUSTRATIVE unit costs (no measured numbers): C_solve = 1, C_infer = 0.002, C_data = 120 (≈120 training solves), C_train = 60.
  Break-even N* = (C_data + C_train) / (C_solve − C_infer).
  show: 0 nothing, 1 classical line, 2 + surrogate line, 3 + break-even marker.  Slider (Q&A extra) changes C_data + C_train.
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import * as d3 from 'd3'

const props = withDefaults(defineProps<{ show?: number }>(), { show: 3 })
const fixed = ref<number | null>(null)
watch(() => props.show, () => { fixed.value = null })
const C_SOLVE = 1, C_INFER = 0.002
const upfront = computed(() => fixed.value ?? 180)
const nStar = computed(() => upfront.value / (C_SOLVE - C_INFER))

const W = 400, H = 230
const x = d3.scaleLinear([0, 500], [48, W - 12])
const y = d3.scaleLinear([0, 500], [H - 30, 12])
const fmt = d3.format('.0f')
</script>

<template>
  <div class="am">
    <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
      <g class="is-grid" stroke="var(--grid)"><line :x1="x(0)" :x2="x(500)" :y1="y(0)" :y2="y(0)" /><line :x1="x(0)" :x2="x(0)" :y1="y(0)" :y2="y(500)" /></g>
      <text v-for="t in [0, 250, 500]" :key="t" :x="x(t)" :y="H - 14" text-anchor="middle" class="tk">{{ t }}</text>
      <text :x="x(375)" :y="H - 14" text-anchor="middle" class="ax">N queries</text>
      <text :x="x(0) - 6" :y="y(500) + 4" text-anchor="end" class="ax">cost</text>
      <g v-if="show >= 1">
        <line :x1="x(0)" :y1="y(0)" :x2="x(500)" :y2="y(500 * C_SOLVE)" stroke="var(--c-prior)" stroke-width="2.5" />
        <text :x="x(330)" :y="y(390)" class="lb" fill="var(--c-prior)" text-anchor="end">classical</text>
      </g>
      <g v-if="show >= 2">
        <line :x1="x(0)" :y1="y(upfront)" :x2="x(500)" :y2="y(upfront + 500 * C_INFER)" stroke="var(--c-learned)" stroke-width="2.5" />
        <text :x="x(495)" :y="y(upfront) - 8" class="lb" fill="var(--c-learned)" text-anchor="end">surrogate</text>
        <circle :cx="x(0)" :cy="y(upfront)" r="3.5" fill="var(--c-learned)" />
        <text :x="x(0) + 8" :y="y(upfront) - 8" class="lb" fill="var(--c-learned)">C<tspan baseline-shift="sub" style="font-size: 10px">data</tspan> + C<tspan baseline-shift="sub" style="font-size: 10px">train</tspan></text>
      </g>
      <g v-if="show >= 3 && nStar < 500">
        <line :x1="x(nStar)" :x2="x(nStar)" :y1="y(0)" :y2="y(nStar)" stroke="var(--c-focus)" stroke-dasharray="4 3" stroke-width="2" />
        <circle :cx="x(nStar)" :cy="y(nStar)" r="5" fill="var(--c-focus)" />
        <text :x="x(nStar) + 8" :y="y(0) - 8" class="lb num" fill="var(--c-focus)">N* ≈ {{ fmt(nStar) }}</text>
      </g>
    </svg>
    <div v-if="show >= 3" class="fx"><Tex e="C_{\rm classical}=N\,C_{\rm solve},\quad C_{\rm surrogate}=C_{\rm data}+C_{\rm train}+N\,C_{\rm infer}" /></div>
    <label v-if="show >= 3" class="sl muted"><span>upfront cost C<sub>data</sub> + C<sub>train</sub></span>
      <input type="range" min="20" max="450" step="10" :value="upfront" @input="fixed = +($event.target as HTMLInputElement).value">
    </label>
  </div>
</template>

<style scoped>
.am { display: flex; flex-direction: column; }
.tk { font-size: 13px; fill: var(--fg-muted); }
.ax { font-size: 12.5px; fill: var(--fg-muted); font-style: italic; }
.lb { font-size: 13px; }
.fx { font-size: 13px; margin: -2px 0 4px; }
.sl { font-size: 13px; display: flex; gap: 8px; align-items: center; }
.sl input { appearance: auto; -webkit-appearance: auto; width: 160px; height: 16px; padding: 0; border: none; background: transparent; accent-color: var(--c-focus); }
</style>
