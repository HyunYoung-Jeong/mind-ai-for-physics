<!--
  Slides 75 · 77 · 78. One periodic temperature panel on the ring x ∈ [0, 2π), drawn in the look of slide 26's
  heat panels (SpectralDemo: framed panel, blue title, ticks 0 π 2π).
  Normalised temperature difference, vertical axis fixed to [−1, 1].
    k        spatial frequency of the initial condition sin(kx)
    initial  'solid' teal (initial-condition panel) | 'faint' dashed teal (reference in a prediction panel) | false
    curves   predictions [{ amp, dash?, label? }] drawn as amp · sin(kx) in magenta
    obs      teal observation points on the first curve (existing data)
    empty    measurement box: no curve, a large "?" (magenta when qHot)
-->
<script setup lang="ts">
import * as d3 from 'd3'

const p = withDefaults(defineProps<{
  k?: number
  title?: string
  tex?: string
  initial?: 'solid' | 'faint' | false
  curves?: { amp: number, dash?: boolean, label?: string, lx?: number, dy?: number }[]
  obs?: boolean
  empty?: boolean
  qHot?: boolean
  w?: number
  h?: number
}>(), { k: 1, title: '', tex: '', initial: false, curves: () => [], obs: false, empty: false, qHot: false, w: 280, h: 120 })

const x = d3.scaleLinear([0, 2 * Math.PI], [24, p.w - 10])
const y = d3.scaleLinear([-1.15, 1.15], [p.h - 16, 6])
const xs = d3.range(0, 2 * Math.PI + 1e-9, (2 * Math.PI) / 240)
const wave = (a: number) => d3.line()(xs.map(t => [x(t), y(a * Math.sin(p.k * t))] as [number, number]))!
const obsX = d3.range(0, 16).map(i => (i + 0.5) * 2 * Math.PI / 16)
</script>

<template>
  <div class="pn">
    <div class="tt"><b>{{ title }}</b> <Tex v-if="tex" :e="tex" /></div>
    <svg :viewBox="`0 0 ${w} ${h}`" :width="w" :height="h">
      <line :x1="x(0)" :x2="x(2 * Math.PI)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" opacity="0.5" />
      <text v-for="(l, i) in ['0', 'π', '2π']" :key="l" :x="x(i * Math.PI)" :y="h - 2" text-anchor="middle" class="tk">{{ l }}</text>
      <text :x="18" :y="y(1) + 4" text-anchor="end" class="tk">1</text>
      <text :x="18" :y="y(-1) + 4" text-anchor="end" class="tk">−1</text>
      <template v-if="empty">
        <text :x="w / 2 + 7" :y="h / 2 + 14" text-anchor="middle" class="p4r-q" :class="{ hot: qHot }">?</text>
      </template>
      <template v-else>
        <path v-if="initial" :d="wave(1)" fill="none" stroke="var(--c-field)"
              :stroke-width="initial === 'solid' ? 2.4 : 1.3" :stroke-dasharray="initial === 'faint' ? '3 3' : undefined"
              :opacity="initial === 'faint' ? 0.7 : 1" />
        <g v-for="(c, i) in curves" :key="i">
          <path :d="wave(c.amp)" fill="none" stroke="var(--c-learned)" stroke-width="2.4" :stroke-dasharray="c.dash ? '7 4' : undefined" />
          <text v-if="c.label" :x="x(c.lx ?? Math.PI / (2 * k)) + 6" :y="y(c.amp) + (c.dy ?? -5)" class="cl">{{ c.label }}</text>
        </g>
        <template v-if="obs && curves.length">
          <circle v-for="t in obsX" :key="t" :cx="x(t)" :cy="y(curves[0].amp * Math.sin(k * t))" r="3.6" fill="var(--c-field)" />
        </template>
      </template>
    </svg>
  </div>
</template>

<style scoped>
.pn { display: flex; flex-direction: column; align-items: center; border: 1px solid var(--rule); border-radius: 4px; padding: 4px 4px 2px; background: #fff; }
.tt { font-size: 13.5px; white-space: nowrap; min-height: 20px; }
.tt b { color: var(--blue); margin-right: 3px; }
.tk { font-size: 11px; fill: var(--fg-muted); }
.cl { font-size: 12px; font-weight: 700; fill: var(--c-learned); paint-order: stroke; stroke: #fff; stroke-width: 3px; }
.p4r-q { font-size: 64px; font-weight: 800; fill: var(--c-prior); transition: fill var(--t-fast); }
.p4r-q.hot { fill: var(--c-learned); }
</style>
