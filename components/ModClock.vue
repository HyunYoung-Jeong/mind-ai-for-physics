<!--
  S25 · modular addition as rotation. Exact trig of the IDEALIZED algorithm in Nanda et al. (2023):
  score(c) = Σ_k cos(w_k (a + b − c)),  w_k = 2πk/p,  p = 113,  K = {14, 35, 41, 42, 52}.
  This is the algorithm's ideal readout, NOT the trained network's logits.
  step (= $clicks − start):  0 clock analogy p = 12 (10 + 4 → 2)
                             1 p = 113, one key frequency k = 14 (note the near-tie)
                             2 sum over the five key frequencies (sharp, unique peak)
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import { TransitionPresets, useTransition } from '@vueuse/core'
import * as d3 from 'd3'

const props = withDefaults(defineProps<{ start?: number }>(), { start: 0 })
const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const step = computed(() => $clicks.value - props.start)

const P = 113, K = [14, 35, 41, 42, 52], A = 47, B = 88
const C_TRUE = (A + B) % P // 22
const w = (k: number) => (2 * Math.PI * k) / P
const single = d3.range(P).map(c => Math.cos(w(14) * (A + B - c)))
const summed = d3.range(P).map(c => d3.sum(K, k => Math.cos(w(k) * (A + B - c))) / K.length)

const mix = useTransition(computed(() => (step.value >= 2 ? 1 : 0)), {
  duration: 1200, transition: TransitionPresets.easeInOutCubic, disabled: isPrintMode,
})
const score = computed(() => single.map((s, c) => (1 - mix.value) * s + mix.value * summed[c]))

const S = 400, cx = S / 2, cy = S / 2, R = 118, L = 46
const ang = (c: number, p = P) => (2 * Math.PI * c) / p - Math.PI / 2 // 0 at 12 o'clock, clockwise
const pt = (c: number, r: number, p = P) => [cx + r * Math.cos(ang(c, p)), cy + r * Math.sin(ang(c, p))]

const bars = computed(() => score.value.map((s, c) => {
  const [x1, y1] = pt(c, R), [x2, y2] = pt(c, R + L * s)
  return { c, x1, y1, x2, y2, pos: s >= 0 }
}))
const ranked = computed(() => d3.range(P).sort((i, j) => score.value[j] - score.value[i]))
const fmt = d3.format('.3f')

// clock analogy p = 12
const arc = (from: number, to: number, r: number) => {
  const [x0, y0] = pt(from, r, 12), [x1, y1] = pt(to, r, 12)
  const sweep = ((to - from + 12) % 12) / 12
  return `M${x0},${y0} A${r},${r} 0 ${sweep > 0.5 ? 1 : 0} 1 ${x1},${y1}`
}
</script>

<template>
  <div class="mc">
    <svg :viewBox="`0 0 ${S} ${S}`" width="288" height="288" style="overflow: visible">
      <defs><marker id="mc-a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="context-stroke" /></marker></defs>

      <!-- clock analogy -->
      <g class="layer" :style="{ opacity: step <= 0 ? 1 : 0 }">
        <circle :cx="cx" :cy="cy" :r="R" fill="none" stroke="var(--grid)" class="is-grid" stroke-width="2" />
        <text v-for="h in 12" :key="h" :x="pt(h % 12, R + 22, 12)[0]" :y="pt(h % 12, R + 22, 12)[1] + 6" text-anchor="middle" class="hr">{{ h % 12 }}</text>
        <path :d="arc(0, 10, R - 16)" fill="none" stroke="var(--c-field)" stroke-width="3" marker-end="url(#mc-a)" />
        <path :d="arc(10, 2, R - 30)" fill="none" stroke="var(--c-focus)" stroke-width="3" marker-end="url(#mc-a)" />
        <text :x="cx" :y="cy - 4" text-anchor="middle" class="big"><tspan class="c-field">10</tspan> + <tspan class="c-focus">4</tspan> ≡ 2</text>
        <text :x="cx" :y="cy + 20" text-anchor="middle" class="sm muted">(mod 12)</text>
      </g>

      <!-- p = 113 score ring -->
      <g class="layer" :style="{ opacity: step >= 1 ? 1 : 0 }">
        <circle :cx="cx" :cy="cy" :r="R" fill="none" stroke="var(--grid)" class="is-grid" />
        <line v-for="b in bars" :key="b.c" :x1="b.x1" :y1="b.y1" :x2="b.x2" :y2="b.y2"
              :stroke="b.c === C_TRUE ? 'var(--c-focus)' : b.c === ranked[1] ? 'var(--fg)' : b.pos ? 'var(--c-learned)' : 'var(--c-prior)'"
              :stroke-width="b.c === C_TRUE ? 4 : b.c === ranked[1] ? 3 : 2" :opacity="b.pos || b.c === C_TRUE ? 1 : 0.5" />
        <circle v-for="(v, i) in [A, B]" :key="i" :cx="pt(v, R - 10)[0]" :cy="pt(v, R - 10)[1]" r="5" fill="var(--c-field)" />
        <text :x="pt(A, R - 30)[0]" :y="pt(A, R - 30)[1] + 5" text-anchor="middle" class="sm c-field">a=47</text>
        <text :x="pt(B, R - 30)[0] + 6" :y="pt(B, R - 30)[1] + 5" text-anchor="start" class="sm c-field">b=88</text>
        <text :x="pt(C_TRUE, R + L + 18)[0]" :y="pt(C_TRUE, R + L + 18)[1] + 5" text-anchor="middle" class="sm c-focus">c=22</text>
        <text :x="pt(ranked[1], R + L * score[ranked[1]] + 20)[0]" :y="pt(ranked[1], R + L * score[ranked[1]] + 20)[1] + 5" text-anchor="middle" class="sm">c={{ ranked[1] }}</text>
        <text :x="cx" :y="cy - 4" text-anchor="middle" class="mid">{{ step >= 2 ? '5 key freqs' : 'k = 14 only' }}</text>
        <text :x="cx" :y="cy + 16" text-anchor="middle" class="sm muted">score(c)</text>
        <text :x="cx" :y="cy + 34" text-anchor="middle" class="sm muted">out &gt; 0 · in &lt; 0</text>
      </g>
    </svg>

    <div class="layer readout num" :style="{ opacity: step >= 1 ? 1 : 0 }">
      <div>top: <b class="c-focus">c = {{ ranked[0] }}</b> <span class="muted">({{ fmt(score[ranked[0]]) }})</span></div>
      <div>runner-up: c = {{ ranked[1] }} <span class="muted">({{ fmt(score[ranked[1]]) }})</span></div>
    </div>
  </div>
</template>

<style scoped>
.mc { display: flex; flex-direction: column; align-items: center; }
.hr { font-size: 15px; fill: var(--fg-muted); }
.big { font-size: 24px; fill: var(--fg); }
.mid { font-size: 16px; fill: var(--fg); }
.sm { font-size: 14.5px; fill: var(--fg); }
.sm.c-field { fill: var(--c-field); } .sm.c-focus { fill: var(--c-focus); } .sm.muted { fill: var(--fg-muted); }
tspan.c-field { fill: var(--c-field); } tspan.c-focus { fill: var(--c-focus); }
.readout { font-size: 15px; display: flex; gap: 18px; margin-top: -6px; }
</style>
