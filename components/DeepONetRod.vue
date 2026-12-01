<!--
  S6 · DeepONet on the rod: which sub-network recomputes when we change what?
  heat moved  → new g at the same sensors → BRANCH recomputes b_k (trunk unchanged)
  thermometer → new query point y           → TRUNK recomputes τ_k(y) (branch unchanged)
  Curves are EXACT heat-equation solutions (utils/heat.ts) standing in for a trained 𝒢_T; no network is run here.
  props: heat (0 | 1), probe (0 | 1), hot ('branch' | 'trunk' | null)
-->
<script setup lang="ts">
import { computed } from 'vue'
import * as d3 from 'd3'
import { bump, fromCoeffs, samples, sineCoeffs, type Fn } from '../utils/heat'

const props = withDefaults(defineProps<{ heat?: number, probe?: number, hot?: 'branch' | 'trunk' | null }>(), { heat: 0, probe: 0, hot: null })

const T = 0.012
const G: Fn[] = [bump(0.62, 0.08), bump(0.27, 0.07)]
const OUT = G.map(g => fromCoeffs(sineCoeffs(g, 80), T))
const Y = [0.68, 0.34]
const SENS = d3.range(0.05, 0.951, 0.1) // m = 10 fixed sensors

const PW = 400, PH = 118
const x = d3.scaleLinear([0, 1], [10, PW - 10])
const y = d3.scaleLinear([0, 1.05], [PH - 20, 8])
const line = (f: Fn) => d3.line()(samples(f, 161).map(([a, v]) => [x(a), y(v)] as [number, number]))
const g = computed(() => G[props.heat]), out = computed(() => OUT[props.heat])
const yq = computed(() => Y[props.probe])
const val = computed(() => out.value(yq.value))
const fmt = d3.format('.2f')
</script>

<template>
  <div class="dr">
    <div class="row" :class="{ hot: hot === 'branch' }">
      <div class="tag">branch reads <b>g</b> at 10 fixed sensors → <Tex e="b_1,\dots,b_p" /></div>
      <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
        <line :x1="x(0)" :x2="x(1)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
        <path :d="line(g)" fill="none" stroke="var(--c-field)" stroke-width="2.5" />
        <g v-for="sx in SENS" :key="sx">
          <line :x1="x(sx)" :x2="x(sx)" :y1="y(0)" :y2="y(g(sx))" stroke="var(--c-learned)" stroke-width="1" stroke-dasharray="2 2" />
          <circle :cx="x(sx)" :cy="y(g(sx))" r="4" fill="var(--c-learned)" />
        </g>
        <text :x="x(0)" :y="PH - 4" class="lb c-field">initial temperature g(x)</text>
      </svg>
    </div>
    <div class="row" :class="{ hot: hot === 'trunk' }">
      <div class="tag">trunk reads the thermometer position <b>y</b> → <Tex e="\tau_1(y),\dots,\tau_p(y)" /></div>
      <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
        <line :x1="x(0)" :x2="x(1)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
        <path :d="line(out)" fill="none" stroke="var(--c-physics)" stroke-width="2.5" stroke-dasharray="7 4" />
        <line :x1="x(yq)" :x2="x(yq)" :y1="y(0)" :y2="y(1)" stroke="var(--c-focus)" stroke-width="2" />
        <circle :cx="x(yq)" :cy="y(val)" r="5" fill="var(--c-focus)" />
        <text :x="x(yq) + 8" :y="y(0.95)" class="lb c-focus num">u(T, y) = {{ fmt(val) }}</text>
        <text :x="x(0)" :y="PH - 4" class="lb c-physics">u(T, ·), exact (dashed)</text>
      </svg>
    </div>
  </div>
</template>

<style scoped>
.dr { display: flex; flex-direction: column; gap: 6px; }
.row { border: 1.5px solid transparent; border-radius: 4px; padding: 2px 6px; transition: border-color var(--t-fast), background var(--t-fast); }
.row.hot { border-color: var(--c-focus); background: #fdf1e8; }
.tag { font-size: 13px; }
.lb { font-size: 12px; }
.lb.c-field { fill: var(--c-field); } .lb.c-physics { fill: var(--c-physics); } .lb.c-focus { fill: var(--c-focus); font-weight: 700; }
</style>
