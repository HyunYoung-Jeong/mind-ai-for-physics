<!--
  Slide 49 · which patches one query patch can attend to (reachable range, uniform highlight, NOT attention weights).
  Four frames of a dye band drifting right and spreading: exact advection–diffusion solution of an anisotropic
  Gaussian, u = A σx0 σy0/(σx σy) · exp(−(x−x0−vt)²/(2σx²) − y²/(2σy²)), σ²(t) = σ0² + 2Dt.
  mode: 'time'  same location in every frame (teal), other patches dimmed, connecting lines drawn in order
        'space' every patch of the current frame (teal), past frames dimmed
        'time3' / 'space3' the same ranges with all frames sharp (slide 49 ③)
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useNav } from '@slidev/client'
import { CMAPS, renderField } from '../utils/fields'

const props = defineProps<{ mode: 'time' | 'space' | 'time3' | 'space3' }>()
const { isPrintMode } = useNav()

const D = 0.01, SX0 = 0.3, SY0 = 0.45, X0 = -0.75, V = 0.3
const band = (t: number) => {
  const sx2 = SX0 ** 2 + 2 * D * t, sy2 = SY0 ** 2 + 2 * D * t
  const a = (SX0 * SY0) / Math.sqrt(sx2 * sy2), cx = X0 + V * t
  return (x: number, y: number) => a * Math.exp(-((x - cx) ** 2) / (2 * sx2) - (y * y) / (2 * sy2))
}
const imgs = [0, 1, 2, 3].map(t => renderField(band(t), CMAPS.dye, 0.8, 120))
const SZ = 170, GAP = 44, G = 6, cell = SZ / G
const QC = 4, QR = 2 // query patch: dye front has just reached it in the last frame (band core sits one patch to the left)
const LABELS = ['t − 3Δt', 't − 2Δt', 't − Δt', 't']
const W = 4 * SZ + 3 * GAP

const time = computed(() => props.mode.startsWith('time'))
const sharp = computed(() => props.mode.endsWith('3'))
const lit = (f: number, c: number, r: number) => time.value ? (c === QC && r === QR) : f === 3
const dimCell = (f: number, c: number, r: number) => props.mode === 'time' && !lit(f, c, r)
const dimFrame = (f: number) => props.mode === 'space' && f < 3
const cx = (f: number) => f * (SZ + GAP) + (QC + 0.5) * cell
const cy = (QR + 0.5) * cell
</script>

<template>
  <div class="wat" :style="{ width: `${W}px` }">
    <div class="wat-row">
      <div v-for="f in 4" :key="f" class="wat-fr" :class="{ 'wat-dim': dimFrame(f - 1) }" :style="{ left: `${(f - 1) * (SZ + GAP)}px` }">
        <img :src="imgs[f - 1]" :width="SZ" :height="SZ" alt="">
        <svg :viewBox="`0 0 ${SZ} ${SZ}`" :width="SZ" :height="SZ" class="wat-ov">
          <g v-for="c in G" :key="c">
            <rect v-for="r in G" :key="r" :x="(c - 1) * cell" :y="(r - 1) * cell" :width="cell" :height="cell"
                  :class="['wat-cell', { 'wat-veil': dimCell(f - 1, c - 1, r - 1) }]" />
          </g>
          <g v-for="c in G" :key="`h${c}`">
            <template v-for="r in G" :key="r">
              <rect v-if="lit(f - 1, c - 1, r - 1) && !(f === 4 && c - 1 === QC && r - 1 === QR)"
                    :x="(c - 1) * cell + 1.5" :y="(r - 1) * cell + 1.5" :width="cell - 3" :height="cell - 3" class="wat-hit" />
            </template>
          </g>
          <rect v-if="f === 4" :x="QC * cell + 1.5" :y="QR * cell + 1.5" :width="cell - 3" :height="cell - 3" class="wat-q" />
        </svg>
        <div class="wat-lab">{{ LABELS[f - 1] }}</div>
      </div>
      <svg v-if="mode === 'time'" class="wat-links" :viewBox="`0 0 ${W} ${SZ}`" :width="W" :height="SZ">
        <line v-for="f in 3" :key="f" :x1="cx(f - 1) + cell / 2 - 1" :y1="cy" :x2="cx(f) - cell / 2 + 1" :y2="cy"
              class="wat-lk" :class="{ 'wat-anim': !isPrintMode }" :style="{ animationDelay: `${0.35 + 0.45 * (f - 1)}s` }" pathLength="1" />
      </svg>
      <div class="wat-qtag" :style="{ left: `${3 * (SZ + GAP) + QC * cell - 8}px` }">Query</div>
    </div>
  </div>
</template>

<style scoped>
.wat { margin: 0 auto; }
.wat-row { position: relative; height: 222px; }
.wat-fr { position: absolute; top: 22px; width: 170px; transition: opacity var(--t-fast); }
.wat-fr.wat-dim { opacity: 0.28; }
.wat-fr img { display: block; border: 1px solid var(--rule); box-sizing: content-box; }
.wat-ov { position: absolute; left: 1px; top: 1px; }
.wat-cell { fill: transparent; stroke: rgba(60, 60, 60, 0.45); stroke-width: 0.6; transition: fill var(--t-fast); }
.wat-cell.wat-veil { fill: rgba(255, 255, 255, 0.72); }
.wat-hit { fill: none; stroke: var(--c-field); stroke-width: 2.6; }
.wat-q { fill: none; stroke: var(--c-learned); stroke-width: 3.4; }
.wat-lab { text-align: center; font-size: 15px; color: var(--fg-muted); margin-top: 4px; font-family: "KaTeX_Main", serif; font-style: italic; }
.wat-links { position: absolute; left: 1px; top: 23px; overflow: visible; pointer-events: none; }
.wat-lk { stroke: var(--c-field); stroke-width: 2.4; }
.wat-lk.wat-anim { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 0.4s ease-out forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
.wat-qtag { position: absolute; top: 0; font-size: 13px; font-weight: 700; color: var(--c-learned); }
</style>
