<!--
  Slide 5 · simulation workflow. Six fixed stages; each click adds one iteration path (newest emphasised,
  earlier ones receded). step: 0 forward arrows · 1 solver convergence · 2 mesh refinement ·
  3 model revision · 4 change conditions (dashed: possible re-entry points, not one-to-one).
-->
<script setup lang="ts">
const props = defineProps<{ step: number }>()
const STAGES = ['Physical System', 'Governing Equations', 'Discretization', 'Numerical Solver', 'Physical Fields', 'Design & Optimization']
const W = 900, BW = 230, BH = 40, X0 = (W - BW) / 2, X1 = X0 + BW
const yc = (k: number) => 24 + k * 60
const cls = (k: number) => (props.step < k ? 'off' : props.step === k ? 'now' : 'past')
const mk = (k: number) => (props.step === k ? 'url(#sw-now)' : 'url(#sw-past)')
const trunk = 790
</script>

<template>
  <svg :viewBox="`0 0 ${W} 352`" class="sw">
    <defs>
      <marker id="sw-base" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--fg-muted)" /></marker>
      <marker id="sw-now" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-focus)" /></marker>
      <marker id="sw-past" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-prior)" /></marker>
    </defs>
    <!-- forward path -->
    <line v-for="k in 5" :key="`a${k}`" :x1="W / 2" :x2="W / 2" :y1="yc(k - 1) + BH / 2" :y2="yc(k) - BH / 2 - 2" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sw-base)" />
    <g v-for="(s, k) in STAGES" :key="s">
      <rect :x="X0" :y="yc(k) - BH / 2" :width="BW" :height="BH" rx="5" fill="#fff" stroke="var(--navy-band)" stroke-width="1.6" />
      <text :x="W / 2" :y="yc(k) + 6" text-anchor="middle" class="st">{{ s }}</text>
    </g>

    <!-- ① solver convergence: small loop on the solver's right -->
    <g :class="cls(1)" class="path">
      <path :d="`M${X1},${yc(3) - 12} C${X1 + 40},${yc(3) - 34} ${X1 + 40},${yc(3) + 4} ${X1 + 4},${yc(3) - 4}`" fill="none" stroke-width="2.4" :marker-end="mk(1)" />
      <text :x="X1 + 46" :y="yc(3) - 10" class="lb">Solver Convergence</text>
    </g>
    <!-- ② mesh refinement: fields → discretization, inner left -->
    <g :class="cls(2)" class="path">
      <path :d="`M${X0},${yc(4)} H${X0 - 40} V${yc(2)} H${X0 - 4}`" fill="none" stroke-width="2.4" :marker-end="mk(2)" />
      <text :x="X0 - 48" :y="yc(3) + 5" text-anchor="end" class="lb">Mesh Refinement</text>
    </g>
    <!-- ③ model revision: fields → governing equations, outer left -->
    <g :class="cls(3)" class="path">
      <path :d="`M${X0},${yc(4) + 10} H${X0 - 190} V${yc(1)} H${X0 - 4}`" fill="none" stroke-width="2.4" :marker-end="mk(3)" />
      <text :x="X0 - 198" :y="yc(2) + 30" text-anchor="end" class="lb">Model</text>
      <text :x="X0 - 198" :y="yc(2) + 48" text-anchor="end" class="lb">Revision</text>
    </g>
    <!-- ④ change conditions: from design, branches back to three stages -->
    <g :class="cls(4)" class="path">
      <path :d="`M${X1},${yc(5)} H${trunk} V${yc(1)}`" fill="none" stroke-width="2.4" stroke-dasharray="7 5" />
      <path v-for="k in [1, 2, 3]" :key="`b${k}`" :d="`M${trunk},${yc(k) + (k === 3 ? 10 : 0)} H${X1 + 4}`" fill="none" stroke-width="2.4" stroke-dasharray="7 5" :marker-end="mk(4)" />
      <text :x="trunk + 10" :y="yc(4) - 6" class="lb">Change</text>
      <text :x="trunk + 10" :y="yc(4) + 12" class="lb">Conditions</text>
    </g>
  </svg>
</template>

<style scoped>
.sw { width: 100%; display: block; }
.st { font-size: 16px; font-weight: 600; fill: var(--navy-band); }
.lb { font-size: 15px; font-weight: 700; }
.path { transition: opacity var(--t-fast); }
.path.off { opacity: 0; }
.path.now path { stroke: var(--c-focus); } .path.now text { fill: var(--c-focus); }
.path.past { opacity: 0.55; } .path.past path { stroke: var(--c-prior); } .path.past text { fill: var(--c-prior); }
</style>
