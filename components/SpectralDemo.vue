<!--
  Slides 25 · 26 · 28. Three equal panels: spatial signal → Fourier amplitudes → spatial signal.
  Signal v(x) = sin x + 0.45 sin 4x + 0.2 sin 9x on [0, 2π). Bars = sine amplitudes of the positive modes.
  mode 'conv' (spectral convolution, illustrative weights = 1 on retained modes):
     stage 0 input only · 1 FFT (bars) · 2 truncation |k| ≤ K · 3 one mode's learnable matrix · 4 IFFT (output)
  mode 'heat' (exact diffusion, α = 1): amplitude_k(T) = amplitude_k(0) · exp(−k² T); stage ≥ 1 shows all panels.
  only='bars': just the middle panel (slide 28).
  Click-state contract: K / T / sel come from props (click presets). The slider and bar clicks are live extras
  that reset whenever the preset changes.
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import * as d3 from 'd3'

const props = withDefaults(defineProps<{ mode?: 'conv' | 'heat', stage?: number, K?: number, T?: number, sel?: number | null, only?: string, slider?: boolean }>(),
  { mode: 'conv', stage: 0, K: 10, T: 0, sel: null, only: '', slider: false })

const MODES = [{ k: 1, a: 1, c: '#1971c2' }, { k: 4, a: 0.45, c: '#7048e8' }, { k: 9, a: 0.2, c: '#b8860b' }]
const kLive = ref(props.K), tLive = ref(props.T), selLive = ref(props.sel)
watch(() => props.K, v => (kLive.value = v)); watch(() => props.T, v => (tLive.value = v)); watch(() => props.sel, v => (selLive.value = v))
const blur = (e: Event) => (e.target as HTMLElement).blur() // hand keyboard focus back to Slidev

const amp = (m: typeof MODES[number]) => props.mode === 'heat' ? m.a * Math.exp(-m.k * m.k * tLive.value) : m.a
const kept = (m: typeof MODES[number]) => props.mode === 'heat' || props.stage < 2 || m.k <= kLive.value
const outAmp = (m: typeof MODES[number]) => (kept(m) ? amp(m) : 0)

const PW = 280, PH = 150
const xs = d3.range(0, 2 * Math.PI + 1e-9, (2 * Math.PI) / 300)
const x = d3.scaleLinear([0, 2 * Math.PI], [24, PW - 8])
const y = d3.scaleLinear([-1.6, 1.6], [PH - 16, 8])
const wave = (f: (t: number) => number) => d3.line()(xs.map(t => [x(t), y(f(t))] as [number, number]))!
const input = wave(t => MODES.reduce((s, m) => s + m.a * Math.sin(m.k * t), 0))
const output = computed(() => wave(t => MODES.reduce((s, m) => s + outAmp(m) * Math.sin(m.k * t), 0)))
const kx = d3.scaleLinear([-0.6, 10.6], [24, PW - 8])
const ky = d3.scaleLinear([0, 1.1], [PH - 16, 10])
const showBars = computed(() => props.mode === 'heat' || props.stage >= 1)
const showOut = computed(() => props.mode === 'heat' || props.stage >= 2)
const pick = (k: number) => { if (props.mode === 'conv' && props.stage === 3) selLive.value = k }
const fmt = d3.format('.3f')
const titles = computed(() => props.mode === 'heat'
  ? [['Initial Temperature', 'a(x)'], ['Fourier Coefficients', '\\hat a(k)\\,e^{-\\alpha k^2T}'], ['Temperature at T', 'u(T,x)']]
  : [['Spatial Domain', '\\text{Input feature } v(x)'], ['Fourier Domain', '\\text{Fourier coefficients}'], ['Spatial Domain', '\\text{Output feature}']])
const steps = ['FFT', 'Mode Truncation', 'Learnable Matrix Multiplication', 'IFFT']
const kSel = computed(() => selLive.value ?? 4)
</script>

<template>
  <div class="sd" :class="{ one: only }">
    <div v-if="mode === 'conv' && !only" class="pipe">
      <template v-for="(s, i) in steps" :key="s">
        <span :class="{ on: stage === i + 1, done: stage > i + 1 }">{{ s }}</span><i v-if="i < 3">→</i>
      </template>
    </div>
    <div class="panels">
      <!-- spatial input -->
      <div v-if="!only" class="pn">
        <div class="tt"><b>{{ titles[0][0] }}</b> <Tex :e="titles[0][1]" /></div>
        <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
          <line :x1="x(0)" :x2="x(2 * Math.PI)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
          <text v-for="(l, i) in ['0', 'π', '2π']" :key="l" :x="x(i * Math.PI)" :y="PH - 2" text-anchor="middle" class="tk">{{ l }}</text>
          <path :d="input" fill="none" stroke="var(--c-field)" stroke-width="2.4" />
        </svg>
      </div>
      <!-- Fourier amplitudes -->
      <div class="pn">
        <div class="tt"><b>{{ titles[1][0] }}</b> <Tex :e="titles[1][1]" /></div>
        <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH" :class="{ pickable: mode === 'conv' && stage === 3 }">
          <rect v-if="mode === 'conv' && stage >= 2 && kLive < 10" :x="kx(-0.5)" :y="8" :width="kx(kLive + 0.5) - kx(-0.5)" :height="PH - 24"
                fill="var(--c-focus)" fill-opacity="0.08" stroke="var(--c-focus)" stroke-dasharray="4 3" />
          <text v-if="mode === 'conv' && stage >= 2" :x="Math.min(kx(kLive + 0.5) - 4, PW - 10)" y="22" text-anchor="end" class="kk">|k| ≤ {{ kLive }}</text>
          <line :x1="kx(-0.6)" :x2="kx(10.6)" :y1="ky(0)" :y2="ky(0)" stroke="var(--grid)" class="is-grid" />
          <text v-for="k in [0, 1, 4, 9]" :key="k" :x="kx(k)" :y="PH - 2" text-anchor="middle" class="tk">{{ k }}</text>
          <text :x="kx(10.4)" :y="PH - 2" text-anchor="end" class="tk it">k</text>
          <g v-if="showBars">
            <g v-for="m in MODES" :key="m.k" @click="pick(m.k)">
              <rect v-if="mode === 'heat'" :x="kx(m.k) - 9" :y="ky(m.a)" width="18" :height="ky(0) - ky(m.a)" fill="none" :stroke="m.c" stroke-dasharray="3 2" opacity="0.6" />
              <rect :x="kx(m.k) - 9" :y="ky(amp(m))" width="18" :height="Math.max(0, ky(0) - ky(amp(m)))" :fill="m.c"
                    :opacity="kept(m) ? 1 : 0.18" class="bar" />
              <rect v-if="mode === 'conv' && stage === 3 && kSel === m.k" :x="kx(m.k) - 13" :y="ky(amp(m)) - 4" width="26" :height="ky(0) - ky(amp(m)) + 8"
                    fill="none" stroke="var(--c-learned)" stroke-width="2.5" />
              <text :x="kx(m.k)" :y="ky(amp(m)) - 6" text-anchor="middle" class="av" :fill="m.c" :opacity="kept(m) ? 1 : 0.35">{{ mode === 'heat' ? fmt(amp(m)) : amp(m).toFixed(2) }}</text>
            </g>
          </g>
        </svg>
      </div>
      <!-- spatial output -->
      <div v-if="!only" class="pn layer" :style="{ opacity: showOut ? 1 : 0.15 }">
        <div class="tt"><b>{{ titles[2][0] }}</b> <Tex :e="titles[2][1]" /></div>
        <svg :viewBox="`0 0 ${PW} ${PH}`" :width="PW" :height="PH">
          <line :x1="x(0)" :x2="x(2 * Math.PI)" :y1="y(0)" :y2="y(0)" stroke="var(--grid)" class="is-grid" />
          <text v-for="(l, i) in ['0', 'π', '2π']" :key="l" :x="x(i * Math.PI)" :y="PH - 2" text-anchor="middle" class="tk">{{ l }}</text>
          <path :d="input" fill="none" stroke="var(--c-field)" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.8" />
          <path v-if="showOut" :d="output" fill="none" :stroke="mode === 'heat' ? 'var(--c-physics)' : 'var(--c-learned)'" stroke-width="2.6"
                :class="{ glow: mode === 'conv' && stage === 4 }" />
        </svg>
      </div>
    </div>

    <div v-if="slider && mode === 'conv'" class="ctl">
      <label>Cutoff <Tex e="K" /> <input v-model.number="kLive" type="range" min="0" max="10" step="1" @change="blur"> <span class="num">{{ kLive }}</span></label>
    </div>
    <div v-if="slider && mode === 'heat'" class="ctl">
      <label>Diffusion Time <Tex e="T" /> <input v-model.number="tLive" type="range" min="0" max="0.3" step="0.005" @change="blur"> <span class="num">{{ tLive.toFixed(3) }}</span></label>
      <span class="muted">α = 1</span>
    </div>

    <div v-if="mode === 'conv' && stage === 3" class="mat">
      <Tex display :e="`\\begin{bmatrix}\\hat w_1(${kSel})\\\\\\hat w_2(${kSel})\\\\\\hat w_3(${kSel})\\end{bmatrix}=\\htmlClass{tc-learned}{\\begin{bmatrix}R_{11}&R_{12}&R_{13}\\\\R_{21}&R_{22}&R_{23}\\\\R_{31}&R_{32}&R_{33}\\end{bmatrix}}\\begin{bmatrix}\\hat v_{\\ell,1}(${kSel})\\\\\\hat v_{\\ell,2}(${kSel})\\\\\\hat v_{\\ell,3}(${kSel})\\end{bmatrix}`" />
      <div class="eqlab"><span><Tex :e="`\\htmlClass{tc-learned}{R_\\ell(${kSel})}`" /> learnable matrix of mode k = {{ kSel }}</span></div>
      <div class="matnote">mode <b :style="{ color: MODES.find(m => m.k === kSel)?.c }">k = {{ kSel }}</b> fixed · 3 feature channels mixed · click another bar</div>
    </div>
  </div>
</template>

<style scoped>
.sd { display: flex; flex-direction: column; gap: 6px; }
.pipe { display: flex; gap: 8px; align-items: center; justify-content: center; font-size: 15px; font-weight: 600; }
.pipe span { padding: 3px 10px; border: 1.5px solid var(--rule); border-radius: 4px; color: var(--fg-muted); transition: all var(--t-fast); }
.pipe span.on { border-color: var(--c-focus); color: var(--c-focus); background: color-mix(in srgb, var(--c-focus) 10%, white); }
.pipe span.done { color: var(--fg); }
.pipe i { font-style: normal; color: var(--fg-muted); }
.panels { display: flex; justify-content: space-between; gap: 10px; }
.sd.one .panels { justify-content: center; }
.pn { display: flex; flex-direction: column; align-items: center; border: 1px solid var(--rule); border-radius: 4px; padding: 4px 4px 2px; }
.tt { font-size: 13.5px; white-space: nowrap; }
.tt b { color: var(--blue); margin-right: 3px; }
.tk { font-size: 11px; fill: var(--fg-muted); } .tk.it { font-style: italic; }
.kk { font-size: 12px; font-weight: 700; fill: var(--c-focus); }
.av { font-size: 11.5px; font-weight: 700; font-variant-numeric: tabular-nums; }
.bar { transition: opacity var(--t-fast), y var(--t-fast), height var(--t-fast); }
.pickable g { cursor: pointer; }
.glow { filter: drop-shadow(0 0 3px color-mix(in srgb, var(--c-learned) 60%, transparent)); }
.ctl { display: flex; gap: 16px; justify-content: center; align-items: center; font-size: 14px; }
.ctl input { width: 200px; vertical-align: middle; accent-color: var(--c-focus); }
.mat { display: flex; flex-direction: column; align-items: center; font-size: 15px; margin-top: -6px; }
.mat :deep(.katex-display) { margin: 2px 0; }
.matnote { font-size: 12.5px; color: var(--fg-muted); margin-top: -4px; }
</style>
