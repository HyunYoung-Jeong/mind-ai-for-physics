<!--
  S7 · FNO companion, synced to the clicks on Li et al. Fig. 2.
  One channel of a field on a periodic grid (N = 64), computed in the browser with a real DFT.
    0 (a) a(x) → P (lift to channels) → layers → Q → u(x)       [shapes only]
    1 (b) one layer: input feature v(x) and the two paths
    2 Fourier path: |DFT| of v, keep k ≤ k_max, multiply by R_k, inverse DFT → K v (input v dashed grey for comparison)
    3 pointwise path: W v(x)
    4 add + σ (GELU) → v_next(x)
  R_k and W are ILLUSTRATIVE fixed weights (R_k = e^{−k/5}, W = 0.5), not a trained FNO.
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import * as d3 from 'd3'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const N = 64, KMAX = 8, Wt = 0.5
const xs = d3.range(N).map(i => i / N)
// input feature: a broad hot spot + a narrow, sharp one (the narrow one carries the high-k content)
const v = xs.map(x => Math.exp(-0.5 * ((x - 0.35) / 0.1) ** 2) + 0.7 * Math.exp(-0.5 * ((x - 0.72) / 0.022) ** 2))
// real DFT, k = 0..N/2
const K = d3.range(N / 2 + 1)
const re = K.map(k => d3.sum(v, (y, n) => y * Math.cos(2 * Math.PI * k * n / N)))
const im = K.map(k => -d3.sum(v, (y, n) => y * Math.sin(2 * Math.PI * k * n / N)))
const mag = K.map(k => Math.hypot(re[k], im[k]) / N * (k === 0 ? 1 : 2))
const R = K.map(k => (k <= KMAX ? Math.exp(-k / 5) : 0))
// inverse DFT of R·V (truncated)
const kv = xs.map((_, n) => d3.sum(K, k => {
  if (R[k] === 0) return 0
  const c = (k === 0 || k === N / 2) ? 1 : 2
  return c * R[k] * (re[k] * Math.cos(2 * Math.PI * k * n / N) - im[k] * Math.sin(2 * Math.PI * k * n / N)) / N
}))
const wv = v.map(y => Wt * y)
const gelu = (z: number) => 0.5 * z * (1 + Math.tanh(Math.sqrt(2 / Math.PI) * (z + 0.044715 * z ** 3)))
const out = v.map((_, n) => gelu(kv[n] + wv[n]))

// mini plot helper
const PW = 140, PH = 52
const fx = d3.scaleLinear([0, 1], [4, PW - 4])
const fy = d3.scaleLinear([-0.15, 1.1], [PH - 4, 4])
const path = (arr: number[]) => d3.line()(arr.map((y, n) => [fx(xs[n]), fy(y)] as [number, number]))
const BW = 150, BH = 52
const bx = d3.scaleBand(K.map(String), [4, BW - 4]).padding(0.2)
const by = d3.scaleLinear([0, d3.max(mag)!], [BH - 4, 6])
// (a) channel curves after lifting (illustrative)
const lift = [0.9, -0.5, 0.35].map((w, c) => v.map((y, n) => w * y + 0.15 * c * Math.cos(2 * Math.PI * xs[n])))
</script>

<template>
  <div class="fl">
    <!-- (a) whole pipeline -->
    <div v-if="s === 0" class="pipe">
      <div class="st"><svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW * 0.75" :height="PH * 0.75"><path :d="path(v)" fill="none" stroke="var(--c-field)" stroke-width="2.5" /></svg><span>a(x) on a grid</span></div>
      <span class="ar">→ P →</span>
      <div class="st"><svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW * 0.75" :height="PH * 0.75"><path v-for="(c, i) in lift" :key="i" :d="path(c)" fill="none" stroke="var(--c-learned)" stroke-width="1.6" :opacity="1 - i * 0.25" /></svg><span>d<sub>v</sub> channels per point</span></div>
      <span class="ar">→ L layers → Q →</span>
      <div class="st"><svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW * 0.75" :height="PH * 0.75"><path :d="path(out)" fill="none" stroke="var(--c-learned)" stroke-width="2.5" /></svg><span>u(x)</span></div>
    </div>

    <!-- (b) one layer -->
    <div v-else class="layerdemo">
      <div class="col">
        <div class="lbl2">v(x) · one channel</div>
        <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH"><line :x1="fx(0)" :x2="fx(1)" :y1="fy(0)" :y2="fy(0)" class="is-grid" stroke="var(--grid)" /><path :d="path(v)" fill="none" stroke="var(--c-field)" stroke-width="2.2" /></svg>
      </div>
      <div class="paths">
        <div class="row" :class="{ dim: s === 3, hot: s === 2 }">
          <div class="cell">
            <div class="lbl2">FFT: mode amplitudes</div>
            <svg :viewBox="`0 0 ${BW} ${BH}`" :width="BW" :height="BH">
              <rect v-for="k in K" :key="`b${k}`" :x="bx(String(k))" :width="bx.bandwidth()"
                    :y="by(s >= 2 ? (k <= KMAX ? mag[k] * R[k] : mag[k]) : mag[k])" :height="BH - 4 - by(s >= 2 ? (k <= KMAX ? mag[k] * R[k] : mag[k]) : mag[k])"
                    :fill="s >= 2 && k <= KMAX ? 'var(--c-learned)' : 'var(--c-field)'" :opacity="s >= 2 && k > KMAX ? 0.15 : 1" />
              <line v-if="s >= 2" :x1="bx(String(KMAX))! + bx.step()" :x2="bx(String(KMAX))! + bx.step()" y1="4" :y2="BH - 4" stroke="var(--c-focus)" stroke-dasharray="3 2" stroke-width="1.5" />
              <text v-if="s >= 2" :x="bx(String(KMAX))! + bx.step() + 3" y="14" class="tk c-focus">k ≤ {{ KMAX }}</text>
            </svg>
          </div>
          <span class="ar">{{ s >= 2 ? '× Rₖ → inverse FFT →' : '→' }}</span>
          <div class="cell">
            <div class="lbl2">K v (global)</div>
            <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH"><line :x1="fx(0)" :x2="fx(1)" :y1="fy(0)" :y2="fy(0)" class="is-grid" stroke="var(--grid)" />
              <path v-if="s >= 2" :d="path(v)" fill="none" stroke="var(--fg-muted)" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.6" />
              <path v-if="s >= 2" :d="path(kv)" fill="none" stroke="var(--c-learned)" stroke-width="2.2" /></svg>
          </div>
        </div>
        <div class="row" :class="{ dim: s === 2, hot: s === 3 }">
          <div class="cell w"><div class="lbl2">W: same map at every point</div></div>
          <span class="ar">→</span>
          <div class="cell">
            <div class="lbl2">W v (local)</div>
            <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH"><line :x1="fx(0)" :x2="fx(1)" :y1="fy(0)" :y2="fy(0)" class="is-grid" stroke="var(--grid)" />
              <path v-if="s >= 3" :d="path(wv)" fill="none" stroke="var(--c-learned)" stroke-width="2.2" /></svg>
          </div>
        </div>
      </div>
      <div class="col" :class="{ hot: s === 4 }">
        <div class="lbl2">σ(K v + W v)</div>
        <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH"><line :x1="fx(0)" :x2="fx(1)" :y1="fy(0)" :y2="fy(0)" class="is-grid" stroke="var(--grid)" />
          <path v-if="s >= 4" :d="path(v)" fill="none" stroke="var(--fg-muted)" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.6" />
          <path v-if="s >= 4" :d="path(out)" fill="none" stroke="var(--c-learned)" stroke-width="2.4" /></svg>
      </div>
    </div>
  </div>
</template>

<style scoped>
.fl { font-size: 12.5px; }
.pipe { display: flex; align-items: center; gap: 10px; justify-content: center; padding: 4px 0; }
.st { display: flex; flex-direction: column; align-items: center; gap: 2px; color: var(--fg-muted); }
.ar { color: var(--fg-muted); font-size: 13px; white-space: nowrap; }
.layerdemo { display: grid; grid-template-columns: auto auto auto; gap: 10px; align-items: center; justify-content: center; }
.paths { display: flex; flex-direction: column; gap: 2px; }
.row { display: flex; align-items: center; gap: 8px; padding: 2px 6px; border-radius: 4px; border: 1.5px solid transparent; transition: opacity var(--t-fast); }
.row.dim { opacity: 0.35; }
.row.hot, .col.hot { border-color: var(--c-focus); background: #fdf1e8; border-radius: 4px; }
.col { padding: 2px 6px; border: 1.5px solid transparent; }
.cell.w { width: 150px; display: grid; place-items: center; height: 52px; border: 1px dashed var(--key-line); border-radius: 4px; }
.lbl2 { font-size: 11.5px; color: var(--fg-muted); }
.tk { font-size: 12px; }
.row .ar { width: 170px; text-align: center; }
.tk.c-focus { fill: var(--c-focus); }
</style>
