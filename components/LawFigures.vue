<!--
  Slide 3 · three ILLUSTRATIONS (not simulations): vortex street behind a cylinder (vorticity of alternating
  Gaussian vortices), an electromagnetic wave (E ⟂ B ⟂ propagation), a rod heated at one end.
  kind: 'flow' | 'em' | 'heat'
-->
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import * as d3 from 'd3'

const props = defineProps<{ kind: 'flow' | 'em' | 'heat' }>()
const W = 270, H = 160
const cv = ref<HTMLCanvasElement | null>(null)

// vortex street: vorticity of a row of alternating vortices behind a cylinder at (40, 80)
onMounted(() => {
  if (props.kind !== 'flow' || !cv.value) return
  const s = 2, c = cv.value; c.width = W * s; c.height = H * s
  const ctx = c.getContext('2d')!, img = ctx.createImageData(c.width, c.height)
  const vort = d3.range(7).map(k => ({ x: 78 + k * 34, y: 80 + (k % 2 ? 13 : -13), g: (k % 2 ? -1 : 1) * Math.exp(-k * 0.06), r: 7 + k * 0.9 }))
  for (let py = 0; py < c.height; py++) for (let px = 0; px < c.width; px++) {
    const x = px / s, y = py / s
    let w = 0
    for (const v of vort) w += v.g * Math.exp(-((x - v.x) ** 2 + (y - v.y) ** 2) / (2 * v.r * v.r))
    // shear layers leaving the cylinder
    w += 0.9 * Math.exp(-((y - 62) ** 2) / 18) * Math.exp(-((x - 58) ** 2) / 300) - 0.9 * Math.exp(-((y - 98) ** 2) / 18) * Math.exp(-((x - 58) ** 2) / 300)
    const col = d3.rgb(d3.interpolateRdBu(0.5 - 0.48 * Math.max(-1, Math.min(1, w))))
    const k = 4 * (py * c.width + px)
    img.data[k] = col.r; img.data[k + 1] = col.g; img.data[k + 2] = col.b; img.data[k + 3] = 255
  }
  ctx.putImageData(img, 0, 0)
})

// EM wave in oblique projection: E vertical, B "horizontal" (into the page)
const ax = d3.range(0, 1.0001, 0.01)
const X = (t: number) => 26 + t * 222, A = 46
const ePath = d3.line()(ax.map(t => [X(t), 84 - A * Math.sin(2 * Math.PI * 2 * t)] as [number, number]))!
const bProj = (t: number) => { const b = 0.75 * A * Math.sin(2 * Math.PI * 2 * t); return [X(t) - 0.45 * b, 84 + 0.45 * b] as [number, number] }
const bPath = d3.line()(ax.map(bProj))!
const ticks = d3.range(0.025, 1, 0.05)

const rod = d3.range(0, 1.0001, 0.02)
const heatCol = (t: number) => d3.interpolateInferno(0.92 - 0.8 * t)
</script>

<template>
  <div class="lf">
    <template v-if="kind === 'flow'">
      <div class="cvw"><canvas ref="cv" :style="{ width: `${W}px`, height: `${H}px` }" />
        <svg :viewBox="`0 0 ${W} ${H}`" class="ov"><circle cx="40" cy="80" r="16" fill="#d5dae0" stroke="#5a6470" stroke-width="1.5" />
          <path d="M6,30 h18 M6,130 h18" stroke="#5a6470" stroke-width="1.6" marker-end="url(#lf-a)" />
          <defs><marker id="lf-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#5a6470" /></marker></defs></svg>
      </div>
    </template>
    <svg v-else-if="kind === 'em'" :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
      <defs><marker id="lf-k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--fg)" /></marker></defs>
      <line v-for="t in ticks" :key="`e${t}`" :x1="X(t)" :y1="84" :x2="X(t)" :y2="84 - A * Math.sin(4 * Math.PI * t)" stroke="#d6336c" stroke-width="1" opacity="0.6" />
      <line v-for="t in ticks" :key="`b${t}`" :x1="X(t)" :y1="84" :x2="bProj(t)[0]" :y2="bProj(t)[1]" stroke="#1971c2" stroke-width="1" opacity="0.6" />
      <path :d="bPath" fill="none" stroke="#1971c2" stroke-width="2.4" />
      <path :d="ePath" fill="none" stroke="#d6336c" stroke-width="2.4" />
      <line x1="16" y1="84" x2="262" y2="84" stroke="var(--fg)" stroke-width="1.5" marker-end="url(#lf-k)" />
      <text x="62" y="26" class="em" fill="#d6336c">E</text>
      <text x="22" y="128" class="em" fill="#1971c2">B</text>
      <text x="252" y="102" class="em sm" fill="var(--fg)">k</text>
    </svg>
    <svg v-else :viewBox="`0 0 ${W} ${H}`" :width="W" :height="H">
      <defs><linearGradient id="lf-rod"><stop v-for="t in rod" :key="t" :offset="t" :stop-color="heatCol(t)" /></linearGradient></defs>
      <path d="M14,92 q6,-14 0,-26 q10,8 8,-20 q12,16 10,34 q6,-6 4,-16 q10,14 2,28 z" fill="#f08c00" opacity="0.9" />
      <rect x="40" y="56" width="216" height="34" rx="4" fill="url(#lf-rod)" stroke="#5a6470" stroke-width="1.2" />
      <text x="44" y="46" class="lb">hot</text>
      <text x="252" y="46" class="lb" text-anchor="end">cold</text>
      <line x1="40" y1="130" x2="256" y2="130" stroke="var(--grid)" class="is-grid" />
      <path :d="d3.line()(rod.map(t => [40 + 216 * t, 104 + 26 * t] as [number, number]))!" fill="none" stroke="var(--fg)" stroke-width="2" />
      <text x="260" y="134" class="lb it">x</text>
      <text x="24" y="110" class="lb it">T</text>
    </svg>
  </div>
</template>

<style scoped>
.lf { display: flex; justify-content: center; }
.cvw { position: relative; width: 270px; height: 160px; border-radius: 4px; overflow: hidden; }
.cvw canvas { display: block; }
.ov { position: absolute; inset: 0; width: 100%; height: 100%; }
.em { font-size: 20px; font-weight: 700; font-style: italic; font-family: "KaTeX_Main", serif; }
.lb { font-size: 13px; fill: var(--fg-muted); font-weight: 600; } .it { font-style: italic; }
</style>
