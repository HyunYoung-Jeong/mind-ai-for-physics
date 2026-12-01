<!--
  S14 · autoregressive rollout on Lorenz-63 (σ = 10, ρ = 28, β = 8/3). COMPUTED, no training:
  "true" flow map Φ = 5 RK4 substeps of 0.01 (Δt = 0.05); "model" Φ_θ = the same map with ρ = 28.01, a stand-in for a
  learned map whose one-step error is tiny. Both rolled out from the same u_0.
  step: 0 one-step error only   1 rollouts of x(t) (pointwise divergence)   2+ long-run histograms of x (statistics agree)
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import * as d3 from 'd3'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

type V3 = [number, number, number]
const rhs = (u: V3, rho: number): V3 => [10 * (u[1] - u[0]), u[0] * (rho - u[2]) - u[1], u[0] * u[1] - (8 / 3) * u[2]]
const rk4 = (u: V3, h: number, rho: number): V3 => {
  const add = (a: V3, b: V3, c: number): V3 => [a[0] + c * b[0], a[1] + c * b[1], a[2] + c * b[2]]
  const k1 = rhs(u, rho), k2 = rhs(add(u, k1, h / 2), rho), k3 = rhs(add(u, k2, h / 2), rho), k4 = rhs(add(u, k3, h), rho)
  return [0, 1, 2].map(i => u[i] + (h / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])) as V3
}
const flow = (u: V3, rho: number) => { let v = u; for (let i = 0; i < 5; i++) v = rk4(v, 0.01, rho); return v }
const DT = 0.05, RHO_M = 28.01

let u: V3 = [1, 1, 1]
for (let i = 0; i < 400; i++) u = flow(u, 28) // onto the attractor
const u0 = u
const N = 600 // t = 0 … 30
const tru: V3[] = [u0], mod: V3[] = [u0]
for (let n = 0; n < N; n++) { tru.push(flow(tru[n], 28)); mod.push(flow(mod[n], RHO_M)) }
// one-step error measured on true states
const relErr = d3.mean(tru.slice(0, N), v => { const a = flow(v, 28), b = flow(v, RHO_M); return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) / Math.hypot(...a) })!
const tSplit = (tru.findIndex((v, n) => Math.abs(v[0] - mod[n][0]) > 3) * DT)
// long-run statistics of x
const L = 30000
const hist = (rho: number) => { let v = u0; const xs: number[] = []; for (let n = 0; n < L; n++) { v = flow(v, rho); xs.push(v[0]) } return xs }
const bins = d3.bin().domain([-20, 20]).thresholds(d3.range(-20, 20.01, 2))
const toDens = (xs: number[]) => bins(xs).map(b => ({ x0: b.x0!, x1: b.x1!, p: b.length / xs.length / 2 }))
const hT = toDens(hist(28)), hM = toDens(hist(RHO_M))

const W = 560, H = 170
const tx = d3.scaleLinear([0, N * DT], [36, W - 8]), ty = d3.scaleLinear([-20, 20], [H - 20, 8])
const line = (arr: V3[]) => d3.line()(arr.map((v, n) => [tx(n * DT), ty(v[0])] as [number, number]))!
const HW = 300, HH = 150 // labels drawn just below
const hx = d3.scaleLinear([-20, 20], [30, HW - 8]), hy = d3.scaleLinear([0, d3.max([...hT, ...hM], b => b.p)! * 1.1], [HH - 20, 8])
const step = (h: typeof hT) => d3.line().curve(d3.curveStepAfter)([...h.map(b => [hx(b.x0), hy(b.p)] as [number, number]), [hx(20), hy(h.at(-1)!.p)]])!
defineExpose({ relErr, tSplit })
</script>

<template>
  <div class="rl">
    <div class="one">one-step error of Φ<sub>θ</sub> on true states: <b>{{ (relErr * 100).toFixed(2) }}%</b> <span class="muted">(relative, mean)</span></div>
    <div class="layer" :style="{ opacity: s >= 1 ? 1 : 0 }">
      <div class="lg1"><span class="c-field">— true Φ</span><span class="c-learned">- - model Φ<sub>θ</sub> (ρ = 28.01)</span></div>
      <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
        <line :x1="tx(0)" :x2="tx(N * DT)" :y1="ty(0)" :y2="ty(0)" stroke="var(--grid)" class="is-grid" />
        <path :d="line(tru)" fill="none" stroke="var(--c-field)" stroke-width="1.6" />
        <path :d="line(mod)" fill="none" stroke="var(--c-learned)" stroke-width="1.6" stroke-dasharray="4 2" />
        <line :x1="tx(tSplit)" :x2="tx(tSplit)" y1="6" :y2="H - 20" stroke="var(--c-focus)" stroke-dasharray="3 3" />
        <text :x="tx(tSplit) + 4" y="16" class="t" style="fill: var(--c-focus)">paths split, t ≈ {{ tSplit.toFixed(1) }}</text>
        <text :x="tx(N * DT)" :y="H - 4" text-anchor="end" class="t">t (rollout of {{ N }} steps, Δt = {{ DT }})</text>
        <text x="2" y="14" class="t">x(t)</text>
      </svg>
    </div>
    <div class="layer stat" :style="{ opacity: s >= 2 ? 1 : 0 }">
      <svg :viewBox="`0 0 ${HW} ${HH + 10}`" :width="HW" :height="HH + 10">
        <path :d="step(hT)" fill="none" stroke="var(--c-field)" stroke-width="2" />
        <path :d="step(hM)" fill="none" stroke="var(--c-learned)" stroke-width="2" stroke-dasharray="4 2" />
        <text v-for="v in [-20, 0, 20]" :key="v" :x="hx(v)" :y="HH - 8" text-anchor="middle" class="t">{{ v }}</text>
        <text :x="HW / 2" :y="HH + 6" text-anchor="middle" class="t">x over {{ L.toLocaleString() }} steps: distribution</text>
      </svg>
      <div class="lg"><span class="muted">same long-run statistics</span></div>
    </div>
  </div>
</template>

<style scoped>
.rl { display: flex; flex-direction: column; gap: 4px; }
.one { font-size: 14px; }
.one b { color: var(--c-learned); }
.t { font-size: 11px; fill: var(--fg-muted); }
.stat { display: flex; align-items: center; gap: 14px; }
.lg { font-size: 12.5px; line-height: 1.6; }
.lg1 { display: flex; justify-content: flex-end; gap: 18px; font-size: 14px; font-weight: 600; padding-right: 8px; }
</style>
