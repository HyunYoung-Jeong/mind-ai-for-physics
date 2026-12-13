<!--
  S56/S61 · SCHEMATIC training-step axis θ0 → θ1 → … → θN (checkpoints only; no performance curve, no event times).
  back: move the emphasis from θN to the earlier checkpoints.
-->
<script setup lang="ts">
defineProps<{ back?: boolean }>()
const Y = 52
const pts = [{ x: 70, t: '\\theta_0' }, { x: 190, t: '\\theta_1' }, { x: 310, t: '\\theta_2' }, { x: 430, t: '\\theta_3' }, { x: 727, t: '\\theta_N' }]
</script>

<template>
  <div class="p3x">
    <svg viewBox="0 0 900 150">
      <defs>
        <marker id="p3x-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
          <path d="M0,0L10,5L0,10Z" fill="var(--grid)" />
        </marker>
        <marker id="p3x-bk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M0,0L10,5L0,10Z" fill="var(--c-focus)" />
        </marker>
      </defs>
      <line x1="40" :y1="Y" x2="860" :y2="Y" stroke="var(--grid)" stroke-width="2" marker-end="url(#p3x-ar)" />
      <text x="578" :y="Y + 6" text-anchor="middle" class="p3x-dots">⋯</text>
      <g v-for="(p, i) in pts" :key="i">
        <circle :cx="p.x" :cy="Y" r="9" :class="['p3x-pt', { 'p3x-on': back ? (i >= 1 && i <= 3) : i === 4 }]" />
      </g>
      <path v-if="back" d="M712,26 C620,0 300,0 205,24" fill="none" stroke="var(--c-focus)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#p3x-bk)" />
      <text x="70" y="118" text-anchor="middle" class="p3x-end">Initialization</text>
      <text x="727" y="118" text-anchor="middle" class="p3x-end">Trained model</text>
      <text x="860" y="142" text-anchor="end" class="p3x-ttl">Training step</text>
    </svg>
    <div v-for="(p, i) in pts" :key="i" class="p3x-tl" :style="{ left: `${p.x / 9}%` }"><Tex :e="p.t" /></div>
  </div>
</template>

<style scoped>
.p3x { position: relative; width: 100%; }
.p3x svg { width: 100%; height: auto; display: block; font-family: var(--font-sans); }
.p3x-pt { fill: #fff; stroke: var(--grid); stroke-width: 2.2; transition: all var(--t-fast); }
.p3x-pt.p3x-on { fill: var(--c-focus); stroke: var(--c-focus); }
.p3x-dots { font-size: 26px; fill: var(--grid); }
.p3x-end { font-size: 15px; fill: var(--fg-muted); }
.p3x-ttl { font-size: 16px; font-weight: 700; fill: var(--blue); }
.p3x-tl { position: absolute; top: 46%; transform: translateX(-50%); font-size: 19px; }
</style>
