<!--
  FNO demo · TRAINED results (data/demos/fno_burgers.json ← experiments/fno_burgers.py).
  Viscous Burgers, periodic. Learned operator u₀ ↦ (u(t₁,·), …, u(t₅₀,·)), t_k = 0.01k, all 50 fields from ONE
  forward pass, so the time slider steps only through times the model actually predicts (no interpolation).
  FNO vs a CNN of similar size, same data, same loss (rel. L² averaged over the 50 times).
  Cases: five held-out test fields (test 3 = the PINN demo's u₀) + 2 shapes outside the training set.
  step (prop, defaults to $clicks), presets (case, t):  0 test 3, t = T   1 test 5, t = T   2 sine, t = T   3 + learning curve
  Case chips, time slider and Play are live extras (not synced across windows); any click or re-entering the slide resets them.
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
import { useRafFn } from '@vueuse/core'
import * as d3 from 'd3'
import D from '../data/demos/fno_burgers.json'
import P from '../data/demos/pinn_burgers.json'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const s = computed(() => props.step ?? $clicks.value)

const KT = D.t.length - 1 // index of t = T
const PRESET = [{ c: 2, k: KT }, { c: 4, k: KT }, { c: 5, k: KT }, { c: 5, k: KT }]
const manual = ref<{ c: number, k: number } | null>(null)
const playing = ref(false)
const reset = () => { manual.value = null; playing.value = false }
watch(s, reset)
onSlideEnter(reset); onSlideLeave(() => { playing.value = false })
const st = computed(() => manual.value ?? PRESET[Math.min(s.value, PRESET.length - 1)])
const ci = computed(() => st.value.c)
const ki = computed(() => Math.round(st.value.k))
const c = computed(() => D.cases[ci.value])
const setCase = (i: number) => { manual.value = { c: i, k: st.value.k }; playing.value = false }
const setK = (k: number) => { manual.value = { c: ci.value, k }; playing.value = false }
useRafFn(({ delta }) => {
  if (!playing.value || isPrintMode.value || !manual.value) return
  const k = manual.value.k + (delta / 1000) * 12 // 12 predicted frames per second
  if (k >= KT) { manual.value = { ...manual.value, k: KT }; playing.value = false } else manual.value = { ...manual.value, k }
})
const toggle = () => {
  if (!manual.value || st.value.k >= KT) manual.value = { c: ci.value, k: st.value.k >= KT ? 0 : st.value.k }
  playing.value = !playing.value
}

const n = D.n
const xs = d3.range(n).map(i => i / n)
const W = 590, M = { l: 40, r: 12 }
const x = d3.scaleLinear([0, 1], [M.l, W - M.r])
const uMax = 1.08 * d3.max(D.cases.flatMap(k => k.u0.map(Math.abs)))!
const HI = 70, HO = 214
const yi = d3.scaleLinear([-uMax, uMax], [HI - 6, 6])
// one output scale per case, shared by all three curves and all 50 times
const yo = computed(() => {
  const m = 1.08 * d3.max([c.value.ref, c.value.fno, c.value.cnn].flat(2).map(Math.abs))!
  return d3.scaleLinear([-m, m], [HO - 26, 8])
})
const yt = computed(() => yo.value.ticks(4).filter(v => v !== 0))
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
      <div class="arrow">↓ <span class="muted">one forward pass:</span> <b>𝒢<sub>θ</sub></b> <span class="muted">→ 50 fields, t = 0.01 … {{ D.T }} · showing</span> <b class="c-focus num">physical time t = {{ D.t[ki].toFixed(2) }}</b></div>
      <svg :viewBox="`0 0 ${W} ${HO}`" :width="W" :height="HO">
        <line :x1="x(0)" :x2="x(1)" :y1="yo(0)" :y2="yo(0)" stroke="var(--grid)" class="is-grid" />
        <text :x="M.l - 6" :y="yo(0) + 4" text-anchor="end" class="tk">0</text>
        <g v-for="v in yt" :key="v"><line :x1="x(0)" :x2="x(1)" :y1="yo(v)" :y2="yo(v)" stroke="var(--grid)" stroke-dasharray="2 4" class="is-grid" />
          <text :x="M.l - 6" :y="yo(v) + 4" text-anchor="end" class="tk">{{ v }}</text></g>
        <text :x="M.l + 4" :y="18" class="ax">u(t, x)</text>
        <text :x="x(1)" :y="HO - 6" text-anchor="end" class="ax">x</text>
        <text :x="x(0)" :y="HO - 10" class="tk">0</text><text :x="x(1) - 14" :y="HO - 10" class="tk">1</text>
        <path :d="line(c.cnn[ki], yo)" fill="none" stroke="var(--c-prior)" stroke-width="2.6" />
        <path :d="line(c.fno[ki], yo)" fill="none" stroke="var(--c-learned)" stroke-width="2.6" />
        <path :d="line(c.ref[ki], yo)" fill="none" stroke="var(--c-physics)" stroke-width="2.2" stroke-dasharray="7 5" />
      </svg>
      <div class="ctl">
        <button @click="toggle(); ($event.currentTarget as HTMLElement).blur()">{{ playing ? '❚❚' : '▶' }}</button>
        <input type="range" @change="($event.target as HTMLElement).blur()" min="0" :max="KT" step="1" :value="ki" @input="setK(+($event.target as HTMLInputElement).value)">
        <span class="muted">predicted times only</span>
      </div>
    </div>

    <div class="side">
      <div class="chips">
        <button v-for="(k, i) in D.cases" :key="i" :class="{ on: i === ci, ood: k.ood }" @click="setCase(i); ($event.currentTarget as HTMLElement).blur()">{{ short(k.label, i) }}</button>
      </div>
      <div class="lbl2 muted">{{ c.ood ? 'shape outside the training distribution' : 'random field from the test set (never trained on)' }}</div>
      <div class="leg">
        <div><i class="sw" style="border-top: 2.2px dashed var(--c-physics)" /> reference solver</div>
        <div><i class="sw" style="background: var(--c-learned)" /> <b>FNO</b> <span class="num muted">rel. L² {{ f(c.err_fno_t[ki]) }}</span></div>
        <div><i class="sw" style="background: var(--c-prior)" /> <b>CNN</b> <span class="num muted">rel. L² {{ f(c.err_cnn_t[ki]) }}</span></div>
      </div>
      <div v-if="ci === 2" class="cb">Same u₀ as the PINN demo. At T the PINN reached rel. L² {{ P.err.pinn_T.toFixed(4) }} (FNO {{ f(c.err_fno) }}), but trained {{ P.steps / 1000 }}k steps for this one field; the FNO answers any u₀ in one forward pass.</div>
      <div class="tst">test set ({{ D.n_test }} fields), mean rel. L²<br>all 50 times: <b class="c-learned num">FNO {{ f(D.test_err.fno) }}</b> · <b class="muted num">CNN {{ f(D.test_err.cnn) }}</b><br>at t = T: <b class="c-learned num">FNO {{ f(D.test_err.fno_T) }}</b> · <b class="muted num">CNN {{ f(D.test_err.cnn_T) }}</b></div>
      <div class="layer" :style="{ opacity: s >= 3 ? 1 : 0 }">
        <LearningCurve :series="curves" ylabel="test rel. L²" :width="276" :height="118" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.fb { display: grid; grid-template-columns: 590px 1fr; gap: 18px; font-size: 13.5px; }
.lbl2 { font-size: 12.5px; }
.arrow { font-size: 14px; margin: 0 0 0 40px; }
.ctl { display: flex; align-items: center; gap: 10px; font-size: 12.5px; }
.ctl input { width: 380px; accent-color: var(--c-focus); }
.ctl button { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 0 10px; color: var(--navy); }
.side { display: flex; flex-direction: column; gap: 6px; }
.chips { display: flex; flex-wrap: wrap; gap: 5px; }
.chips button { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 1px 7px; font-size: 12.5px; color: var(--navy); }
.chips button.ood { border-style: dashed; }
.chips button.on { background: #fdf1e8; border-color: var(--c-focus); color: var(--c-focus); font-weight: 700; }
.leg { display: flex; flex-direction: column; gap: 3px; }
.sw { display: inline-block; width: 22px; height: 3px; vertical-align: middle; margin-right: 4px; }
.cb { font-size: 12px; color: var(--c-focus); line-height: 1.35; }
.tst { font-size: 12px; border-top: 1px solid var(--rule); padding-top: 5px; line-height: 1.45; }
.tk { font-size: 11px; fill: var(--fg-muted); }
.ax { font-size: 14px; font-style: italic; fill: var(--fg-muted); }
</style>
