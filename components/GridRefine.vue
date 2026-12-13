<!--
  Slide 20 · discretization invariance (ILLUSTRATION). The same continuous initial temperature a(x, y) and the
  same diffused field u(T, x, y) (utils/grid2d.ts), resampled at the cell centres of an n × n grid.
  props: n (16 | 32 | 64), emph (highlight θ and the grid size)
-->
<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import * as d3 from 'd3'
import { paint, sample, temp, TWO_ALPHA_T } from '../utils/grid2d'

const props = withDefaults(defineProps<{ n?: number, emph?: boolean }>(), { n: 16, emph: false })
const left = ref<HTMLCanvasElement | null>(null), right = ref<HTMLCanvasElement | null>(null)
const cmap = (t: number) => d3.interpolateInferno(0.05 + 0.9 * t)
const draw = () => {
  paint(left.value, props.n, sample(props.n, (x, y) => temp(x, y)), cmap, 0, 1)
  paint(right.value, props.n, sample(props.n, (x, y) => temp(x, y, TWO_ALPHA_T)), cmap, 0, 1)
}
onMounted(draw)
watch(() => props.n, draw)
const bar = d3.range(0, 1.0001, 0.05).map(t => cmap(t)).join(',')
</script>

<template>
  <div class="gr">
    <div class="pn">
      <div class="tt c-field"><b>Initial temperature</b> <Tex e="a(x,y)" /></div>
      <canvas ref="left" class="hm" />
      <div class="nn" :class="{ on: emph }">{{ n }} × {{ n }}</div>
    </div>
    <div class="op">
      <Tex e="\xrightarrow{\;\mathcal G_{\htmlClass{tc-learned}{\theta}}\;}" />
      <div class="th" :class="{ on: emph }">same <Tex e="\htmlClass{tc-learned}{\theta}" /></div>
    </div>
    <div class="pn">
      <div class="tt c-learned"><b>Temperature at</b> <Tex e="T" /> <Tex e="u(T,x,y)" /></div>
      <canvas ref="right" class="hm" />
      <div class="nn" :class="{ on: emph }">{{ n }} × {{ n }}</div>
    </div>
    <div class="cb">
      <div class="bar" :style="{ background: `linear-gradient(to top, ${bar})` }" />
      <div class="cl"><span>1</span><span>0</span></div>
    </div>
  </div>
</template>

<style scoped>
.gr { display: flex; align-items: center; justify-content: center; gap: 22px; }
.pn { display: flex; flex-direction: column; align-items: center; gap: 4px; }
.tt { font-size: 15px; white-space: nowrap; }
.hm { width: 200px; height: 200px; image-rendering: pixelated; border: 1px solid var(--rule); display: block; }
.nn { font-size: 15px; font-weight: 700; color: var(--fg-muted); padding: 0 8px; border-radius: 3px; transition: all var(--t-fast); font-variant-numeric: tabular-nums; }
.nn.on { color: var(--c-focus); background: color-mix(in srgb, var(--c-focus) 12%, white); }
.op { display: flex; flex-direction: column; align-items: center; font-size: 22px; gap: 6px; }
.th { font-size: 14px; color: var(--fg-muted); padding: 1px 8px; border-radius: 3px; transition: all var(--t-fast); }
.th.on { background: color-mix(in srgb, var(--c-learned) 14%, white); color: var(--c-learned); font-weight: 700; }
.cb { display: flex; gap: 4px; align-self: center; height: 200px; margin-top: 12px; }
.cb .bar { width: 12px; height: 100%; border: 1px solid var(--rule); }
.cb .cl { display: flex; flex-direction: column; justify-content: space-between; font-size: 11px; color: var(--fg-muted); }
</style>
