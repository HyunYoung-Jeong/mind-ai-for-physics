<!--
  Slides 44–47 · procedural field ILLUSTRATIONS (not simulation data), time-parameterized so frames can step.
  All fields are closed-form in a fixed 270×160 view with fixed colour ranges, so every frame of a kind is comparable.
    wake   cylinder wake (vorticity of alternating vortices convected downstream; t in shedding half-periods), RdBu
    wave   acoustic pressure: circular wavefront from a point source, radius grows with t, RdBu
    rd     reaction–diffusion-like labyrinth pattern drifting with t, viridis
    shear  shear-layer roll-up (unseen system on slide 46), viridis
    temp   2D temperature field T(x, y), inferno                      (slide 47)
    vel3d  3D velocity v(x, y, z): arrows in an oblique box (SVG)      (slide 47)
    pres3d 3D pressure p(x, y, z): coloured slice in an oblique box    (slide 47)
-->
<script setup lang="ts">
import { computed } from 'vue'
import * as d3 from 'd3'

const p = withDefaults(defineProps<{ kind: 'wake' | 'wave' | 'rd' | 'shear' | 'temp' | 'vel3d' | 'pres3d', t?: number, w?: number, h?: number }>(), { t: 0, w: 150, h: 89 })
const W = 270, H = 160
const clamp = (v: number) => Math.max(-1, Math.min(1, v))
const smooth = (a: number, b: number, x: number) => { const s = Math.max(0, Math.min(1, (x - a) / (b - a))); return s * s * (3 - 2 * s) }

function wake(x: number, y: number, t: number) {
  let w = 0
  const k0 = Math.floor(t)
  for (let j = -k0 - 2; j < 12 - k0; j++) {
    const xv = 50 + 26 * (j + t)
    if (xv < 30 || xv > 320) continue
    const sgn = (((j % 2) + 2) % 2) ? -1 : 1
    const amp = 5 + 12 * smooth(50, 120, xv)
    const g = sgn * smooth(42, 80, xv) * Math.exp(-(xv - 80) / 600)
    const r = 8.5 + (xv - 50) * 0.03
    w += g * Math.exp(-((x - xv) ** 2 + (y - 80 - sgn * amp) ** 2) / (2 * r * r))
  }
  const sh = Math.exp(-((x - 58) ** 2) / 260)
  w += 0.9 * sh * (Math.exp(-((y - 64) ** 2) / 20) - Math.exp(-((y - 96) ** 2) / 20))
  return d3.rgb(d3.interpolateRdBu(0.5 - 0.48 * clamp(1.3 * w)))
}
function wave(x: number, y: number, t: number) {
  const r = Math.hypot(x - 80, y - 80), R = 46 + 24 * t, lam = 22
  const v = r > R ? 0 : Math.sin(2 * Math.PI * (R - r) / lam) * Math.exp(-(R - r) / 70) * Math.min(1, 40 / Math.max(r, 1)) ** 0.4
  return d3.rgb(d3.interpolateRdBu(0.5 - 0.46 * clamp(1.4 * v)))
}
const KV = d3.range(6).map(i => { const a = i * Math.PI / 6 + 0.21 * i * i; return [Math.cos(a), Math.sin(a), 1.7 * i + 0.4] })
function rd(x: number, y: number, t: number) {
  const k = 2 * Math.PI / 44
  let f = 0
  for (const [cx, cy, ph] of KV) f += Math.cos(k * (cx * x + cy * y) + ph + 0.6 * t * (cx + 0.5))
  f += 0.9 * Math.cos(k * 0.71 * (x - y) + 0.2 * t)
  return d3.rgb(d3.interpolateViridis(0.5 + 0.5 * Math.tanh(0.8 * f)))
}
function shear(x: number, y: number, t: number) {
  const X = x / W, Y = y / H, A = 0.03 + 0.012 * t, roll = 0.5 + 0.3 * t
  let s = 0
  for (const [y0, sgn] of [[0.3, 1], [0.7, -1]] as const) {
    const d = Y - y0
    const xw = X + sgn * roll * 0.05 * Math.sin(4 * Math.PI * X + 0.6 * t) * Math.exp(-(d * d) / 0.006)
    s += 0.5 * Math.tanh((sgn * (d - A * Math.sin(4 * Math.PI * xw + 0.6 * t))) / 0.035)
  }
  return d3.rgb(d3.interpolateViridis(Math.min(1, Math.max(0, s))))
}
function temp(x: number, y: number) {
  const g = (cx: number, cy: number, s: number) => Math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s))
  const v = 0.15 + 0.75 * g(90, 70, 38) + 0.45 * g(200, 110, 30) + 0.1 * (y / H)
  return d3.rgb(d3.interpolateInferno(Math.min(0.95, v)))
}
function pres(x: number, y: number) {
  const v = 0.6 * Math.cos(2 * Math.PI * x / 180) * Math.cos(2 * Math.PI * y / 220) + 0.35 * Math.exp(-((x - 170) ** 2 + (y - 60) ** 2) / 900)
  return d3.rgb(d3.interpolateRdBu(0.5 - 0.45 * clamp(v)))
}

const cache = new Map<string, string>()
function paint(kind: string, t: number, pw: number, ph: number) {
  const key = `${kind}|${t.toFixed(3)}|${pw}x${ph}`
  if (cache.has(key)) return cache.get(key)!
  const c = document.createElement('canvas'); c.width = pw; c.height = ph
  const ctx = c.getContext('2d')!, img = ctx.createImageData(pw, ph)
  const fn = { wake, wave, rd, shear, temp, pres3d: pres }[kind as 'wake']
  for (let j = 0; j < ph; j++) for (let i = 0; i < pw; i++) {
    const col = fn((i + 0.5) * W / pw, (j + 0.5) * H / ph, t)
    const o = 4 * (j * pw + i)
    img.data[o] = col.r; img.data[o + 1] = col.g; img.data[o + 2] = col.b; img.data[o + 3] = 255
  }
  ctx.putImageData(img, 0, 0)
  const url = c.toDataURL()
  cache.set(key, url)
  return url
}

const raster = computed(() => (p.kind === 'vel3d' ? '' : paint(p.kind, p.t, p.kind === 'pres3d' ? 270 : Math.round(p.w * 2), p.kind === 'pres3d' ? 160 : Math.round(p.h * 2))))

// oblique box for the 3D kinds: front face [0,1]×[0,1] scaled, depth offset (dx, dy) per unit z
const B = { x0: 28, y0: 64, sx: 160, sy: 100, dx: 72, dy: -54 }
const P = (x: number, y: number, z: number) => [B.x0 + B.sx * x + B.dx * z, B.y0 + B.sy * (1 - y) + B.dy * z] as const
const box = computed(() => {
  const c = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]].map(v => P(v[0], v[1], v[2]))
  const e = [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]]
  return e.map(([a, b]) => ({ x1: c[a][0], y1: c[a][1], x2: c[b][0], y2: c[b][1], back: [4, 5, 6, 7].includes(a) && [4, 5, 6, 7].includes(b) || (a === 0 && b === 4) }))
})
const arrows = computed(() => {
  const out: { x1: number, y1: number, x2: number, y2: number }[] = []
  for (const z of [0.2, 0.55, 0.9]) for (const y of [0.2, 0.5, 0.8]) for (const x of [0.15, 0.45, 0.75]) {
    const vx = 0.16 + 0.05 * Math.sin(6 * y + 2 * z), vy = 0.06 * Math.sin(5 * x + 3 * z), vz = 0.05 * Math.cos(4 * y)
    const [a, b] = P(x, y, z), [c, d] = P(x + vx, y + vy, z + vz)
    out.push({ x1: a, y1: b, x2: c, y2: d })
  }
  return out
})
// horizontal slice y = 0.5: image (u → x, v → z) mapped onto the parallelogram by an affine transform
const slice = computed(() => {
  const [ox, oy] = P(0, 0.5, 0)
  return `matrix(${B.sx / W},0,${B.dx / H},${B.dy / H},${ox},${oy})`
})
</script>

<template>
  <div class="dynf" :style="{ width: `${w}px`, height: `${h}px` }">
    <template v-if="kind === 'vel3d' || kind === 'pres3d'">
      <svg viewBox="0 0 270 190" :width="w" :height="h">
        <defs><marker id="dynf-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0,0L10,5L0,10z" fill="#1d4f91" /></marker></defs>
        <line v-for="(e, i) in box" :key="`b${i}`" v-bind="e" :stroke="e.back ? '#aab4c0' : '#5a6470'" :stroke-dasharray="e.back ? '3 3' : undefined" stroke-width="1.3" />
        <template v-if="kind === 'vel3d'">
          <line v-for="(a, i) in arrows" :key="`a${i}`" v-bind="a" stroke="#1d4f91" stroke-width="1.6" marker-end="url(#dynf-a)" />
        </template>
        <g v-else>
          <image :href="raster" :width="W" :height="H" preserveAspectRatio="none" :transform="slice" opacity="0.95" />
        </g>
      </svg>
    </template>
    <template v-else>
      <img :src="raster" alt="" style="width: 100%; height: 100%; max-width: none">
      <svg v-if="kind === 'wake'" class="ov" :viewBox="`0 0 ${W} ${H}`" preserveAspectRatio="none">
        <circle cx="40" cy="80" r="15" fill="#d5dae0" stroke="#5a6470" stroke-width="1.5" />
      </svg>
      <svg v-else-if="kind === 'wave'" class="ov" :viewBox="`0 0 ${W} ${H}`" preserveAspectRatio="none">
        <circle cx="70" cy="80" r="3.5" fill="#333" />
      </svg>
    </template>
  </div>
</template>

<style scoped>
.dynf { position: relative; overflow: hidden; }
.dynf img { width: 100%; height: 100%; display: block; }
.ov { position: absolute; inset: 0; width: 100%; height: 100%; }
</style>
