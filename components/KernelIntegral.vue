<!--
  Slide 22 · kernel integral on a 16 × 16 grid (ILLUSTRATION, single channel).
  Input feature v(x_j): the slide-20 temperature field. Learnable kernel (illustrative):
    κ(x, y) = exp(−|x − y|²_periodic / (2 σ(x)²)),  σ(x) = 0.05 + 0.12 x₁   (depends on x and y, not only on x − y)
  Output (K v)(x_i) = Σ_j κ(x_i, x_j) v(x_j) w_j with w_j = 1/N.
  props: stage 0 hidden · 1 three panels, preset x_i · 2 click an output cell to choose x_i · 3 all targets (N² pairs)
  The selected cell is a live extra; it resets to the preset when the stage changes.
-->
<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import * as d3 from 'd3'
import { paint, sample, temp } from '../utils/grid2d'

const props = withDefaults(defineProps<{ stage?: number }>(), { stage: 1 })
const n = 16, N = n * n, PRESET = 4 * n + 11
const sel = ref(PRESET)
watch(() => props.stage, () => (sel.value = PRESET))

const cx = (k: number) => ((k % n) + 0.5) / n, cy = (k: number) => 1 - (Math.floor(k / n) + 0.5) / n
const v = sample(n, (x, y) => temp(x, y))
const pd = (a: number, b: number) => { const d = Math.abs(a - b); return Math.min(d, 1 - d) }
const kappa = (i: number, j: number) => {
  const s = 0.05 + 0.12 * cx(i), d2 = pd(cx(i), cx(j)) ** 2 + pd(cy(i), cy(j)) ** 2
  return Math.exp(-d2 / (2 * s * s))
}
const out = d3.range(N).map(i => d3.sum(d3.range(N), j => kappa(i, j) * v[j]) / N)
const oMax = d3.max(out)!
const kRow = computed(() => d3.range(N).map(j => kappa(sel.value, j)))

const cv = ref<HTMLCanvasElement | null>(null), ck = ref<HTMLCanvasElement | null>(null), co = ref<HTMLCanvasElement | null>(null)
const vir = (t: number) => d3.interpolateViridis(t), pur = (t: number) => d3.interpolateRdPu(0.05 + 0.9 * t)
const draw = () => {
  paint(cv.value, n, v, vir, 0, 1)
  paint(ck.value, n, kRow.value, pur, 0, 1)
  paint(co.value, n, out, vir, 0, oMax)
}
onMounted(draw)
watch(kRow, draw)
const S = 160, c = S / n
const pick = (e: MouseEvent) => {
  if (props.stage !== 2) return
  const r = (e.currentTarget as HTMLElement).getBoundingClientRect()
  const i = Math.floor(((e.clientX - r.left) / r.width) * n), j = Math.floor(((e.clientY - r.top) / r.height) * n)
  if (i >= 0 && i < n && j >= 0 && j < n) sel.value = j * n + i
  e.stopPropagation()
}
const pos = computed(() => ({ left: `${(sel.value % n) * c}px`, top: `${Math.floor(sel.value / n) * c}px`, width: `${c}px`, height: `${c}px` }))
</script>

<template>
  <div class="ki">
    <div v-show="stage < 3" class="pn">
      <div class="tt"><b>Input Feature Field</b><br><Tex e="v(x_j)" /></div>
      <div class="box"><canvas ref="cv" class="hm" />
        <div class="mk dot" :style="pos" />
      </div>
    </div>
    <div v-show="stage < 3" class="op">×</div>
    <div v-show="stage < 3" class="pn">
      <div class="tt"><b>Kernel Weights</b><br><Tex e="\htmlClass{tc-learned}{\kappa_\theta}(\htmlClass{tc-focus}{x_i},x_j)" /></div>
      <div class="box"><canvas ref="ck" class="hm" />
        <div class="mk" :style="pos" />
      </div>
    </div>
    <div v-show="stage < 3" class="op">Σ</div>
    <div class="pn">
      <div class="tt"><b>Output Feature Field</b><br><Tex e="(\mathcal K_\theta v)(\htmlClass{tc-focus}{x_i})" /></div>
      <div class="box" :class="{ pickable: stage === 2, all: stage >= 3 }" @click="pick"><canvas ref="co" class="hm" />
        <div v-if="stage < 3" class="mk" :style="pos" />
        <div v-if="stage < 3" class="val" :style="{ left: pos.left, top: `calc(${pos.top} - 24px)` }">{{ out[sel].toFixed(3) }}</div>
      </div>
    </div>
  </div>
  <div v-if="stage < 3" class="hint" :style="{ visibility: stage === 2 ? 'visible' : 'hidden' }">click any output cell to move <Tex e="\htmlClass{tc-focus}{x_i}" /></div>
</template>

<style scoped>
.ki { display: flex; align-items: center; justify-content: center; gap: 14px; }
.pn { display: flex; flex-direction: column; align-items: center; gap: 4px; }
.tt { font-size: 14px; text-align: center; line-height: 1.3; }
.tt b { color: var(--blue); }
.box { position: relative; width: 160px; height: 160px; }
.hm { width: 160px; height: 160px; image-rendering: pixelated; border: 1px solid var(--rule); display: block; }
.box.pickable { cursor: crosshair; }
.box.all { outline: 3px solid var(--c-focus); outline-offset: 2px; }
.mk { position: absolute; box-sizing: border-box; border: 2.5px solid var(--c-focus); box-shadow: 0 0 0 1.5px #fff; pointer-events: none; }
.mk.dot { border-style: dashed; }
.val { position: absolute; font-size: 13px; font-weight: 700; color: #fff; background: var(--c-focus); padding: 0 5px; border-radius: 3px; transform: translateX(-35%); pointer-events: none; font-variant-numeric: tabular-nums; }
.op { font-size: 24px; color: var(--fg-muted); margin-top: 30px; }
.hint { text-align: center; font-size: 13px; color: var(--fg-muted); margin-top: 2px; }
</style>
