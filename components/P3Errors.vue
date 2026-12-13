<!--
  S64 · HYPOTHETICAL error curves over training (rebuilt from docs/images/part3-errors-hypothesis.svg).
  Left 35%: the definition of each error; right 65%: that error relative to its initial value, on aligned training-step axes.
  rows: number of visible rows (1–3) · dim: fade the equations (last step).
  The dashed lines mark the mass-error drop (from row 2 on) and the rollout-error drop (row 3), across all visible rows.
-->
<script setup lang="ts">
defineProps<{ rows: number, dim?: boolean }>()

const XA = 30, XB = 590, YT = 10, YB = 84
const ts = Array.from({ length: 141 }, (_, i) => i / 140)
const T1 = 0.38, T2 = 0.73
const sig = (t: number, c: number) => 1 / (1 + Math.exp((t - c) / 0.03))
const fns = [
  (t: number) => 0.13 + 0.87 * Math.exp(-t / 0.24),
  (t: number) => 0.1 + 0.9 * (0.88 + 0.12 * Math.exp(-t / 0.3)) * sig(t, T1),
  (t: number) => 0.1 + 0.9 * (0.86 + 0.14 * Math.exp(-t / 0.3)) * sig(t, T2),
]
const X = (t: number) => XA + 4 + t * (XB - XA - 8)
const Y = (v: number) => YB - 2 - v * (YB - YT - 4)
const paths = fns.map(f => ts.map((t, i) => `${i ? 'L' : 'M'}${X(t).toFixed(1)},${Y(f(t)).toFixed(1)}`).join(''))
const meta = [
  { name: 'Field MSE', color: '#152c43', e: '\\mathcal E_{\\mathrm{field}}=\\frac{1}{N}\\sum_{i=1}^{N}\\left\\|\\hat u_i-u_i\\right\\|^2' },
  { name: 'Total mass error', color: '#00796d', e: '\\mathcal E_{\\mathrm{mass}}=\\left|\\int_\\Omega\\hat\\rho(\\mathbf x,t)\\,d\\mathbf x-\\int_\\Omega\\rho(\\mathbf x,0)\\,d\\mathbf x\\right|' },
  { name: 'Rollout error', color: '#1465b4', e: '\\mathcal E_{\\mathrm{rollout}}(H)=\\frac{1}{H}\\sum_{n=1}^{H}\\left\\|\\hat u_n-u_n\\right\\|^2' },
]
</script>

<template>
  <div class="p3e">
    <div class="p3e-hd"><span class="p3e-hy">Hypothetical Example</span><span class="p3e-rel">Each error relative to its initial value</span></div>
    <div v-for="(m, k) in meta" :key="k" class="p3e-row fade" :class="{ off: k >= rows }">
      <div class="p3e-eq fade" :class="{ dimmed: dim }">
        <div class="p3e-nm" :style="{ color: m.color }">{{ m.name }}</div>
        <Tex :e="m.e" display />
      </div>
      <svg viewBox="0 0 600 100" class="p3e-pl">
        <line v-if="rows >= 2" :x1="X(T1)" :x2="X(T1)" y1="0" y2="100" class="p3e-dl" />
        <line v-if="rows >= 3" :x1="X(T2)" :x2="X(T2)" y1="0" y2="100" class="p3e-dl" />
        <path :d="`M${XA},${YT}V${YB}H${XB}`" fill="none" stroke="#546b80" stroke-width="1.4" />
        <path :d="paths[k]" fill="none" :stroke="m.color" stroke-width="3.6" stroke-linecap="round" />
        <text :x="XB" y="98" text-anchor="end" class="p3e-ax">Training step →</text>
      </svg>
    </div>
  </div>
</template>

<style scoped>
.p3e { display: flex; flex-direction: column; }
.p3e-hd { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 2px; }
.p3e-hy { font-size: 17px; font-weight: 700; color: var(--c-focus); }
.p3e-rel { font-size: 14px; color: var(--fg-muted); }
.p3e-row { display: grid; grid-template-columns: 35% 65%; align-items: center; height: 104px; }
.p3e-eq { font-size: 0.82em; }
.p3e-eq :deep(.katex-display) { margin: 2px 0 0; text-align: left; }
.p3e-eq :deep(.katex-display > .katex) { text-align: left; }
.p3e-nm { font-size: 15px; font-weight: 700; }
.p3e-pl { width: 100%; height: 100px; display: block; }
.p3e-dl { stroke: #7f8a96; stroke-width: 1.5; stroke-dasharray: 5 5; }
.p3e-ax { font-size: 11px; fill: var(--fg-muted); font-family: var(--font-sans); }
</style>
