<!-- S20/S26 · SCHEMATIC Rayleigh–Taylor tank: heavy over light, mixing layer of width h. -->
<script setup lang="ts">
withDefaults(defineProps<{ showH?: boolean, w?: number }>(), { showH: true, w: 300 })
const H = 300, W = 300, y0 = 150
// fingers: closed-form wavy band (illustrative)
const band = (amp: number, off: number) => {
  let d = `M0,${y0 + off}`
  for (let x = 0; x <= W; x += 6) d += ` L${x},${y0 + off + amp * Math.sin(x / 14) * Math.cos(x / 37)}`
  return d
}
</script>

<template>
  <svg :viewBox="`-90 -10 ${W + 110} ${H + 20}`" :width="w + 110 * w / W" :height="(H + 20) * w / W">
    <rect x="0" y="0" :width="W" :height="H" fill="none" stroke="var(--fg-muted)" stroke-width="2" rx="3" />
    <rect x="0" y="0" :width="W" :height="y0" fill="var(--c-field)" opacity="0.55" />
    <path :d="`${band(26, -38)} L${W},${H} L0,${H} Z`" fill="var(--c-field)" opacity="0.18" />
    <path :d="`${band(30, 0)} L${W},${H} L0,${H} Z`" fill="var(--bg)" opacity="0.5" />
    <text x="12" y="30" class="t">heavy</text>
    <text x="12" :y="H - 16" class="t">light</text>
    <text :x="W - 14" y="30" text-anchor="end" class="t muted">g ↓</text>
    <g v-if="showH">
      <path :d="`M-14,${y0 - 64} L-24,${y0 - 64} L-24,${y0 + 52} L-14,${y0 + 52}`" fill="none" stroke="var(--c-focus)" stroke-width="2.5" />
      <text x="-34" :y="y0 + 2" text-anchor="end" class="h">h(t)</text>
    </g>
  </svg>
</template>

<style scoped>
.t { font-size: 17px; fill: var(--fg); }
.t.muted { fill: var(--fg-muted); }
.h { font-size: 20px; fill: var(--c-focus); font-style: italic; }
</style>
