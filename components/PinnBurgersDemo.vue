<!--
  PINN demo · TRAINED results (data/demos/pinn_burgers.json ← experiments/pinn_burgers.py).
  Viscous Burgers, ν = 0.01, periodic — the SAME problem and initial field as the FNO demo's "test 3".
  Same MLP, same observations (u₀ at 128 points + 16 sensors for t ≤ 0.1);
  PINN = MSE_u + MSE_f, data only = MSE_u. Shared metric: rel. L² error vs the reference solver.
  step (prop, defaults to $clicks), presets of PHYSICAL time t:
    0 t = 0.10 (last observation)   1 t = 0.25   2 t = 0.50 = T (the FNO's output time)   3 + learning curve
  The t slider and Play are live extras (not synced across windows); any click or re-entering the slide resets them.
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
import { useRafFn } from '@vueuse/core'
import * as d3 from 'd3'
import D from '../data/demos/pinn_burgers.json'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const s = computed(() => props.step ?? $clicks.value)

const DT = D.t[1] - D.t[0]
const PRESET = [0.1, 0.25, 0.5, 0.5]
const manual = ref<number | null>(null)
const playing = ref(false)
const reset = () => { manual.value = null; playing.value = false }
watch(s, reset)
onSlideEnter(reset); onSlideLeave(() => { playing.value = false })
const t = computed(() => manual.value ?? PRESET[Math.min(s.value, PRESET.length - 1)])
const k = computed(() => Math.round(t.value / DT))
useRafFn(({ delta }) => {
  if (!playing.value || isPrintMode.value) return
  const nt = (manual.value ?? t.value) + (delta / 1000) * 0.1
  if (nt >= D.T) { manual.value = D.T; playing.value = false } else manual.value = nt
})
const toggle = () => { if (t.value >= D.T) manual.value = 0; else if (manual.value === null) manual.value = t.value; playing.value = !playing.value }

const W = 590, H = 290, M = { l: 40, r: 12, t: 14, b: 30 }
const x = d3.scaleLinear([0, 1], [M.l, W - M.r])
const yM = 1.1 * d3.max([...D.ref, ...D.pinn].flat().map(Math.abs))!
const y = d3.scaleLinear([-yM, yM], [H - M.b, M.t])
const line = (row: number[]) => d3.line()(row.map((v, i) => [x(D.x[i]), y(v)] as [number, number]))
const ref_ = computed(() => line(D.ref[k.value]))
const pinn = computed(() => line(D.pinn[k.value]))
const data = computed(() => line(D.data[k.value]))
// observations at the current time: the whole initial field at t = 0, 16 sensors at 0 < t ≤ t_obs
const obsNow = computed(() => D.obs.t.map((tt, i) => ({ tt, xx: D.obs.x[i] }))
  .filter(o => Math.abs(o.tt - t.value) < DT / 2)
  .map(o => ({ cx: x(o.xx), cy: y(D.ref[k.value][Math.round(o.xx * D.x.length)]) })))

const TW = 270
const tx = d3.scaleLinear([0, D.T], [12, TW - 12])
const obsTimes = [...new Set(D.obs.t)]

const curves = [
  { label: 'PINN', color: 'var(--c-learned)', pts: D.curve.pinn },
  { label: 'data only', color: 'var(--c-prior)', pts: D.curve.data },
]
</script>

<template>
  <div class="ps">
    <div class="main">
      <div class="tnow"><span class="muted">physical time</span> <b class="num">t = {{ t.toFixed(2) }}</b>
        <span v-if="t <= D.t_obs + 1e-9" class="c-field"> · observed</span><span v-else class="muted"> · no observations</span></div>
      <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
        <line :x1="x(0)" :x2="x(1)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
        <g v-for="v in [-0.5, 0.5]" :key="v"><line :x1="x(0)" :x2="x(1)" :y1="y(v)" :y2="y(v)" stroke="var(--grid)" stroke-dasharray="2 4" class="is-grid" />
          <text :x="M.l - 6" :y="y(v) + 4" text-anchor="end" class="tk">{{ v }}</text></g>
        <text :x="M.l - 6" :y="y(0) + 4" text-anchor="end" class="tk">0</text>
        <text :x="x(1)" :y="H - 6" text-anchor="end" class="ax">x</text>
        <text :x="x(0)" :y="H - 12" class="tk">0</text><text :x="x(1) - 14" :y="H - 12" class="tk">1</text>
        <text :x="M.l + 4" :y="M.t + 4" class="ax">u(t, x)</text><text :x="x(1)" :y="M.t + 4" text-anchor="end" class="tk">periodic in x</text>
        <path :d="data" fill="none" stroke="var(--c-prior)" stroke-width="3" />
        <path :d="pinn" fill="none" stroke="var(--c-learned)" stroke-width="3" />
        <path :d="ref_" fill="none" stroke="var(--c-physics)" stroke-width="2.4" stroke-dasharray="7 5" />
        <circle v-for="(o, i) in obsNow" :key="i" :cx="o.cx" :cy="o.cy" :r="obsNow.length > 20 ? 2.6 : 5" fill="var(--c-field)" stroke="#fff" stroke-width="1" />
      </svg>
      <div class="ctl">
        <button @click="toggle(); ($event.currentTarget as HTMLElement).blur()">{{ playing ? '❚❚' : '▶' }}</button>
        <input type="range" @change="($event.target as HTMLElement).blur()" min="0" :max="D.T" step="0.01" :value="t" @input="manual = +($event.target as HTMLInputElement).value; playing = false">
        <span class="muted">drag physical time t</span>
      </div>
    </div>

    <div class="side">
      <div class="leg">
        <div><i class="sw" style="border-top: 2.4px dashed var(--c-physics)" /> reference solver</div>
        <div><i class="sw" style="background: var(--c-learned)" /> <b>PINN</b> <span class="muted">MSE<sub>u</sub> + MSE<sub>f</sub></span></div>
        <div><i class="sw" style="background: var(--c-prior)" /> <b>data only</b> <span class="muted">MSE<sub>u</sub></span></div>
        <div><i class="dot" /> observations <span class="muted">(same for both)</span></div>
      </div>

      <svg :viewBox="`0 0 ${TW} 50`" :width="TW" height="50" class="tl">
        <rect :x="tx(0)" y="12" :width="tx(D.t_obs) - tx(0)" height="14" fill="var(--c-field)" opacity="0.18" />
        <line v-for="o in obsTimes" :key="o" :x1="tx(o)" :x2="tx(o)" y1="12" y2="26" stroke="var(--c-field)" stroke-width="1.5" />
        <line :x1="tx(0)" :x2="tx(D.T)" y1="26" y2="26" stroke="var(--fg-muted)" />
        <text :x="tx(0)" y="42" text-anchor="middle" class="tk">0</text>
        <text :x="tx(D.T) + 10" y="42" text-anchor="end" class="tk">T = {{ D.T }}</text>
        <text :x="tx(D.t_obs) + 2" y="9" text-anchor="middle" class="tk c-field">observed</text>
        <path :d="`M${tx(t)},12 l-5,-8 h10 z`" fill="var(--c-focus)" />
        <line :x1="tx(t)" :x2="tx(t)" y1="12" y2="30" stroke="var(--c-focus)" stroke-width="2" />
      </svg>

      <table class="err"><tbody>
        <tr><th>rel. L² error vs ref.</th><th>all t</th><th>t &gt; {{ D.t_obs }}</th><th>t = T</th></tr>
        <tr><td class="c-learned">PINN</td><td class="num">{{ D.err.pinn.toFixed(3) }}</td><td class="num">{{ D.err.pinn_late.toFixed(3) }}</td><td class="num">{{ D.err.pinn_T.toFixed(3) }}</td></tr>
        <tr><td class="muted">data only</td><td class="num">{{ D.err.data.toFixed(3) }}</td><td class="num">{{ D.err.data_late.toFixed(3) }}</td><td class="num">{{ D.err.data_T.toFixed(3) }}</td></tr>
      </tbody></table>
      <div class="lbl3 muted">Same equation and u₀ as the FNO demo.</div>

      <div class="layer lcw" :style="{ opacity: s >= 3 ? 1 : 0 }">
        <LearningCurve :series="curves" ylabel="rel. L² error" :width="270" :height="122" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.ps { display: grid; grid-template-columns: 590px 1fr; gap: 18px; font-size: 13.5px; }
.tnow { font-size: 17px; margin-bottom: 2px; }
.tnow b { color: var(--c-focus); }
.ctl { display: flex; align-items: center; gap: 10px; font-size: 12.5px; }
.ctl input { width: 380px; accent-color: var(--c-focus); }
.ctl button { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 0 10px; color: var(--navy); }
.side { display: flex; flex-direction: column; gap: 7px; padding-top: 4px; }
.leg { display: flex; flex-direction: column; gap: 3px; }
.sw { display: inline-block; width: 22px; height: 3px; vertical-align: middle; margin-right: 4px; }
.dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; background: var(--c-field); margin: 0 9px 0 6px; }
.tk { font-size: 11px; fill: var(--fg-muted); }
.tk.c-field { fill: var(--c-field); }
.ax { font-size: 14px; font-style: italic; fill: var(--fg-muted); }
.err { border-collapse: collapse; font-size: 12.5px; }
.err th { font-weight: 600; color: var(--fg-muted); text-align: left; padding: 1px 6px 1px 0; font-size: 11.5px; }
.err td { padding: 1px 6px 1px 0; border-top: 1px solid var(--rule); }
.err td.num { text-align: right; }
.lbl3 { font-size: 11.5px; }
</style>
