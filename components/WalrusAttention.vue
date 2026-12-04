<!--
  S19a · which tokens one patch can attend to (SCHEMATIC reach, not learned weights).
  Three consecutive frames of the dye drifting right (exact advection–diffusion field, utils/fields.ts) with a patch grid.
  step: 0 frames + selected patch at the blob's leading edge (last frame)
        1 temporal: the same position in this and earlier frames (orange)
        2 causal: select the same position in the middle frame → the later frame stays dark
        3 spatial: back to the last frame; every patch of that frame (blue)
        4 ×L blocks → one output frame, one step later
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { CMAPS, field, renderField } from '../utils/fields'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const D = 0.02, S0 = 0.15, X0: [number, number] = [-0.55, 0], V: [number, number] = [0.9, 0]
const TS = [0, 0.3, 0.6, 0.9]
const imgs = TS.map(t => renderField(field({ D, s0: S0, x0: X0, t, v: V }), CMAPS.dye, 1, 90))
const SZ = 150, G = 6, cell = SZ / G
// selected patch: leading edge of the blob in the last observed frame (t = 0.6)
const edgeX = X0[0] + V[0] * 0.6 + 1.3 * Math.sqrt(S0 * S0 + 2 * D * 0.6)
const col = Math.min(G - 1, Math.floor(((edgeX + 1) / 2) * G))
const row = Math.floor(G / 2)
const sel = computed(() => (s.value === 2 ? 1 : 2)) // selected frame index
const lit = (f: number, c: number, r: number) => {
  if (s.value === 1 || s.value === 2) return c === col && r === row && f <= sel.value ? 'tmp' : ''
  if (s.value >= 3) return f === 2 ? 'spa' : ''
  return ''
}
const dark = (f: number) => s.value === 2 && f > sel.value
</script>

<template>
  <div class="wa">
    <div v-for="f in 3" :key="f" class="fr" :class="{ dark: dark(f - 1) }">
      <div class="box">
        <img :src="imgs[f - 1]" :width="SZ" :height="SZ" alt="">
        <svg :viewBox="`0 0 ${SZ} ${SZ}`" :width="SZ" :height="SZ" class="ov">
          <g v-for="c in G" :key="c">
            <rect v-for="r in G" :key="r" :x="(c - 1) * cell" :y="(r - 1) * cell" :width="cell" :height="cell"
                  :class="['cell', lit(f - 1, c - 1, r - 1)]" />
          </g>
          <rect v-if="f - 1 === sel" :x="col * cell" :y="row * cell" :width="cell" :height="cell" class="selbox" />
        </svg>
      </div>
      <div class="lab">{{ ['t − 2Δt', 't − Δt', 't'][f - 1] }}</div>
    </div>
    <div v-if="s >= 4" class="arrow">→ ×L blocks →</div>
    <div v-if="s >= 4" class="fr out">
      <div class="box"><img :src="imgs[3]" :width="SZ" :height="SZ" alt=""></div>
      <div class="lab c-learned">one step: t + Δt</div>
    </div>
  </div>
</template>

<style scoped>
.wa { display: flex; align-items: flex-start; gap: 12px; }
.fr { display: flex; flex-direction: column; align-items: center; gap: 4px; transition: opacity var(--t-fast); }
.fr.dark { opacity: 0.25; }
.box { position: relative; width: 150px; height: 150px; border: 1px solid var(--rule); }
.box img { display: block; }
.ov { position: absolute; inset: 0; }
.cell { fill: transparent; stroke: #999; stroke-width: 0.5; }
.cell.tmp { fill: #f39c4a; fill-opacity: 0.45; }
.cell.spa { fill: #4a90d9; fill-opacity: 0.3; }
.selbox { fill: none; stroke: #111; stroke-width: 2.5; }
.lab { font-size: 13px; color: var(--fg-muted); }
.arrow { align-self: center; font-size: 14px; color: var(--fg-muted); margin-top: -18px; }
.out .box { border: 2px dashed var(--c-learned); }
</style>
