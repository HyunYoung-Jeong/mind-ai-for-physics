<!--
  FrameStrip — the talk's recurring device for "which frames did the model see?".
  Pure function of props (the slide maps $clicks → props), so it is deterministic and exportable.
  kinds:  true   = observed/simulated frame the model received  (cyan, solid)
          target = true frame used only as a training target     (cyan, dotted, faint)
          pred   = model output                                  (magenta, dashed)
          empty  = slot to be filled                              (grey, dashed)
          ask    = empty slot posed as a question                 (yellow, dashed)
  Thumbnails are procedural shear-layer patterns: SCHEMATIC, not simulation data.
-->
<script setup lang="ts">
import { computed } from 'vue'
import * as d3 from 'd3'

export interface Slot { key: string, pos: number, kind: 'true' | 'target' | 'pred' | 'empty' | 'ask', t?: number, label?: string, dim?: boolean }
const props = withDefaults(defineProps<{
  slots: Slot[]
  window?: [number, number] | null   // positions covered by the input bracket
  windowLabel?: string
  delta?: number | null              // position receiving a "+Δû" arrow from pos−1
  w?: number
  gap?: number
}>(), { window: null, windowLabel: 'input history U', delta: null, w: 150, gap: 42 })

const h = computed(() => Math.round(props.w * 0.62))
const left = (pos: number) => pos * (props.w + props.gap)

// ---- procedural shear-layer thumbnail (seedless, closed-form ⇒ deterministic) ----
const cache = new Map<number, string>()
function thumb(t: number): string {
  const k = Math.round(t * 100)
  if (cache.has(k)) return cache.get(k)!
  const W = 96, H = 60
  const c = document.createElement('canvas'); c.width = W; c.height = H
  const ctx = c.getContext('2d')!
  const img = ctx.createImageData(W, H)
  const A = 0.015 * t     // interface amplitude grows with t
  const roll = 0.35 * t   // roll-up strength grows with t
  for (let j = 0; j < H; j++) {
    for (let i = 0; i < W; i++) {
      const x = i / W, y = j / H
      let s = 0
      for (const [y0, sgn] of [[0.3, 1], [0.7, -1]] as const) {
        const d = y - y0
        const xw = x + sgn * roll * 0.05 * Math.sin(2 * Math.PI * 2 * x + 0.6 * t) * Math.exp(-(d * d) / 0.006)
        const eta = A * Math.sin(2 * Math.PI * 2 * xw + 0.6 * t)
        s += 0.5 * Math.tanh((sgn * (d - eta)) / 0.035)
      }
      const v = Math.min(1, Math.max(0, s)) // 1 between the two shear layers, 0 outside
      const col = d3.rgb(d3.interpolateViridis(v))
      const o = 4 * (j * W + i)
      img.data[o] = col.r; img.data[o + 1] = col.g; img.data[o + 2] = col.b; img.data[o + 3] = 255
    }
  }
  ctx.putImageData(img, 0, 0)
  const url = c.toDataURL()
  cache.set(k, url)
  return url
}

const width = computed(() => Math.max(...props.slots.map(s => s.pos)) * (props.w + props.gap) + props.w)
</script>

<template>
  <div class="strip" :style="{ width: `${width}px`, height: `${h + 64}px` }">
    <div v-for="s in slots" :key="s.key" class="slot" :class="[s.kind, { 'is-context': s.dim }]"
         :style="{ transform: `translateX(${left(s.pos)}px)`, width: `${w}px` }">
      <div class="frame" :style="{ height: `${h}px` }">
        <img v-if="s.kind === 'true' || s.kind === 'pred' || s.kind === 'target'" :src="thumb(s.t ?? 0)" alt="">
        <span v-else-if="s.kind === 'ask'" class="q">?</span>
      </div>
      <div class="cap"><Tex v-if="s.label" :e="s.label" /></div>
    </div>

    <!-- +Δû arrow -->
    <svg v-if="delta != null" class="delta" :style="{ left: `${left(delta) - gap - 4}px`, top: '-30px' }" :width="gap + 8" height="34">
      <path :d="`M4,30 Q${(gap + 8) / 2},2 ${gap + 4},30`" fill="none" stroke="var(--c-learned)" stroke-width="2" marker-end="url(#fs-a)" />
      <defs><marker id="fs-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-learned)" /></marker></defs>
    </svg>
    <div v-if="delta != null" class="delta-lbl c-learned" :style="{ left: `${left(delta) - gap / 2 - 22}px` }">
      <Tex e="+\widehat{\Delta u}" />
    </div>

    <!-- input-window bracket -->
    <div v-if="window" class="bracket" :style="{ left: `${left(window[0])}px`, width: `${left(window[1]) - left(window[0]) + w}px`, top: `${h + 34}px` }">
      <span>{{ windowLabel }}</span>
    </div>
  </div>
</template>

<style scoped>
.strip { position: relative; }
.slot { position: absolute; top: 0; left: 0; transition: transform var(--t-slow) var(--ease), opacity var(--t-fast) var(--ease); }
.frame { border: 2.5px solid transparent; border-radius: 4px; display: grid; place-items: center; overflow: hidden; box-sizing: border-box; }
.frame img { width: 100%; height: 100%; object-fit: cover; display: block; }
.true .frame { border-color: var(--c-field); }
.target .frame { border: 2.5px dotted var(--c-field); opacity: 0.55; }
.pred .frame { border: 2.5px dashed var(--c-learned); }
.empty .frame { border: 2px dashed var(--c-prior); }
.ask .frame { border: 2.5px dashed var(--c-focus); }
.q { font-size: 40px; color: var(--c-focus); font-weight: 600; }
.cap { text-align: center; font-size: 17px; margin-top: 4px; min-height: 26px; }
.true .cap { color: var(--c-field); } .target .cap { color: var(--c-field); opacity: 0.7; }
.pred .cap { color: var(--c-learned); } .empty .cap, .ask .cap { color: var(--fg-muted); }
.delta { position: absolute; overflow: visible; }
.delta-lbl { position: absolute; top: -34px; font-size: 15px; }
.bracket {
  position: absolute; height: 12px; border: 2px solid var(--c-focus); border-top: none;
  border-radius: 0 0 6px 6px; transition: left var(--t-slow) var(--ease), width var(--t-slow) var(--ease);
}
.bracket span { position: absolute; top: 12px; left: 50%; transform: translateX(-50%); white-space: nowrap; font-size: 14px; color: var(--c-focus); }
</style>
