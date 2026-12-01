<!--
  FNO demo · TRAINED results (data/demos/fno_burgers.json ← experiments/fno_burgers.py).
  Viscous Burgers, periodic. Learned map G_T: u0 ↦ u(T, ·) at ONE fixed physical time T (no time slider:
  the model predicts nothing in between). FNO vs a CNN of similar size, same data, same loss (rel. L²).
  Cases: held-out test fields at the 10/30/50/70/90th FNO-error percentile + 2 shapes outside the training set.
  step (prop, defaults to $clicks):  0 test #3 (median)   1 test #5 (90th pct)   2 sine (outside training set)   3 + learning curve
  The case chips are live extras (not synced across windows); any click or re-entering the slide resets them.
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { onSlideEnter, useSlideContext } from '@slidev/client'
import * as d3 from 'd3'
import D from '../data/demos/fno_burgers.json'
import P from '../data/demos/pinn_burgers.json'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const PRESET = [2, 4, 5, 5]
const manual = ref<number | null>(null)
watch(s, () => { manual.value = null })
onSlideEnter(() => { manual.value = null })
const ci = computed(() => manual.value ?? PRESET[Math.min(s.value, PRESET.length - 1)])
const c = computed(() => D.cases[ci.value])

const n = D.cases[0].ref.length
const xs = d3.range(n).map(i => i / n)
const W = 590, M = { l: 40, r: 12 }
const x = d3.scaleLinear([0, 1], [M.l, W - M.r])
// one fixed output scale for every case and every model
const yMax = 1.08 * d3.max(D.cases.flatMap(k => [...k.ref, ...k.fno, ...k.cnn].map(Math.abs)))!
const uMax = 1.08 * d3.max(D.cases.flatMap(k => k.u0.map(Math.abs)))!
const HI = 78, HO = 238
const yi = d3.scaleLinear([-uMax, uMax], [HI - 6, 6])
const yo = d3.scaleLinear([-yMax, yMax], [HO - 26, 8])
const line = (arr: number[], y: d3.ScaleLinear<number, number>) => d3.line()(arr.map((v, i) => [x(xs[i]), y(v)] as [number, number]))

const curves = [
  { label: 'FNO', color: 'var(--c-learned)', pts: D.curve.fno.map(p => [p[0], p[1]]) },
  { label: 'CNN', color: 'var(--c-prior)', pts: D.curve.cnn.map(p => [p[0], p[1]]) },
]
const f = (v: number) => (v < 0.01 ? v.toFixed(4) : v.toFixed(3))
const short = (l: string, i: number) => (l.startsWith('test') ? `test ${i + 1}` : l.split(' (')[0])
</script>

<template>
  <div class="fb">
    <div class="main">
      <div class="lbl2"><span class="c-field">input</span> u₀(x) = u(0, x) <span class="muted">· held out from training</span></div>
      <svg :viewBox="`0 0 ${W} ${HI}`" :width="W" :height="HI">
        <line :x1="x(0)" :x2="x(1)" :y1="yi(0)" :y2="yi(0)" stroke="var(--grid)" class="is-grid" />
        <path :d="line(c.u0, yi)" fill="none" stroke="var(--c-field)" stroke-width="2.4" />
      </svg>
      <div class="arrow">↓ <span class="muted">one forward pass:</span> <b>𝒢<sub>θ</sub></b> <span class="muted">→ the whole field at</span> <b class="c-focus">physical time t = T = {{ D.T }}</b></div>
      <svg :viewBox="`0 0 ${W} ${HO}`" :width="W" :height="HO">
        <line :x1="x(0)" :x2="x(1)" :y1="yo(0)" :y2="yo(0)" stroke="var(--grid)" class="is-grid" />
        <text :x="M.l - 6" :y="yo(0) + 4" text-anchor="end" class="tk">0</text>
        <g v-for="v in [-0.5, 0.5]" :key="v"><line :x1="x(0)" :x2="x(1)" :y1="yo(v)" :y2="yo(v)" stroke="var(--grid)" stroke-dasharray="2 4" class="is-grid" />
          <text :x="M.l - 6" :y="yo(v) + 4" text-anchor="end" class="tk">{{ v }}</text></g>
        <text :x="M.l + 4" :y="18" class="ax">u(T, x)</text>
        <text :x="x(1)" :y="HO - 6" text-anchor="end" class="ax">x</text>
        <text :x="x(0)" :y="HO - 10" class="tk">0</text><text :x="x(1) - 14" :y="HO - 10" class="tk">1</text>
        <path :d="line(c.cnn, yo)" fill="none" stroke="var(--c-prior)" stroke-width="2.6" />
        <path :d="line(c.fno, yo)" fill="none" stroke="var(--c-learned)" stroke-width="2.6" />
        <path :d="line(c.ref, yo)" fill="none" stroke="var(--c-physics)" stroke-width="2.2" stroke-dasharray="7 5" />
      </svg>
    </div>

    <div class="side">
      <div class="chips">
        <button v-for="(k, i) in D.cases" :key="i" :class="{ on: i === ci, ood: k.ood }" @click="manual = i; ($event.currentTarget as HTMLElement).blur()">{{ short(k.label, i) }}</button>
      </div>
      <div class="lbl2 muted">{{ c.ood ? 'shape outside the training distribution' : 'random field from the test set (never trained on)' }}</div>
      <div class="leg">
        <div><i class="sw" style="border-top: 2.2px dashed var(--c-physics)" /> reference solver</div>
        <div><i class="sw" style="background: var(--c-learned)" /> <b>FNO</b> <span class="num muted">rel. L² {{ f(c.err_fno) }}</span></div>
        <div><i class="sw" style="background: var(--c-prior)" /> <b>CNN</b> <span class="num muted">rel. L² {{ f(c.err_cnn) }}</span></div>
      </div>
      <div v-if="ci === 2" class="cb">Same u₀ as the PINN demo. The PINN is more accurate here (rel. L² at T {{ P.err.pinn_T.toFixed(4) }}) but trained {{ P.steps / 1000 }}k steps for this one field; the FNO answers any u₀ in one forward pass.</div>
      <div class="tst">test set ({{ D.n_test }} fields), mean rel. L²: <b class="c-learned num">FNO {{ f(D.test_err.fno) }}</b> · <b class="muted num">CNN {{ f(D.test_err.cnn) }}</b></div>
      <div class="layer" :style="{ opacity: s >= 3 ? 1 : 0 }">
        <LearningCurve :series="curves" ylabel="test rel. L²" :width="276" :height="132" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.fb { display: grid; grid-template-columns: 590px 1fr; gap: 18px; font-size: 13.5px; }
.lbl2 { font-size: 12.5px; }
.arrow { font-size: 14px; margin: 0 0 0 40px; }
.side { display: flex; flex-direction: column; gap: 7px; }
.chips { display: flex; flex-wrap: wrap; gap: 5px; }
.chips button { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 1px 7px; font-size: 12.5px; color: var(--navy); }
.chips button.ood { border-style: dashed; }
.chips button.on { background: #fdf1e8; border-color: var(--c-focus); color: var(--c-focus); font-weight: 700; }
.leg { display: flex; flex-direction: column; gap: 3px; }
.sw { display: inline-block; width: 22px; height: 3px; vertical-align: middle; margin-right: 4px; }
.cb { font-size: 12px; color: var(--c-focus); line-height: 1.35; }
.tst { font-size: 12.5px; border-top: 1px solid var(--rule); padding-top: 5px; }
.tk { font-size: 11px; fill: var(--fg-muted); }
.ax { font-size: 14px; font-style: italic; fill: var(--fg-muted); }
</style>
