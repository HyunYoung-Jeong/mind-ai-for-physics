<!--
  S1 · four scenes that share a diffusion term. step (prop, defaults to $clicks):
    0 scenes only   1 state variable + equation under each   2 Laplacian terms highlighted in one color
  Scenes are SCHEMATIC (closed-form fields, seeded dots / noise), not data.
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import * as d3 from 'd3'
import { CMAPS, field, renderField } from '../utils/fields'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const plate = renderField(field({ D: 0.02, t: 0.25, s0: 0.12 }), CMAPS.heat, 1, 72)
const dye = renderField(field({ D: 0.008, t: 0.9, s0: 0.1, x0: [-0.55, 0], v: [0.75, 0] }), CMAPS.dye, 1, 72)

// injected holes: seeded Gaussian cloud in a bar
const rng = d3.randomNormal.source(d3.randomLcg(3))(0, 0.14)
const holes = Array.from({ length: 70 }, () => [rng(), rng() * 0.55])

// image forward-noising: x_t = sqrt(ab) x0 + sqrt(1-ab) eps on a 20x20 procedural image (seeded noise)
const N = 20
const img0 = Array.from({ length: N * N }, (_, k) => {
  const i = k % N, j = Math.floor(k / N), r = Math.hypot(i - 9.5, j - 9.5)
  return (r > 4 && r < 7.5) || (Math.abs(i - 9.5) < 1.5 && Math.abs(j - 9.5) < 1.5) ? 1 : 0
})
const eps = (() => { const g = d3.randomNormal.source(d3.randomLcg(9))(0, 1); return img0.map(() => g()) })()
const tile = (ab: number) => {
  if (typeof document === 'undefined') return ''
  const c = document.createElement('canvas'); c.width = N; c.height = N
  const ctx = c.getContext('2d')!
  img0.forEach((v, k) => {
    const x = Math.sqrt(ab) * (2 * v - 1) + Math.sqrt(1 - ab) * eps[k]
    const g = Math.round(255 * Math.max(0, Math.min(1, (x + 1.6) / 3.2)))
    ctx.fillStyle = `rgb(${g},${g},${g})`; ctx.fillRect(k % N, Math.floor(k / N), 1, 1)
  })
  return c.toDataURL()
}
const tiles = [1, 0.45, 0.04].map(tile)
// many samples: two clusters that spread as noise grows (seeded)
const g2 = d3.randomNormal.source(d3.randomLcg(21))(0, 1)
const base = Array.from({ length: 50 }, (_, k) => [(k % 2 ? 0.5 : -0.5) + 0.12 * g2(), 0.12 * g2(), g2(), g2()])
const cloud = (spread: number) => base.map(([x, y, ex, ey]) => [x * (1 - 0.5 * spread) + 0.35 * spread * ex, y + 0.35 * spread * ey])

const EQ = {
  heat: String.raw`\partial_t T=\alpha\,\htmlClass{lap}{\nabla^2 T}`,
  holes: String.raw`\partial_t\Delta p=D_p\,\htmlClass{lap}{\nabla^2\Delta p}-\Delta p/\tau_p+G`,
  dye: String.raw`\partial_t c+\mathbf v\cdot\nabla c=D_c\,\htmlClass{lap}{\nabla^2 c}`,
  ai: String.raw`\partial_t\rho=-\nabla_{\mathbf z}\!\cdot(\mathbf f\rho)+\tfrac12 g(t)^2\,\htmlClass{lap}{\nabla_{\mathbf z}^2\rho}`,
}
</script>

<template>
  <div class="scenes" :class="{ hl: s >= 2 }">
    <div class="sc">
      <div class="vis"><img :src="plate" class="plate" alt="hot spot on a metal plate"></div>
      <div class="tx"><div class="nm">Metal plate · hot spot</div>
        <div v-if="s >= 1" class="var">temperature <Tex e="T(\mathbf x,t)" /></div>
        <div v-if="s >= 1" class="eq"><Tex :e="EQ.heat" /></div></div>
    </div>
    <div class="sc">
      <div class="vis">
        <svg viewBox="-1 -0.6 2 1.2" width="132" height="80">
          <rect x="-1" y="-0.55" width="2" height="1.1" rx="0.06" fill="#eef2f7" stroke="var(--fg-muted)" stroke-width="0.02" />
          <text x="-0.94" y="-0.38" class="tiny">n-type</text>
          <g v-for="([x, y], k) in holes" :key="k"><circle :cx="x" :cy="y" r="0.045" fill="var(--blue)" opacity="0.75" /></g>
        </svg>
      </div>
      <div class="tx"><div class="nm">Semiconductor · injected holes</div>
        <div v-if="s >= 1" class="var">excess minority holes <Tex e="\Delta p(\mathbf x,t)" /></div>
        <div v-if="s >= 1" class="eq"><Tex :e="EQ.holes" /></div></div>
    </div>
    <div class="sc">
      <div class="vis">
        <div class="chan"><img :src="dye" alt="dye in flowing water">
          <svg viewBox="0 0 132 80" class="flow"><g v-for="yy in [14, 40, 66]" :key="yy"><line x1="8" :x2="40" :y1="yy" :y2="yy" stroke="#2b6cb0" stroke-width="1.6" marker-end="url(#ds-a)" /></g>
            <defs><marker id="ds-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#2b6cb0" /></marker></defs></svg></div>
      </div>
      <div class="tx"><div class="nm">Flowing water · a drop of dye</div>
        <div v-if="s >= 1" class="var">dye concentration <Tex e="c(\mathbf x,t)" /></div>
        <div v-if="s >= 1" class="eq"><Tex :e="EQ.dye" /></div></div>
    </div>
    <div class="sc">
      <div class="vis ai">
        <div class="tiles"><img v-for="(t, k) in tiles" :key="k" :src="t" alt=""></div>
        <svg viewBox="-1.1 -0.6 2.2 1.2" width="132" height="34">
          <circle v-for="([x, y], k) in cloud(0)" :key="`a${k}`" :cx="x * 0.45 - 0.55" :cy="y * 0.8" r="0.035" fill="var(--c-learned)" />
          <circle v-for="([x, y], k) in cloud(1)" :key="`b${k}`" :cx="x * 0.45 + 0.55" :cy="y * 0.8" r="0.035" fill="var(--c-learned)" opacity="0.8" />
        </svg>
      </div>
      <div class="tx"><div class="nm">Generative AI · forward noising</div>
        <div v-if="s >= 1" class="var">probability density of samples <Tex e="\rho(\mathbf z,t)" /></div>
        <div v-if="s >= 1" class="eq"><Tex :e="EQ.ai" /></div></div>
    </div>
  </div>
</template>

<style scoped>
.scenes { display: grid; grid-template-columns: 1fr 1fr; gap: 12px 22px; }
.sc { display: grid; grid-template-columns: 136px 1fr; gap: 12px; align-items: center; }
.vis { width: 136px; height: 84px; display: grid; place-items: center; }
.plate { width: 84px; height: 84px; border: 2px solid #9aa3ad; border-radius: 2px; }
.chan { position: relative; width: 132px; height: 80px; border-top: 3px solid #9aa3ad; border-bottom: 3px solid #9aa3ad; }
.chan img { width: 132px; height: 74px; display: block; object-fit: cover; }
.flow { position: absolute; inset: 0; }
.ai { display: flex; flex-direction: column; gap: 2px; }
.tiles { display: flex; gap: 6px; }
.tiles img { width: 40px; height: 40px; image-rendering: pixelated; border-radius: 2px; }
.nm { font-weight: 700; font-size: 14.5px; }
.var { font-size: 12.5px; color: var(--fg-muted); }
.eq { font-size: 17px; margin-top: 2px; white-space: nowrap; }
.tiny { font-size: 0.13px; fill: var(--fg-muted); }
.hl :deep(.lap) { color: var(--c-focus); background: #fbe3d3; border-radius: 3px; padding: 0 2px; }
</style>
