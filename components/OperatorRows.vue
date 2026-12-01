<!--
  S5b / S5c · the rod as an operator: each row pairs an initial temperature curve g (left) with the
  temperature curve at time T (right). Curves are EXACT heat-equation solutions (utils/heat.ts), κ = 1, D = [0, 1].
  No network is evaluated: the "fresh" row shows the reference curve, never a model prediction.
  props
    rows      which training rows to show (subset of ROWS by index)
    right     show the right column (final curves)
    arrow     KaTeX label on the arrow, or '' to hide the arrow
    probeX    left-column point probe (number vs function), index of the row, or -1
    thermo    right-column thermometer on row 0
    indexed   label rows g_j / h_j instead of g_1, g_2 names
    fresh     'none' | 'blank' | 'shown' : the new initial condition g_*
    sensors   draw m = 10 sensor dots on the fresh (or first) left curve
    dots      show a "⋮ j = 1 … N" spacer between training rows and the fresh row
    freshArrow  arrow label on the fresh row (defaults to arrow)
    symbols   show the "a ∈ 𝒜:" prefix on the left column title
  The right column uses its own vertical scale (×2) because diffused curves are much lower than the inputs.
-->
<script setup lang="ts">
import * as d3 from 'd3'
import { bump, fromCoeffs, samples, sineCoeffs, type Fn } from '../utils/heat'

const props = withDefaults(defineProps<{
  rows?: number[], right?: boolean, arrow?: string, probeX?: number, thermo?: boolean,
  indexed?: boolean, fresh?: 'none' | 'blank' | 'shown', sensors?: boolean, dots?: boolean, freshArrow?: string, symbols?: boolean,
}>(), { rows: () => [0], right: false, arrow: '', probeX: -1, thermo: false, indexed: false, fresh: 'none', sensors: false, dots: false, freshArrow: '', symbols: true })

const T = 0.012
const ROWS: { g: Fn, name: string }[] = [
  { g: bump(0.5, 0.09), name: 'heated in the middle' },
  { g: bump(0.27, 0.07), name: 'heated on the left' },
]
const FRESH: Fn = x => bump(0.22, 0.05, 0.8)(x) + bump(0.68, 0.05, 0.9)(x)
const final = (g: Fn) => fromCoeffs(sineCoeffs(g, 80), T)
const H = ROWS.map(r => final(r.g)), HF = final(FRESH)

const PW = 250, PH = 62
const x = d3.scaleLinear([0, 1], [8, PW - 8])
const y = d3.scaleLinear([0, 1.05], [PH - 8, 6])
const path = (f: Fn) => d3.line()(samples(f, 121).map(([a, v]) => [x(a), y(v)] as [number, number]))
const yR = d3.scaleLinear([0, 0.52], [PH - 8, 6]) // right column: vertical ×2
const pathR = (f: Fn) => d3.line()(samples(f, 121).map(([a, v]) => [x(a), yR(v)] as [number, number]))
const XW = d3.range(0, 1.0001, 0.005).reduce((m, a) => (HF(a) > HF(m) ? a : m), 0) // warmest point of the fresh reference curve
const SENS = d3.range(0.05, 0.951, 0.1)
const XP = 0.42, YT = 0.6
const fmt = d3.format('.2f')
const sub = (j: number | string) => (props.indexed ? `_{${j}}` : `_{${j}}`)
</script>

<template>
  <div class="orows">
    <div class="head">
      <div class="c-field"><template v-if="symbols"><Tex e="a\in\mathcal A" />: </template>initial temperature curve</div>
      <div />
      <div class="c-physics layer" :style="{ opacity: right ? 1 : 0 }"><Tex e="u\in\mathcal U" />: temperature at time T <span class="vx">(vertical ×2)</span></div>
    </div>

    <template v-for="(ri, k) in rows" :key="ri">
      <div class="row">
        <div class="cell">
          <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
            <line :x1="x(0)" :x2="x(1)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
            <path :d="path(ROWS[ri].g)" fill="none" stroke="var(--c-field)" stroke-width="2.5" />
            <g v-if="probeX === k">
              <line :x1="x(XP)" :x2="x(XP)" :y1="y(0)" :y2="y(ROWS[ri].g(XP))" stroke="var(--c-focus)" stroke-width="2" />
              <circle :cx="x(XP)" :cy="y(ROWS[ri].g(XP))" r="4.5" fill="var(--c-focus)" />
              <text :x="x(XP) - 6" :y="y(ROWS[ri].g(XP)) - 6" text-anchor="end" class="lb c-focus">g(x) = {{ fmt(ROWS[ri].g(XP)) }}</text>
            </g>
            <g v-if="sensors && fresh === 'none' && k === 0">
              <circle v-for="s in SENS" :key="s" :cx="x(s)" :cy="y(ROWS[ri].g(s))" r="3.5" fill="var(--c-learned)" />
            </g>
          </svg>
          <div class="tag c-field"><Tex :e="indexed ? `g${sub(k + 1)}` : `g${sub(ri + 1)}`" /> <span class="muted">{{ indexed ? '' : ROWS[ri].name }}</span></div>
        </div>
        <div class="arr layer" :style="{ opacity: arrow ? 1 : 0 }"><Tex :e="arrow || '\\,'" /><span>→</span></div>
        <div class="cell layer" :style="{ opacity: right ? 1 : 0 }">
          <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
            <line :x1="x(0)" :x2="x(1)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
            <path :d="pathR(H[ri])" fill="none" stroke="var(--c-physics)" stroke-width="2.5" stroke-dasharray="7 4" />
            <g v-if="thermo && k === 0">
              <line :x1="x(YT)" :x2="x(YT)" :y1="yR(0)" :y2="yR(0.5)" stroke="var(--c-focus)" stroke-width="2" />
              <circle :cx="x(YT)" :cy="yR(H[ri](YT))" r="4.5" fill="var(--c-focus)" />
              <text :x="x(YT) + 6" :y="yR(0.46)" class="lb c-focus">y: {{ fmt(H[ri](YT)) }}</text>
            </g>
          </svg>
          <div class="tag c-physics"><Tex :e="indexed ? `h${sub(k + 1)}=u_{g${sub(k + 1)}}(T,\\cdot)` : `u_{g${sub(ri + 1)}}(T,\\cdot)`" /></div>
        </div>
      </div>
    </template>

    <div v-if="dots" class="dots muted"><Tex e="\vdots\quad j=1,\dots,N\ \text{training pairs}" /></div>

    <div v-if="fresh !== 'none'" class="row fresh">
      <div class="cell">
        <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
          <line :x1="x(0)" :x2="x(1)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
          <path :d="path(FRESH)" fill="none" stroke="var(--c-focus)" stroke-width="2.5" />
          <g v-if="sensors">
            <circle v-for="s in SENS" :key="s" :cx="x(s)" :cy="y(FRESH(s))" r="3.5" fill="var(--c-learned)" />
          </g>
        </svg>
        <div class="tag c-focus"><Tex e="g_*" /> <span class="muted">new: two hot spots, never seen</span></div>
      </div>
      <div class="arr"><Tex :e="freshArrow || arrow || '\\,'" /><span>→</span></div>
      <div class="cell">
        <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
          <rect v-if="fresh === 'blank'" x="2" y="2" :width="PW - 4" :height="PH - 4" fill="none" stroke="var(--c-focus)" stroke-dasharray="5 4" rx="4" />
          <text v-if="fresh === 'blank'" :x="PW / 2" :y="PH / 2 + 8" text-anchor="middle" class="q">?</text>
          <template v-else>
            <line :x1="x(0)" :x2="x(1)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
            <path :d="pathR(HF)" fill="none" stroke="var(--c-physics)" stroke-width="2.5" stroke-dasharray="7 4" />
            <g v-if="sensors">
              <line :x1="x(YT)" :x2="x(YT)" :y1="yR(0)" :y2="yR(0.5)" stroke="var(--c-focus)" stroke-width="2" />
              <circle :cx="x(YT)" :cy="yR(HF(YT))" r="4.5" fill="var(--c-focus)" />
              <text :x="x(YT) + 6" :y="yR(0.46)" class="lb c-focus">thermometer y</text>
            </g>
            <g v-else>
              <circle :cx="x(XW)" :cy="yR(HF(XW))" r="5" fill="var(--c-focus)" />
              <text :x="x(XW)" :y="yR(HF(XW)) - 8" text-anchor="middle" class="lb c-focus">warmest</text>
            </g>
          </template>
        </svg>
        <div class="tag c-physics"><span v-if="fresh === 'shown'">exact reference (not a model output)</span><span v-else class="c-focus">where is it warmest after T?</span></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.orows { display: flex; flex-direction: column; gap: 2px; }
.head, .row { display: grid; grid-template-columns: 250px 86px 250px; align-items: center; }
.head { font-size: 13.5px; font-weight: 600; margin-bottom: 2px; white-space: nowrap; }
.cell .tag { font-size: 15px; margin-top: -4px; }
.vx { font-size: 11.5px; font-weight: 400; color: var(--fg-muted); }
.arr { display: flex; flex-direction: column; align-items: center; font-size: 15px; color: var(--fg); line-height: 1; }
.arr span { font-size: 24px; color: var(--fg-muted); }
.dots { text-align: center; font-size: 13px; width: 586px; margin: -2px 0; }
.lb { font-size: 11.5px; }
.lb.c-focus { fill: var(--c-focus); font-weight: 700; }
.q { font-size: 26px; font-weight: 700; fill: var(--c-focus); }
.row.fresh { margin-top: 4px; }
</style>
