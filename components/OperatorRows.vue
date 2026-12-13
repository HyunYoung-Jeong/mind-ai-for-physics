<!--
  Slide 17 · single-instance learning. Each row pairs an initial temperature a_k(x) (left), the training of one
  PINN for that condition (middle: its real loss curve), and the PINN prediction u_θk(T, x) (right).
  Data: data/demos/pinn_heat.json (experiments/pinn_heat.py): periodic heat equation, α = 1, T = 0.2,
  one fresh PINN per initial condition; exact Fourier-series solution dashed.
  props  second: 'none' | 'question' (a_2 given, no way to query the trained PINN) | 'shown' (retrained)
         theta: emphasise θ_1 / θ_2
-->
<script setup lang="ts">
import * as d3 from 'd3'
import demo from '../data/demos/pinn_heat.json'

const props = withDefaults(defineProps<{ second?: 'none' | 'question' | 'shown', theta?: boolean }>(), { second: 'none', theta: false })

const PW = 250, PH = 92
const x = d3.scaleLinear([0, 2 * Math.PI], [10, PW - 6])
const y = d3.scaleLinear([0, 1.05], [PH - 10, 6])
const line = (xs: number[], vs: number[]) => d3.line()(xs.map((v, i) => [x(v), y(vs[i])] as [number, number]))
const LW = 150, LH = 46
const lx = d3.scaleLinear([0, demo.steps], [4, LW - 4])
const ly = d3.scaleLog([1e-6, 1], [LH - 4, 4]).clamp(true)
const loss = (h: number[][]) => d3.line()(h.map(([s, v]) => [lx(s), ly(v)] as [number, number]))
const rows = demo.rows.map((r, k) => ({ ...r, k: k + 1, a: line(r.x, r.a), p: line(r.x, r.pred), e: line(r.x, r.ref), l: loss(r.loss) }))
const ticks = [0, Math.PI, 2 * Math.PI]
const tlab = ['0', 'π', '2π']
</script>

<template>
  <div class="prow">
    <div class="head">
      <div class="c-field">Initial temperature</div>
      <div>Training</div>
      <div class="c-learned">PINN prediction at T</div>
    </div>
    <template v-for="r in rows" :key="r.k">
      <div v-if="r.k === 1 || second !== 'none'" class="row">
        <div class="cell">
          <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
            <line :x1="x(0)" :x2="x(2 * Math.PI)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
            <text v-for="(t, i) in ticks" :key="t" :x="x(t)" :y="PH" text-anchor="middle" class="tk">{{ tlab[i] }}</text>
            <path :d="r.a" fill="none" stroke="var(--c-field)" stroke-width="2.5" />
          </svg>
          <div class="tag c-field"><Tex :e="`a_${r.k}(x)`" /></div>
        </div>
        <div class="mid">
          <template v-if="r.k === 1 || second === 'shown'">
            <svg :viewBox="`0 0 ${LW} ${LH}`" :width="LW" :height="LH">
              <path :d="r.l" fill="none" stroke="var(--c-learned)" stroke-width="1.6" />
            </svg>
            <div class="arr"><span>{{ r.k === 1 ? 'Train' : 'Retrain' }}</span><span class="th" :class="{ on: theta }"><Tex :e="`\\theta_${r.k}`" /></span> →</div>
            <div class="note">loss · {{ (demo.steps / 1000).toFixed(0) }}k steps</div>
          </template>
          <div v-else class="arr q">no input for <Tex e="a_2" /> →</div>
        </div>
        <div class="cell">
          <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
            <template v-if="r.k === 1 || second === 'shown'">
              <line :x1="x(0)" :x2="x(2 * Math.PI)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
              <text v-for="(t, i) in ticks" :key="t" :x="x(t)" :y="PH" text-anchor="middle" class="tk">{{ tlab[i] }}</text>
              <path :d="r.e" fill="none" stroke="var(--c-physics)" stroke-width="5" opacity="0.35" />
              <path :d="r.p" fill="none" stroke="var(--c-learned)" stroke-width="2.2" stroke-dasharray="6 3" />
            </template>
            <template v-else>
              <rect x="2" y="2" :width="PW - 4" :height="PH - 4" fill="none" stroke="var(--c-focus)" stroke-dasharray="5 4" rx="4" />
              <text :x="PW / 2" :y="PH / 2 + 10" text-anchor="middle" class="q">?</text>
            </template>
          </svg>
          <div class="tag c-learned"><Tex :e="`u_{\\theta_${r.k}}(T,x)`" /></div>
        </div>
      </div>
    </template>
  </div>
</template>

<style scoped>
.prow { display: flex; flex-direction: column; gap: 4px; }
.head, .row { display: grid; grid-template-columns: 250px 170px 250px; align-items: center; column-gap: 12px; }
.head { font-size: 14px; font-weight: 700; }
.head > div:nth-child(2) { text-align: center; color: var(--fg-muted); }
.cell { position: relative; }
.cell .tag { font-size: 15px; position: absolute; right: 6px; top: 0; }
.tk { font-size: 10px; fill: var(--fg-muted); }
.mid { display: flex; flex-direction: column; align-items: center; gap: 0; }
.arr { font-size: 15px; display: flex; gap: 6px; align-items: baseline; color: var(--fg); }
.arr.q { color: var(--c-focus); font-weight: 600; white-space: nowrap; font-size: 14px; }
.th { padding: 0 4px; border-radius: 3px; transition: background var(--t-fast), color var(--t-fast); }
.th.on { background: color-mix(in srgb, var(--c-learned) 16%, white); color: var(--c-learned); font-weight: 700; }
.note { font-size: 11px; color: var(--fg-muted); }
.q { font-size: 30px; font-weight: 700; fill: var(--c-focus); }
</style>
