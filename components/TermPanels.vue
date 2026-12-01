<!--
  S1b / S1c · panels that share one initial Gaussian, one D, one window and ONE fixed color range;
  each panel adds one term to ∂t u = D∇²u. Exact fields from utils/fields.ts:
    diffusion B(x,t) · reaction e^{−λt}B · advection B(x − vt, t) · source: Duhamel sum of a fixed narrow Gaussian, M(t) = M(0) + qt.
  λ t* = ln 2, so at t* the reaction panel holds exactly half of the initial amount.
  presets[k] = time shown at click k (deterministic, export-safe). With `controls`, play / t slider / reset
  are live extras acting on all panels at once; any click or re-entering the slide resets them.
  Click 1 of S1b animates t from 0 to t* live (jumps in print/export).
-->
<script setup lang="ts">
import { computed, ref, useId, watch } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
import { useRafFn } from '@vueuse/core'
import { CMAPS, field, renderField, totalMass, type Params } from '../utils/fields'

const props = withDefaults(defineProps<{
  kinds: string[]
  presets: number[]
  controls?: boolean
  size?: number
  mass?: boolean
  hide?: number[]
  hot?: number[]
  centers?: boolean
  notes?: boolean
}>(), { controls: false, size: 132, mass: false, hide: () => [], hot: () => [], centers: false, notes: false })

const D = 0.02, S0 = 0.13, X0: [number, number] = [-0.4, 0], TS = 0.3, LAM = Math.LN2 / TS, V: [number, number] = [1.2, 0]
const XS: [number, number] = X0, TMAX = 1 // source sits at the initial center
const M0 = totalMass({ D, s0: S0, t: 0 })
const SRC = { q: 0.25 * M0 / TS, xs: XS, ss: 0.06, steps: 40 } // M(t*) = 1.25 M(0); keeps the shared color range ≈ 1.1
const T = String.raw`\htmlClass{dif}{D\nabla^2u}`
const KIND: Record<string, { name: string, eq: string, p: Partial<Params> }> = {
  diff: { name: 'reference: locally heated plate', eq: String.raw`\partial_t u=${T}`, p: {} },
  rea: { name: 'holes recombining after injection stops', eq: String.raw`\partial_t u=${T}\htmlClass{add}{-\lambda u}`, p: { lambda: LAM } },
  adv: { name: 'dye in water flowing right', eq: String.raw`\partial_t u=${T}\htmlClass{add}{-\mathbf v\cdot\nabla u}`, p: { v: V } },
  src: { name: 'dye fed continuously into still water', eq: String.raw`\partial_t u=${T}\htmlClass{add}{+S(\mathbf x)}`, p: { source: SRC } },
  advrea: { name: 'dye flowing right and decaying', eq: String.raw`\partial_t u=${T}-\mathbf v\cdot\nabla u\htmlClass{add}{-\lambda u}`, p: { v: V, lambda: LAM } },
}

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const manual = ref<number | null>(null)
const playing = ref(false)
const anim = ref<number | null>(null) // live tween toward the preset (S1b click 1)
const target = computed(() => props.presets[Math.min($clicks.value, props.presets.length - 1)])
const reset = () => { manual.value = null; playing.value = false; anim.value = null }
watch($clicks, (k, old) => {
  const from = manual.value ?? props.presets[Math.min(old ?? 0, props.presets.length - 1)]
  reset()
  if (props.controls && !isPrintMode.value && k > (old ?? 0) && target.value > from) anim.value = from
})
onSlideEnter(reset); onSlideLeave(() => { playing.value = false; anim.value = null })
const t = computed(() => manual.value ?? anim.value ?? target.value)
useRafFn(({ delta }) => {
  const dt = (delta / 1000) * 0.2
  if (anim.value !== null) { anim.value = anim.value + dt >= target.value ? null : anim.value + dt; return }
  if (!playing.value || isPrintMode.value) return
  const n = t.value + dt
  if (n >= TMAX) { manual.value = TMAX; playing.value = false } else manual.value = n
}, { immediate: true })
const toggle = () => { if (manual.value === null) manual.value = t.value; anim.value = null; playing.value = !playing.value }

const params = (k: string, tt: number): Params => ({ D, s0: S0, x0: X0, t: tt, ...KIND[k].p })
// one color range for every panel: the larger of the initial peak and the source panel's peak at t*
const VMAX = Math.max(1, field(params('src', TS))(XS[0], XS[1]))
const N = computed(() => Math.round(props.size * 0.7))
const imgs = computed(() => props.kinds.map(k => renderField(field(params(k, t.value)), CMAPS.dye, VMAX, N.value)))
const masses = computed(() => props.kinds.map(k => totalMass(params(k, t.value)) / M0))
const px = (x: number) => ((x + 1) / 2) * props.size
const py = (y: number) => ((1 - y) / 2) * props.size
const uid = useId()
const center = (k: string) => [X0[0] + (KIND[k].p.v ? V[0] * t.value : 0), X0[1]]
</script>

<template>
  <div class="tp">
    <div class="grid" :style="{ gridTemplateColumns: kinds.length === 4 ? '1fr 1fr' : `repeat(${kinds.length}, 1fr)` }">
      <div v-for="(k, i) in kinds" :key="k" class="pn" :class="{ stack: kinds.length !== 4, hot: hot.includes(i), dim: hot.length && !hot.includes(i) }">
        <div class="box" :style="{ width: `${size}px`, height: `${size}px` }">
          <img :src="imgs[i]" :width="size" :height="size" :alt="KIND[k].name">
          <svg :viewBox="`0 0 ${size} ${size}`" :width="size" :height="size" class="ov">
            <defs><marker :id="`${uid}-a${i}`" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#2b6cb0" /></marker></defs>
            <!-- initial-center cross -->
            <g stroke="#333" stroke-width="1.2" opacity="0.75">
              <!-- open center so the peak stays visible -->
              <path :d="`M${px(X0[0]) - 8},${py(X0[1])}h5m6,0h5M${px(X0[0])},${py(X0[1]) - 8}v5m0,6v5`" fill="none" />
            </g>
            <!-- flow arrow: length = v t* -->
            <line v-if="KIND[k].p.v" :x1="px(X0[0])" :x2="px(X0[0] + V[0] * TS)" :y1="py(-0.62)" :y2="py(-0.62)" stroke="#2b6cb0" stroke-width="2" :marker-end="`url(#${uid}-a${i})`" />
            <text v-if="KIND[k].p.v" :x="px(X0[0])" :y="py(-0.62) + 13" class="t" fill="#2b6cb0">v t*</text>
            <!-- fixed source point -->
            <circle v-if="KIND[k].p.source && centers" :cx="px(XS[0])" :cy="py(XS[1])" r="5" fill="none" stroke="var(--c-focus)" stroke-width="2" />
            <!-- current center -->
            <circle v-if="centers" :cx="px(center(k)[0])" :cy="py(center(k)[1])" r="9" fill="none" stroke="var(--c-focus)" stroke-width="1.5" stroke-dasharray="2 2" />
            <g v-if="notes && k === 'adv'"><text :x="px(center(k)[0])" :y="py(0.38)" text-anchor="middle" class="t f">moved blob</text></g>
          </svg>
          <div v-if="hide.includes(i)" class="cover">?</div>
        </div>
        <div class="tx">
          <div class="nm">{{ KIND[k].name }}</div>
          <div class="eq"><Tex :e="KIND[k].eq" /></div>
          <div v-if="mass && !hide.includes(i)" class="m num">M(t)/M(0) = <b>{{ masses[i].toFixed(2) }}</b></div>
        </div>
      </div>
    </div>
    <div v-if="controls" class="ctl">
      <button @click="toggle">{{ playing ? '❚❚' : '▶' }}</button>
      <span class="track"><input type="range" min="0" :max="TMAX" step="0.01" :value="t" @input="manual = +($event.target as HTMLInputElement).value; anim = null">
        <i class="mark" :style="{ left: `${(TS / TMAX) * 100}%` }" title="t*" /></span>
      <span class="num">t = {{ t.toFixed(2) }}<span class="muted"> (t* = {{ TS }})</span></span>
      <button @click="reset">reset</button>
    </div>
  </div>
</template>

<style scoped>
.tp { display: flex; flex-direction: column; gap: 8px; }
.grid { display: grid; gap: 10px 20px; }
.pn { display: flex; gap: 12px; align-items: center; padding: 3px; border: 1.5px solid transparent; border-radius: 4px; transition: opacity var(--t-fast); }
.pn.stack { flex-direction: column; align-items: flex-start; }
.pn.hot { border-color: var(--c-focus); background: #fdf1e8; }
.pn.dim { opacity: 0.4; }
.box { position: relative; flex: none; border: 1px solid var(--rule); }
.box img { display: block; }
.ov { position: absolute; inset: 0; }
.cover { position: absolute; inset: 0; display: grid; place-items: center; background: #eef0f3; color: var(--c-focus); font-size: 40px; font-weight: 700; }
.t { font-size: 13px; fill: #333; }
.t.f { fill: var(--c-focus); font-weight: 700; }
.tx { display: flex; flex-direction: column; gap: 3px; min-width: 0; }
.nm { font-size: 13px; font-weight: 700; }
.eq { font-size: 15px; }
.eq :deep(.dif) { color: var(--c-field); }
.eq :deep(.add) { color: var(--c-focus); font-weight: 700; }
.m { font-size: 13.5px; }
.m b { color: var(--c-focus); }
.ctl { display: flex; align-items: center; gap: 10px; font-size: 12.5px; }
.ctl button { border: 1px solid var(--key-line); border-radius: 4px; padding: 0 8px; color: var(--navy); }
.track { position: relative; display: inline-block; }
.track input { appearance: auto; -webkit-appearance: auto; width: 200px; height: 16px; padding: 0; border: none; background: transparent; accent-color: var(--c-focus); }
.mark { position: absolute; top: -5px; width: 2px; height: 24px; background: var(--c-focus); pointer-events: none; }
</style>
