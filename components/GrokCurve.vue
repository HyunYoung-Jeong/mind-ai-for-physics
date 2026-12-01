<!--
  S25 · SCHEMATIC accuracy curves for a+b mod 113 (shape after Nanda et al. 2023, Fig. 2).
  Only the phase boundaries (1.4k / 9.4k / 14k epochs, §5.2) and "test acc ≈100% after ~10k epochs" (§3) are from the paper.
  The curve shapes are illustrative closed forms. Drawn left-to-right with linear easing (x is time).
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useNav } from '@slidev/client'
import { useTransition } from '@vueuse/core'
import * as d3 from 'd3'

const props = defineProps<{ show: boolean }>()
const { isPrintMode } = useNav()
const prog = useTransition(computed(() => (props.show ? 1 : 0)), { duration: 1800, disabled: isPrintMode })

const W = 400, H = 250
const x = d3.scaleLinear([0, 20000], [44, W - 10])
const y = d3.scaleLinear([0, 1], [H - 40, 14])
const train = (e: number) => 1 - Math.exp(-e / 350)
const test = (e: number) => 0.03 + 0.95 / (1 + Math.exp(-(e - 10300) / 450))
const xs = d3.range(0, 20001, 100)
const path = (f: (e: number) => number) => computed(() =>
  d3.line()(xs.filter(e => e <= 20000 * prog.value).map(e => [x(e), y(f(e))] as [number, number])))
const trainPath = path(train), testPath = path(test)
const phases = [
  { a: 0, b: 1400, name: 'memorize' },
  { a: 1400, b: 9400, name: 'circuit formation' },
  { a: 9400, b: 14000, name: 'cleanup' },
]
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
    <g v-for="(p, i) in phases" :key="p.name">
      <rect :x="x(p.a)" :y="y(1)" :width="x(p.b) - x(p.a)" :height="y(0) - y(1)" :fill="i % 2 ? 'var(--fg)' : 'transparent'" opacity="0.06" />
      <text :x="(x(p.a) + x(p.b)) / 2" :y="y(0) + 14" text-anchor="middle" class="ph">{{ i === 0 ? '' : p.name }}</text>
    </g>
    <g class="is-grid" stroke="var(--grid)">
      <line :x1="x(0)" :x2="x(20000)" :y1="y(0)" :y2="y(0)" /><line :x1="x(0)" :x2="x(0)" :y1="y(0)" :y2="y(1)" />
    </g>
    <text v-for="e in [0, 10000, 20000]" :key="e" :x="x(e)" :y="H - 6" text-anchor="middle" class="tk">{{ e / 1000 }}k</text>
    <text :x="x(20000)" :y="H - 6" text-anchor="end" dx="-28" class="tk">epochs</text>
    <text v-for="v in [0, 1]" :key="v" :x="x(0) - 6" :y="y(v) + 4" text-anchor="end" class="tk">{{ v * 100 }}%</text>
    <path :d="trainPath" fill="none" stroke="var(--c-field)" stroke-width="2.5" />
    <path :d="testPath" fill="none" stroke="var(--c-learned)" stroke-width="2.5" stroke-dasharray="6 4" />
    <text :x="x(2200)" :y="y(1) + 16" class="lb c-field" :opacity="prog > 0.2 ? 1 : 0">train (30% of pairs)</text>
    <text :x="x(11200)" :y="y(0.55)" class="lb c-learned" :opacity="prog > 0.6 ? 1 : 0">held-out pairs</text>
  </svg>
</template>

<style scoped>
.ph { font-size: 11px; fill: var(--fg-muted); }
.tk { font-size: 12px; fill: var(--fg-muted); }
.lb { font-size: 14px; }
.lb.c-field { fill: var(--c-field); } .lb.c-learned { fill: var(--c-learned); }
</style>
