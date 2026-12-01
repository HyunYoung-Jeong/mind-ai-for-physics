<!--
  MeshGraphNet demo · TRAINED results (data/demos/mgn_wave.json ← experiments/mgn_wave.py).
  Membrane wave u_tt = c²∇²u around a rigid cylinder, unstructured mesh. Learned simulator predicts the per-node
  acceleration for one model step Δt; rollout feeds its own predictions back. Baseline: same MLPs, no message passing.
  step (prop, defaults to $clicks), presets of ROLLOUT STEP n (physical time t = t₀ + nΔt):
    0 n = 1 (one predicted step from the true state)   1 n = 25   2 n = 100   3 + learning curve
  Slider and Play are live extras (not synced across windows); any click or re-entering the slide resets them.
-->
<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
import { useRafFn } from '@vueuse/core'
import * as d3 from 'd3'
import D from '../data/demos/mgn_wave.json'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const s = computed(() => props.step ?? $clicks.value)

const PRESET = [1, 25, 100, 100]
const manual = ref<number | null>(null)
const playing = ref(false)
const reset = () => { manual.value = null; playing.value = false }
watch(s, reset)
onSlideEnter(reset); onSlideLeave(() => { playing.value = false })
const n = computed(() => Math.round(manual.value ?? PRESET[Math.min(s.value, PRESET.length - 1)]))
useRafFn(({ delta }) => {
  if (!playing.value || isPrintMode.value) return
  const nn = (manual.value ?? n.value) + (delta / 1000) * 25
  if (nn >= D.roll) { manual.value = D.roll; playing.value = false } else manual.value = nn
})
const toggle = () => { if (n.value >= D.roll) manual.value = 0; else if (manual.value === null) manual.value = n.value; playing.value = !playing.value }
const tPhys = computed(() => (D.n0 + n.value) * D.dt)

// ---- rasterize per-node values on the triangle mesh (barycentric weights precomputed once) ----
const PW = 270, PH = Math.round(PW * D.ly / D.lx), SC = 2
const RW = PW * SC, RH = PH * SC
const pts = D.pts as number[][], tris = D.tri as number[][]
const pix = new Int32Array(RW * RH * 3).fill(-1), wts = new Float32Array(RW * RH * 3)
for (const [a, b, c] of tris) {
  const P = [pts[a], pts[b], pts[c]].map(([px, py]) => [px / D.lx * RW, (1 - py / D.ly) * RH])
  const det = (P[1][1] - P[2][1]) * (P[0][0] - P[2][0]) + (P[2][0] - P[1][0]) * (P[0][1] - P[2][1])
  const x0 = Math.max(0, Math.floor(Math.min(P[0][0], P[1][0], P[2][0]))), x1 = Math.min(RW - 1, Math.ceil(Math.max(P[0][0], P[1][0], P[2][0])))
  const y0 = Math.max(0, Math.floor(Math.min(P[0][1], P[1][1], P[2][1]))), y1 = Math.min(RH - 1, Math.ceil(Math.max(P[0][1], P[1][1], P[2][1])))
  for (let yy = y0; yy <= y1; yy++) {
    for (let xx = x0; xx <= x1; xx++) {
      const qx = xx + 0.5, qy = yy + 0.5
      const l1 = ((P[1][1] - P[2][1]) * (qx - P[2][0]) + (P[2][0] - P[1][0]) * (qy - P[2][1])) / det
      const l2 = ((P[2][1] - P[0][1]) * (qx - P[2][0]) + (P[0][0] - P[2][0]) * (qy - P[2][1])) / det
      const l3 = 1 - l1 - l2
      if (l1 < -1e-6 || l2 < -1e-6 || l3 < -1e-6) continue
      const o = (yy * RW + xx) * 3
      pix[o] = a; pix[o + 1] = b; pix[o + 2] = c; wts[o] = l1; wts[o + 1] = l2; wts[o + 2] = l3
    }
  }
}
const VMAX = 0.25
const cmap = (v: number) => d3.rgb(d3.interpolateRdBu(0.5 - 0.5 * Math.max(-1, Math.min(1, v / VMAX))))
const LUT = d3.range(256).map(i => cmap(-VMAX + (2 * VMAX * i) / 255))

const PANELS = [
  { key: 'ref', title: 'reference solver', cls: 'c-physics' },
  { key: 'mgn', title: `MeshGraphNet · ${D.L} message-passing blocks`, cls: 'c-learned' },
  { key: 'base', title: 'node-only MLP · no messages', cls: 'muted' },
] as const
const cvs = ref<HTMLCanvasElement[]>([])
function draw() {
  PANELS.forEach((p, k) => {
    const cv = cvs.value[k]
    if (!cv) return
    const u = (D as any)[p.key][n.value] as number[]
    const ctx = cv.getContext('2d')!
    const img = ctx.createImageData(RW, RH)
    for (let i = 0; i < RW * RH; i++) {
      const o = i * 3
      if (pix[o] < 0) { img.data[4 * i + 3] = 0; continue }
      const v = wts[o] * u[pix[o]] + wts[o + 1] * u[pix[o + 1]] + wts[o + 2] * u[pix[o + 2]]
      const c = LUT[Math.max(0, Math.min(255, Math.round((v + VMAX) / (2 * VMAX) * 255)))]
      img.data[4 * i] = c.r; img.data[4 * i + 1] = c.g; img.data[4 * i + 2] = c.b; img.data[4 * i + 3] = 255
    }
    ctx.putImageData(img, 0, 0)
  })
}
onMounted(draw)
watch(n, draw)
const grad = `linear-gradient(90deg, ${d3.range(0, 1.001, 0.125).map(t => cmap(-VMAX + 2 * VMAX * t).formatHex()).join(', ')})`
const cyl = { cx: D.cyl[0] / D.lx * PW, cy: (1 - D.cyl[1] / D.ly) * PH, r: D.cyl[2] / D.lx * PW }

// ---- rollout error vs physical time (shared metric: RMSE vs reference over interior nodes) ----
const EW = 470, EH = 112, EM = { l: 44, r: 10, t: 8, b: 30 }
const ex = d3.scaleLinear([0, D.roll], [EM.l, EW - EM.r])
const ey = d3.scaleLinear([0, Math.max(d3.max(D.rmse.base)!, D.rmse.signal) * 1.05], [EH - EM.b, EM.t])
const eline = (a: number[]) => d3.line()(a.map((v, i) => [ex(i), ey(v)] as [number, number]))
const tTicks = d3.range(0, D.roll + 1, 25)
const fmt = (v: number) => (v < 0.01 ? v.toExponential(1) : v.toFixed(3))

const curves = [
  { label: 'MeshGraphNet', color: 'var(--c-learned)', pts: D.curve.mgn },
  { label: 'node-only', color: 'var(--c-prior)', pts: D.curve.base },
]
</script>

<template>
  <div class="mw">
    <div class="panels">
      <div v-for="(p, k) in PANELS" :key="p.key" class="pn">
        <div class="pt" :class="p.cls">{{ p.title }}</div>
        <div class="box">
          <canvas :ref="el => { if (el) cvs[k] = el as HTMLCanvasElement }" :width="RW" :height="RH" :style="{ width: `${PW}px`, height: `${PH}px` }" />
          <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH" class="ov"><circle :cx="cyl.cx" :cy="cyl.cy" :r="cyl.r" fill="#cfd6dd" stroke="var(--grid)" stroke-width="1" /></svg>
        </div>
      </div>
    </div>

    <div class="row2">
      <div>
        <div class="tnow">
          <span class="muted">rollout step</span> <b class="num">n = {{ n }}</b>&nbsp;<span class="muted">· physical time</span> <b class="num c-focus">t = {{ tPhys.toFixed(2) }}</b>
          <span v-if="n === 0" class="c-field"> · true starting state</span>
          <span v-else-if="n === 1" class="c-focus"> · one step from the true state</span>
          <span v-else class="muted"> · fed its own predictions {{ n }}×</span>
        </div>
        <svg :viewBox="`0 0 ${EW} ${EH}`" :width="EW" :height="EH">
          <line v-for="v in ey.ticks(3)" :key="v" :x1="EM.l" :x2="EW - EM.r" :y1="ey(v)" :y2="ey(v)" stroke="var(--grid)" class="is-grid" />
          <text v-for="v in ey.ticks(3)" :key="`l${v}`" :x="EM.l - 4" :y="ey(v) + 4" text-anchor="end" class="tk">{{ v }}</text>
          <line :x1="EM.l" :x2="EW - EM.r" :y1="ey(D.rmse.signal)" :y2="ey(D.rmse.signal)" stroke="var(--c-physics)" stroke-dasharray="4 3" />
          <text :x="EW - EM.r - 2" :y="ey(D.rmse.signal) + 12" text-anchor="end" class="tk c-physics halo">RMS of the wave itself</text>
          <path :d="eline(D.rmse.base)" fill="none" stroke="var(--c-prior)" stroke-width="2.2" />
          <path :d="eline(D.rmse.mgn)" fill="none" stroke="var(--c-learned)" stroke-width="2.2" />
          <line :x1="ex(n)" :x2="ex(n)" :y1="EM.t" :y2="EH - EM.b" stroke="var(--c-focus)" stroke-width="1.5" />
          <text v-for="v in tTicks" :key="`t${v}`" :x="ex(v)" :y="EH - EM.b + 13" text-anchor="middle" class="tk">{{ v }}</text>
          <text :x="(EM.l + EW - EM.r) / 2" :y="EH - 3" text-anchor="middle" class="tk">rollout step n (physical time t = t₀ + n·{{ D.dt }})</text>
          <text :x="10" :y="(EM.t + EH - EM.b) / 2" text-anchor="middle" class="tk" :transform="`rotate(-90 10 ${(EM.t + EH - EM.b) / 2})`">RMSE vs ref.</text>
        </svg>
        <div class="ctl">
          <button @click="toggle(); ($event.currentTarget as HTMLElement).blur()">{{ playing ? '❚❚' : '▶' }}</button>
          <input type="range" @change="($event.target as HTMLElement).blur()" min="0" :max="D.roll" step="1" :value="n" @input="manual = +($event.target as HTMLInputElement).value; playing = false">
        </div>
      </div>
      <div class="side">
        <div class="cbar"><span class="num">−{{ VMAX }}</span><i :style="{ background: grad }" /><span class="num">+{{ VMAX }}</span> <span class="muted">u</span></div>
        <table class="err"><tbody>
          <tr><th>RMSE vs ref.</th><th>at n = {{ n }}</th><th>1 step from true state*</th></tr>
          <tr><td class="c-learned">MeshGraphNet</td><td class="num">{{ fmt(D.rmse.mgn[n]) }}</td><td class="num">{{ fmt(D.onestep.mgn) }}</td></tr>
          <tr><td class="muted">node-only</td><td class="num">{{ fmt(D.rmse.base[n]) }}</td><td class="num">{{ fmt(D.onestep.base) }}</td></tr>
        </tbody></table>
        <div class="lbl3 muted">* mean over the held-out trajectory</div>
        <div class="layer" :style="{ opacity: s >= 3 ? 1 : 0 }">
          <LearningCurve :series="curves" ylabel="1-step RMSE" :width="270" :height="100" />
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.mw { font-size: 13px; }
.panels { display: grid; grid-template-columns: repeat(3, 270px); gap: 16px; justify-content: center; }
.pt { font-size: 12.5px; font-weight: 600; margin-bottom: 2px; }
.box { position: relative; width: 270px; line-height: 0; border: 1px solid var(--rule); }
.ov { position: absolute; left: 0; top: 0; }
.row2 { display: grid; grid-template-columns: 470px 1fr; gap: 22px; margin-top: 4px; }
.halo { paint-order: stroke; stroke: #fff; stroke-width: 3px; }
.tnow { font-size: 14px; }
.ctl { display: flex; gap: 10px; align-items: center; margin-top: -2px; }
.ctl input { width: 400px; accent-color: var(--c-focus); }
.ctl button { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 0 10px; color: var(--navy); }
.side { display: flex; flex-direction: column; gap: 3px; }
.cbar { display: flex; align-items: center; gap: 6px; font-size: 11.5px; }
.cbar i { display: inline-block; width: 140px; height: 9px; border-radius: 2px; }
.err { border-collapse: collapse; font-size: 12.5px; }
.err th { font-weight: 600; color: var(--fg-muted); text-align: left; padding: 1px 8px 1px 0; font-size: 11.5px; }
.err td { padding: 1px 8px 1px 0; border-top: 1px solid var(--rule); }
.err td.num { text-align: right; }
.lbl3 { font-size: 10.5px; line-height: 1.3; }
.tk { font-size: 10.5px; fill: var(--fg-muted); }
.tk.c-physics { fill: var(--c-physics); }
</style>
