<!--
  S1b · one pure-diffusion solution read in four worlds. All panels share t, D, x0, σ0.
  u(x,t) = A σ0²/s² exp(−|x−x0|²/(2s²)),  s² = σ0² + 2Dt   (utils/fields.ts, exact)
  Click presets (deterministic, export-safe):
    0 t = 0 (paused)   1 t = t½ where 2Dt = σ0² (height halves)   2 t = 3·t½   3 same t½(D0) with D doubled
  Play / t slider / D slider / Reset are live extras (not synced across windows); any click or re-entering the slide resets them.
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { onSlideEnter, onSlideLeave, useNav, useSlideContext } from '@slidev/client'
import { useRafFn } from '@vueuse/core'
import { CMAPS, field, renderField } from '../utils/fields'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()

const S0 = 0.15, D0 = 0.02, TMAX = 3
const tHalf = (D: number) => (S0 * S0) / (2 * D)
const PRESET = [
  { t: 0, D: D0 }, { t: tHalf(D0), D: D0 }, { t: 3 * tHalf(D0), D: D0 }, { t: tHalf(D0), D: 2 * D0 },
]
const manual = ref<{ t: number, D: number } | null>(null)
const playing = ref(false)
const reset = () => { manual.value = null; playing.value = false }
watch($clicks, reset)
onSlideEnter(reset); onSlideLeave(() => { playing.value = false })

const state = computed(() => manual.value ?? PRESET[Math.min($clicks.value, PRESET.length - 1)])
const setT = (t: number) => { manual.value = { ...state.value, t } }
const setD = (D: number) => { manual.value = { ...state.value, D } }
const { pause, resume } = useRafFn(({ delta }) => {
  if (!playing.value || isPrintMode.value) return
  const t = state.value.t + (delta / 1000) * 0.5
  if (t >= TMAX) { setT(TMAX); playing.value = false } else setT(t)
}, { immediate: true })
const toggle = () => { if (!manual.value) manual.value = { ...state.value }; playing.value = !playing.value; playing.value ? resume() : pause() }

const PANELS = [
  { key: 'heat', title: 'temperature', axes: ['x₁', 'x₂'], unit: 'relative T' },
  { key: 'holes', title: 'excess holes Δp', axes: ['x₁', 'x₂'], unit: 'relative Δp' },
  { key: 'dye', title: 'dye concentration', axes: ['x₁', 'x₂'], unit: 'relative c' },
  { key: 'prob', title: 'probability density', axes: ['z₁', 'z₂'], unit: 'ρ' },
]
const AP = 1 / (2 * Math.PI * S0 * S0) // probability panel: integral = 1
const imgs = computed(() => PANELS.map((p) => {
  const A = p.key === 'prob' ? AP : 1
  return renderField(field({ A, D: state.value.D, t: state.value.t, s0: S0 }), CMAPS[p.key], A, 80)
}))
const s2ratio = computed(() => (S0 * S0 + 2 * state.value.D * state.value.t) / (S0 * S0))
const fmt = (v: number, d = 2) => v.toFixed(d)
const grad = (k: string) => `linear-gradient(90deg, ${[0, 0.25, 0.5, 0.75, 1].map(t => CMAPS[k](t)).join(', ')})`
</script>

<template>
  <div class="dp">
    <div class="panels">
      <div v-for="(p, k) in PANELS" :key="p.key" class="pn">
        <div class="pt">{{ p.title }}</div>
        <div class="box">
          <img :src="imgs[k]" :alt="p.title">
          <span class="ax ax1">{{ p.axes[0] }}</span><span class="ax ax2">{{ p.axes[1] }}</span>
        </div>
        <div class="cb"><span>0</span><i :style="{ background: grad(p.key) }" /><span>{{ p.key === 'prob' ? fmt(AP, 1) : '1' }}</span></div>
        <div class="un">{{ p.unit }}{{ p.key === 'prob' ? ', ∫ρ = 1' : ', peak at t=0 = 1' }}</div>
      </div>
    </div>
    <div class="ctl">
      <button @click="toggle">{{ playing ? '❚❚ pause' : '▶ play' }}</button>
      <label class="sl">t
        <span class="track"><input type="range" min="0" :max="TMAX" step="0.01" :value="state.t" @input="setT(+($event.target as HTMLInputElement).value)">
          <i class="mark" :style="{ left: `${(tHalf(state.D) / TMAX) * 100}%` }" title="2Dt = σ0²" /></span>
        <span class="num">{{ fmt(state.t) }}</span></label>
      <label class="sl">D <input type="range" min="0.005" max="0.06" step="0.001" :value="state.D" @input="setD(+($event.target as HTMLInputElement).value)"><span class="num">{{ fmt(state.D, 3) }}</span></label>
      <button @click="reset">reset</button>
      <span class="ro num">s²/σ₀² = {{ fmt(s2ratio) }} · peak = {{ fmt(1 / s2ratio) }} × initial</span>
    </div>
  </div>
</template>

<style scoped>
.dp { display: flex; flex-direction: column; gap: 10px; }
.panels { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.pn { display: flex; flex-direction: column; align-items: center; }
.pt { font-size: 14px; font-weight: 700; margin-bottom: 4px; }
.box { position: relative; width: 168px; height: 168px; }
.box img { width: 168px; height: 168px; display: block; border: 1px solid var(--rule); }
.ax { position: absolute; font-size: 11px; color: var(--fg-muted); font-style: italic; }
.ax1 { right: 2px; bottom: -16px; } .ax2 { left: -18px; top: 2px; }
.cb { display: flex; align-items: center; gap: 4px; font-size: 10.5px; color: var(--fg-muted); margin-top: 18px; }
.cb i { display: block; width: 110px; height: 8px; border-radius: 2px; }
.un { font-size: 10.5px; color: var(--fg-muted); }
.ctl { display: flex; align-items: center; gap: 14px; font-size: 13px; }
.ctl button { border: 1px solid var(--key-line); border-radius: 4px; padding: 1px 10px; font-size: 12.5px; color: var(--navy); }
.sl { display: flex; align-items: center; gap: 6px; }
.sl input { appearance: auto; -webkit-appearance: auto; width: 150px; height: 16px; padding: 0; border: none; background: transparent; accent-color: var(--c-focus); }
.track { position: relative; display: inline-block; }
.mark { position: absolute; top: -6px; width: 2px; height: 26px; background: var(--c-focus); pointer-events: none; }
.ro { color: var(--c-focus); font-weight: 600; }
</style>
