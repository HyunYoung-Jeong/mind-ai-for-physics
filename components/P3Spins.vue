<!--
  S59 · Two illustrative 16×16 Ising configurations (from docs/images/part3-spins-illustration.svg; 1 = black spin).
  Unlike nearest-neighbour pairs are counted with periodic boundaries; the counts shown are computed here (62 / 222).
  labels: phase names + temperatures + counts · bounds: magenta edges between unlike neighbours
  pairs: one aligned (−J) and one anti-aligned (+J) example pair · phaseOnly: names without temperatures/counts
-->
<script setup lang="ts">
defineProps<{ labels?: boolean, bounds?: boolean, pairs?: boolean, phaseOnly?: boolean }>()

const RAW = [
  ['0101111111111111', '1111011111111111', '1111111111111111', '1111111111111111', '1111111110110111', '1111111111100011', '1111101111110110', '1110111111111111', '1111111111110111', '1111011111111111', '1110001110111111', '1110001111111111', '1110001111111111', '1111111111111111', '1111111111111111', '1111111111111111'],
  ['1110110001110011', '0100111011111110', '1111000001101100', '1011000001101001', '0111110001101000', '1100010000011011', '1000000100001101', '0100100011101111', '1110111110000001', '1011110100000111', '1010001001111110', '1001000001011001', '1001011000101111', '1111011010001100', '0000111110000100', '0101110010100001'],
]
const N = 16, C = 15, G = N * C, Y0 = 52
const panels = RAW.map((rows, k) => {
  const s = rows.map(r => [...r].map(Number))
  const x0 = k === 0 ? 40 : 360
  const edges: string[] = []
  let n = 0
  for (let i = 0; i < N; i++) {
    for (let j = 0; j < N; j++) {
      if (s[i][j] !== s[i][(j + 1) % N]) { // right neighbour (wraps to column 0)
        n++
        const x = x0 + (j + 1) * C, y = Y0 + i * C
        edges.push(`M${x} ${y}v${C}`)
        if (j === N - 1) edges.push(`M${x0} ${y}v${C}`)
      }
      if (s[i][j] !== s[(i + 1) % N][j]) { // lower neighbour (wraps to row 0)
        n++
        const x = x0 + j * C, y = Y0 + (i + 1) * C
        edges.push(`M${x} ${y}h${C}`)
        if (i === N - 1) edges.push(`M${x} ${Y0}h${C}`)
      }
    }
  }
  const cells = s.flatMap((r, i) => r.map((v, j) => (v ? `M${x0 + j * C} ${Y0 + i * C}h${C}v${C}h-${C}Z` : ''))).join('')
  return { x0, cells, edges: edges.join(''), n }
})
console.assert(panels[0].n === 62 && panels[1].n === 222, 'P3Spins: unlike-pair counts changed', panels.map(p => p.n))
const meta = [
  { id: 'A', name: 'Ordered Phase', temp: 'Lower temperature', energy: 'Lower energy' },
  { id: 'B', name: 'Disordered Phase', temp: 'Higher temperature', energy: 'Higher energy' },
]
const gridLines = Array.from({ length: N - 1 }, (_, i) => (i + 1) * C)
// example pairs: A row 2, cols 5–6 (both black, aligned); B row 0, cols 2–3 (black | white, anti-aligned)
const pairBoxes = [{ x: 40 + 5 * C, y: Y0 + 2 * C, t: '−J' }, { x: 360 + 2 * C, y: Y0, t: '+J' }]
</script>

<template>
  <svg viewBox="0 0 640 350" class="p3s">
    <g v-for="(p, k) in panels" :key="k">
      <text :x="p.x0 + G / 2" y="22" text-anchor="middle" class="p3s-ttl">{{ meta[k].id }}<tspan v-if="labels || phaseOnly"> · {{ meta[k].name }}</tspan></text>
      <text v-if="labels" :x="p.x0 + G / 2" y="42" text-anchor="middle" class="p3s-tmp">{{ meta[k].temp }}</text>
      <rect :x="p.x0" :y="Y0" :width="G" :height="G" fill="#fff" />
      <path :d="p.cells" fill="#18252e" />
      <g stroke="#a6b3bb" stroke-width="0.6">
        <line v-for="g in gridLines" :key="`v${g}`" :x1="p.x0 + g" :y1="Y0" :x2="p.x0 + g" :y2="Y0 + G" />
        <line v-for="g in gridLines" :key="`h${g}`" :x1="p.x0" :y1="Y0 + g" :x2="p.x0 + G" :y2="Y0 + g" />
      </g>
      <path v-if="bounds" :d="p.edges" stroke="var(--c-learned)" stroke-width="2.6" stroke-linecap="square" fill="none" />
      <rect :x="p.x0" :y="Y0" :width="G" :height="G" fill="none" stroke="#152c43" stroke-width="1.5" />
      <template v-if="labels">
        <text :x="p.x0 + G / 2" :y="Y0 + G + 24" text-anchor="middle" class="p3s-cnt" :class="{ 'p3s-em': k === 0 }">{{ p.n }} unlike pairs</text>
        <text :x="p.x0 + G / 2" :y="Y0 + G + 44" text-anchor="middle" class="p3s-en" :class="{ 'p3s-em': k === 0 }">{{ meta[k].energy }}</text>
      </template>
    </g>
    <g v-if="pairs">
      <g v-for="b in pairBoxes" :key="b.t">
        <rect :x="b.x - 2" :y="b.y - 2" :width="2 * C + 4" :height="C + 4" fill="none" stroke="var(--c-focus)" stroke-width="3" rx="2" />
        <rect :x="b.x + C - 17" :y="b.y + C + 5" width="34" height="20" rx="3" fill="var(--c-focus)" />
        <text :x="b.x + C" :y="b.y + C + 20" text-anchor="middle" class="p3s-pj">{{ b.t }}</text>
      </g>
    </g>
  </svg>
</template>

<style scoped>
.p3s { width: 100%; height: auto; display: block; font-family: var(--font-sans); }
.p3s-ttl { font-size: 20px; font-weight: 700; fill: var(--navy); }
.p3s-tmp { font-size: 14px; fill: var(--fg-muted); }
.p3s-cnt { font-size: 17px; font-weight: 700; fill: var(--fg); }
.p3s-en { font-size: 15px; fill: var(--fg-muted); }
.p3s-cnt.p3s-em, .p3s-en.p3s-em { fill: var(--c-focus); }
.p3s-pj { font-size: 14px; font-weight: 700; fill: #fff; font-family: "KaTeX_Main", serif; }
</style>
