<!--
  S62 · SCHEMATIC after Kangaslahti et al. (arXiv 2506.15872v4) Fig. 1 right: staggered sigmoidal drops of
  individual losses (gray) and their per-step average (red). indiv: show the gray curves · hl: colour one early and one late curve.
-->
<script setup lang="ts">
defineProps<{ indiv?: boolean, hl?: boolean }>()

const K = 10, X0 = 56, X1 = 500, Y0 = 26, Y1 = 290
const tk = Array.from({ length: K }, (_, k) => 0.12 + 0.049 * k)
const loss = (t: number, c: number) => 1 / (1 + Math.exp((t - c) / 0.02))
const ts = Array.from({ length: 221 }, (_, i) => i / 220)
const X = (t: number) => X0 + 10 + t * (X1 - X0 - 20)
const Y = (l: number) => Y1 - 18 - l * (Y1 - Y0 - 36)
const path = (f: (t: number) => number) => ts.map((t, i) => `${i ? 'L' : 'M'}${X(t).toFixed(1)},${Y(f(t)).toFixed(1)}`).join('')
const curves = tk.map(c => path(t => loss(t, c)))
const avg = path(t => tk.reduce((s, c) => s + loss(t, c), 0) / K)
</script>

<template>
  <svg viewBox="0 0 520 330" class="p3l">
    <path :d="`M${X0},${Y0}V${Y1}H${X1}`" fill="none" stroke="var(--grid)" stroke-width="1.4" />
    <text :x="(X0 + X1) / 2" y="318" text-anchor="middle" class="p3l-ax">Training Step</text>
    <text :x="-(Y0 + Y1) / 2" y="38" transform="rotate(-90)" text-anchor="middle" class="p3l-ax">Loss</text>
    <g class="fade" :class="{ off: !indiv }">
      <path v-for="(d, k) in curves" :key="k" :d="d" fill="none" stroke="#9aa3ad" stroke-width="1.6" stroke-opacity="0.75" />
    </g>
    <g class="fade" :class="{ off: !hl }">
      <path :d="curves[0]" fill="none" stroke="var(--c-field)" stroke-width="3.2" />
      <path :d="curves[K - 1]" fill="none" stroke="var(--c-focus)" stroke-width="3.2" />
    </g>
    <path :d="avg" fill="none" stroke="var(--c-error)" stroke-width="3.6" stroke-linecap="round" />
    <g class="p3l-lg" transform="translate(338, 40)">
      <line x1="0" x2="26" y1="0" y2="0" stroke="var(--c-error)" stroke-width="3.6" /><text x="34" y="5">Average loss</text>
      <g class="fade" :class="{ off: !indiv }"><line x1="0" x2="26" y1="22" y2="22" stroke="#9aa3ad" stroke-width="2" /><text x="34" y="27">Individual loss curves</text></g>
      <g class="fade" :class="{ off: !hl }">
        <line x1="0" x2="26" y1="44" y2="44" stroke="var(--c-field)" stroke-width="3.2" /><text x="34" y="49">Early drop</text>
        <line x1="0" x2="26" y1="66" y2="66" stroke="var(--c-focus)" stroke-width="3.2" /><text x="34" y="71">Late drop</text>
      </g>
    </g>
  </svg>
</template>

<style scoped>
.p3l { width: 100%; height: auto; display: block; font-family: var(--font-sans); }
.p3l-ax { font-size: 15px; font-weight: 600; fill: var(--fg); }
.p3l-lg text { font-size: 13.5px; fill: var(--fg); }
</style>
