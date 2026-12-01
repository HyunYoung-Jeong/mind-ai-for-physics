<!--
  S12 · u' = −λu with fixed Δt = 0.5; λΔt swept by clicks.
  click 0: vector field on the state axis + exact solution
  click 1: vector-field learning integrated by explicit Euler (assume f_θ = f exactly)
  click 2: flow-map learning, one jump per Δt (assume Φ_θ = Φ exactly)
  click 3: λΔt → 1.5 (Euler overshoots, oscillates)   click 4: λΔt → 2.2 (Euler diverges)
  The slider is a Q&A extra; it is NOT synced across windows and resets on any click.
-->
<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useNav, useSlideContext } from '@slidev/client'
import { TransitionPresets, useTransition } from '@vueuse/core'
import * as d3 from 'd3'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()

const DT = 0.5
const T_MAX = 6
const PRESETS = [0.5, 0.5, 0.5, 1.5, 2.2]

const target = computed(() => PRESETS[Math.min($clicks.value, PRESETS.length - 1)])
const tweened = useTransition(target, {
  duration: 1500,
  transition: TransitionPresets.easeInOutCubic,
  disabled: isPrintMode,
})
const override = ref<number | null>(null)
watch($clicks, () => { override.value = null })
const r = computed(() => override.value ?? tweened.value) // r = λΔt
const lam = computed(() => r.value / DT)

// chart frame (component-local px; viewBox == drawn size)
const W = 600, H = 380
const x = d3.scaleLinear([0, T_MAX], [56, W - 16])
const y = d3.scaleLinear([-1.5, 1.5], [H - 34, 14])

const exactPath = computed(() =>
  d3.line()(d3.range(0, 301).map((i) => {
    const t = (i / 300) * T_MAX
    return [x(t), y(Math.exp(-lam.value * t))] as [number, number]
  })),
)
const steps = d3.range(0, Math.round(T_MAX / DT) + 1)
const euler = computed(() => steps.map(k => [x(k * DT), y((1 - r.value) ** k)] as [number, number]))
const flow = computed(() => steps.map(k => [x(k * DT), y(Math.exp(-r.value * k))] as [number, number]))
const eulerPath = computed(() => d3.line()(euler.value))
// straight dotted jumps between consecutive flow-map points (an arc would read as overshoot)
const jumps = computed(() => flow.value.slice(1).map(([x1, y1], i) => {
  const [x0, y0] = flow.value[i]
  return `M${x0},${y0} L${x1},${y1}`
}))

// vector field drawn on the state axis: arrow from u toward 0, length ∝ |λu| (capped)
const arrows = computed(() => [-1.2, -0.9, -0.6, -0.3, 0.3, 0.6, 0.9, 1.2].map((u) => {
  const du = Math.sign(-u) * Math.min(0.13 * lam.value * Math.abs(u), 0.25, 0.85 * Math.abs(u))
  return { y0: y(u), y1: y(u + du) }
}))

const fmt = d3.format('.2f')
const xticks = [0, 1, 2, 3, 4, 5, 6]
</script>

<template>
  <div class="fm">
    <svg :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
      <defs>
        <clipPath id="fm-clip"><rect :x="x(0)" :y="y(1.5)" :width="x(T_MAX) - x(0)" :height="y(-1.5) - y(1.5)" /></clipPath>
        <marker id="fm-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
          <path d="M0,0 L10,5 L0,10 z" fill="var(--c-physics)" />
        </marker>
      </defs>

      <!-- axes -->
      <g class="is-grid" stroke="var(--grid)">
        <line :x1="x(0)" :x2="x(T_MAX)" :y1="y(0)" :y2="y(0)" />
        <line :x1="x(0)" :x2="x(0)" :y1="y(-1.5)" :y2="y(1.5)" />
        <line v-for="t in xticks" :key="t" :x1="x(t)" :x2="x(t)" :y1="y(0) - 4" :y2="y(0) + 4" />
      </g>
      <text v-for="t in xticks" :key="`l${t}`" :x="x(t)" :y="H - 12" class="tick" text-anchor="middle">{{ t }}</text>
      <text :x="x(T_MAX)" :y="H - 12" class="axis" text-anchor="end" dy="-16">t</text>
      <text v-for="v in [-1, 1]" :key="`y${v}`" :x="x(0) - 8" :y="y(v) + 5" class="tick" text-anchor="end">{{ v }}</text>
      <text :x="x(0) - 8" :y="y(0) + 5" class="tick" text-anchor="end">0</text>
      <text :x="x(0) - 36" :y="y(1.5) + 12" class="axis">u</text>

      <!-- vector field on the state axis -->
      <g>
        <line v-for="(a, i) in arrows" :key="i" :x1="x(0) + 14" :x2="x(0) + 14" :y1="a.y0" :y2="a.y1"
              stroke="var(--c-physics)" stroke-width="2.5" marker-end="url(#fm-arrow)" />
      </g>

      <g clip-path="url(#fm-clip)">
        <!-- exact solution (reference truth) -->
        <path :d="exactPath" fill="none" stroke="var(--c-physics)" stroke-width="2.5" stroke-dasharray="7 5" />

        <!-- Euler integration of the vector field -->
        <g class="layer" :style="{ opacity: $clicks >= 1 ? ($clicks === 2 ? 0.35 : 1) : 0 }">
          <path :d="eulerPath" fill="none" stroke="var(--c-learned)" stroke-width="2.5" />
          <circle v-for="([cx, cy], i) in euler" :key="i" :cx="cx" :cy="cy" r="4" fill="var(--c-learned)" />
        </g>

        <!-- flow-map jumps -->
        <g class="layer" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
          <path v-for="(d, i) in jumps" :key="i" :d="d" fill="none" stroke="var(--c-focus)" stroke-width="1.2" stroke-dasharray="2 3" opacity=".6" />
          <circle v-for="([cx, cy], i) in flow" :key="`f${i}`" :cx="cx" :cy="cy" r="5"
                  fill="var(--bg)" stroke="var(--c-focus)" stroke-width="2.5" />
        </g>
      </g>

      <!-- drawn after the curves so its halo masks the Euler zigzag; exact solution is labeled in the side readout -->
      <text :x="x(0) + 24" :y="y(-1.38)" class="lbl-sm c-physics halo">vector field f(u) = −λu</text>
    </svg>

    <div class="side">
      <div class="readout num">
        <div><span class="muted">λΔt</span> = <b class="c-focus">{{ fmt(r) }}</b> <span class="muted">(Δt = 0.5 fixed)</span></div>
        <div class="c-physics">- - exact e<sup>−λt</sup></div>
        <div :class="{ 'is-dim': $clicks < 1 }" class="layer">
          <div class="c-learned">● Euler steps of f</div>
          <div class="ind">factor 1 − λΔt = <b>{{ fmt(1 - r) }}</b></div>
        </div>
        <div :class="{ 'is-dim': $clicks < 2 }" class="layer">
          <div class="c-focus">○ flow-map jumps Φ<sub>Δt</sub></div>
          <div class="ind">factor e<sup>−λΔt</sup> = <b>{{ fmt(Math.exp(-r)) }}</b></div>
        </div>
      </div>
      <div class="layer verdict" :style="{ opacity: $clicks >= 4 ? 1 : 0 }">
        Euler stable only if<br><Tex e="|1-\lambda\Delta t|<1 \;\iff\; \lambda\Delta t<2" /><br>
        <span class="muted">The flow map is exact at any Δt.</span>
      </div>
      <label class="slider muted">
        live λΔt
        <input type="range" min="0.05" max="2.5" step="0.05" :value="r" @input="override = +($event.target as HTMLInputElement).value">
      </label>
    </div>
  </div>
</template>

<style scoped>
.fm { display: flex; gap: 24px; align-items: flex-start; }
.side { width: 276px; display: flex; flex-direction: column; gap: 18px; padding-top: 8px; }
.readout { display: flex; flex-direction: column; gap: 8px; font-size: 17px; }
.verdict { font-size: 17px; line-height: 1.5; }
.tick { font-size: 13px; fill: var(--fg-muted); }
.axis { font-size: 16px; fill: var(--fg-muted); font-style: italic; }
.lbl-sm { font-size: 15px; }
.lbl-sm.c-physics { fill: var(--c-physics); } .lbl-sm.c-learned { fill: var(--c-learned); } .lbl-sm.c-focus { fill: var(--c-focus); }
.slider { font-size: 12px; display: flex; align-items: center; gap: 8px; }
.slider input { appearance: auto; -webkit-appearance: auto; width: 170px; height: 18px; padding: 0; border: none; background: transparent; accent-color: var(--c-focus); }
.ind { padding-left: 18px; }
.halo { paint-order: stroke; stroke: var(--bg); stroke-width: 5px; stroke-linejoin: round; }
</style>
