<!--
  S1c · PDE Composer: ∂t u = D∇²u − v·∇u − λu + S(x,t). Turning a term on recomputes the solution
  with that term acting from t = 0 (same initial condition, same observation time). Exact formulas in
  utils/fields.ts (Gaussian · drift · e^{−λt}; source by Duhamel quadrature, 40 steps).
  Click presets: 0 diffusion, t=0 · 1 diffusion, t=tm · 2 + reaction · 3 reset → advection · 4 advection + source.
  Toggles / slider / play are live extras (reset on any click and on re-entry).
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
import { useRafFn } from '@vueuse/core'
import { CMAPS, field, renderField, totalMass, type Params } from '../utils/fields'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()

const D = 0.02, S0 = 0.15, X0: [number, number] = [-0.45, 0], V: [number, number] = [0.5, 0], LAM = 1.2, TM = 0.8, TMAX = 1.6
interface St { t: number, rea: boolean, adv: boolean, src: boolean }
const PRESET: St[] = [
  { t: 0, rea: false, adv: false, src: false },
  { t: TM, rea: false, adv: false, src: false },
  { t: TM, rea: true, adv: false, src: false },
  { t: TM, rea: false, adv: true, src: false },
  { t: TM, rea: false, adv: true, src: true },
]
const manual = ref<St | null>(null)
const playing = ref(false)
const reset = () => { manual.value = null; playing.value = false }
watch($clicks, reset)
onSlideEnter(reset); onSlideLeave(() => { playing.value = false })
const st = computed(() => manual.value ?? PRESET[Math.min($clicks.value, PRESET.length - 1)])
const set = (patch: Partial<St>) => { manual.value = { ...st.value, ...patch } }
const togglePlay = () => { if (!manual.value) manual.value = { ...st.value }; playing.value = !playing.value }
useRafFn(({ delta }) => {
  if (!playing.value || isPrintMode.value) return
  const t = st.value.t + (delta / 1000) * 0.4
  if (t >= TMAX) { set({ t: TMAX }); playing.value = false } else set({ t })
}, { immediate: true })

const params = computed<Params>(() => ({
  D, s0: S0, x0: X0, t: st.value.t,
  v: st.value.adv ? V : [0, 0],
  lambda: st.value.rea ? LAM : 0,
  source: st.value.src ? { q: 0.08, xs: X0, ss: 0.06, steps: 40 } : null,
}))
const img = computed(() => renderField(field(params.value), CMAPS.dye, 1, 110))
const ref0 = totalMass({ D, s0: S0, t: 0 })
const amount = computed(() => totalMass(params.value) / ref0)
const center = computed(() => X0[0] + (st.value.adv ? V[0] * st.value.t : 0))
const W = 250
const px = (x: number) => ((x + 1) / 2) * W

const EQ = computed(() => String.raw`\partial_t u=\htmlClass{on}{D\nabla^2u}`
  + String.raw`\;\htmlClass{${st.value.adv ? 'on' : 'off'}}{-\,\mathbf v\cdot\nabla u}`
  + String.raw`\;\htmlClass{${st.value.rea ? 'on' : 'off'}}{-\,\lambda u}`
  + String.raw`\;\htmlClass{${st.value.src ? 'on' : 'off'}}{+\,S(\mathbf x,t)}`)
</script>

<template>
  <div class="pc">
    <div class="fieldbox">
      <img :src="img" :width="W" :height="W" alt="composed PDE solution">
      <svg :viewBox="`0 0 ${W} ${W}`" :width="W" :height="W" class="ov">
        <line :x1="px(X0[0])" :x2="px(X0[0])" y1="0" :y2="W" stroke="#555" stroke-dasharray="3 3" opacity="0.6" />
        <text :x="px(X0[0]) + 3" y="12" class="t">x₀</text>
        <g v-if="st.adv">
          <line v-for="yy in [40, 125, 210]" :key="yy" x1="14" x2="54" :y1="yy" :y2="yy" stroke="#2b6cb0" stroke-width="2" marker-end="url(#pc-a)" />
          <text x="14" y="30" class="t" fill="#2b6cb0">v</text>
        </g>
        <circle v-if="st.src" :cx="px(X0[0])" :cy="W / 2" r="4" fill="none" stroke="var(--c-focus)" stroke-width="2" />
        <defs><marker id="pc-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#2b6cb0" /></marker></defs>
      </svg>
    </div>
    <div class="side">
      <div class="eqn"><Tex :e="EQ" /></div>
      <div class="tg">
        <span class="chip on">Diffusion</span>
        <button class="chip" :class="{ on: st.rea }" @click="set({ rea: !st.rea })">Reaction −λu</button>
        <button class="chip" :class="{ on: st.adv }" @click="set({ adv: !st.adv })">Advection −v·∇u</button>
        <button class="chip" :class="{ on: st.src }" @click="set({ src: !st.src })">Source S</button>
      </div>
      <div class="ro num">
        <div>t = {{ st.t.toFixed(2) }}</div>
        <div>total amount = <b>{{ amount.toFixed(2) }}</b> × initial<span v-if="st.rea && !st.src" class="muted"> (= e<sup>−λt</sup>)</span><span v-if="st.src" class="muted"> (initial blob + amount supplied so far)</span></div>
        <div>center x = <b>{{ center.toFixed(2) }}</b><span v-if="st.adv" class="muted"> (= x₀ + v t)</span></div>
      </div>
      <div class="ctl">
        <button @click="togglePlay">{{ playing ? '❚❚' : '▶' }}</button>
        <input type="range" min="0" :max="TMAX" step="0.01" :value="st.t" @input="set({ t: +($event.target as HTMLInputElement).value })">
        <button @click="reset">reset</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.pc { display: grid; grid-template-columns: 250px 1fr; gap: 26px; align-items: start; }
.fieldbox { position: relative; width: 250px; height: 250px; border: 1px solid var(--rule); }
.fieldbox img { display: block; }
.ov { position: absolute; inset: 0; }
.t { font-size: 11px; fill: #444; }
.side { display: flex; flex-direction: column; gap: 12px; }
.eqn { font-size: 21px; }
.eqn :deep(.off) { opacity: 0.22; }
.eqn :deep(.on) { color: var(--c-focus); }
.tg { display: flex; flex-wrap: wrap; gap: 8px; }
.chip { border: 1.5px solid var(--key-line); border-radius: 14px; padding: 2px 12px; font-size: 13px; color: var(--fg-muted); background: #fff; }
.chip.on { border-color: var(--c-focus); color: var(--c-focus); background: #fdf1e8; font-weight: 600; }
.ro { font-size: 14px; display: flex; flex-direction: column; gap: 2px; }
.ctl { display: flex; align-items: center; gap: 8px; font-size: 12px; }
.ctl button { border: 1px solid var(--key-line); border-radius: 4px; padding: 0 8px; color: var(--navy); }
.ctl input { appearance: auto; -webkit-appearance: auto; width: 180px; height: 16px; padding: 0; border: none; background: transparent; accent-color: var(--c-focus); }
</style>
