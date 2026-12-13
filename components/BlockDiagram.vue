<!--
  S12 · one block of each architecture, redrawn (schematic):
    kind="res"  residual building block after He et al. 2016, Fig. 2: x → weight → ReLU → weight → (+ x) → ReLU
    kind="ode"  Neural ODE block after Chen et al. 2018: h(t) → f_θ(h, t) → dh/dt → ODE solver → h(t₁);
                the solver calls the same f_θ at every time it needs.
-->
<script setup lang="ts">
const p = defineProps<{ kind: 'res' | 'ode', hl?: string[], simplified?: boolean, width?: number }>()
// hl: parts to emphasize ('res' residual branch, 'id' identity shortcut, 'sum' addition, 'relu' output ReLU);
// when hl is non-empty the other parts are dimmed. Without hl the block looks as before.
const on = (k: string) => !!p.hl?.includes(k)
const op = (k: string) => (!p.hl || p.hl.length === 0 || on(k) ? 1 : 0.3)
</script>

<template>
  <svg v-if="kind === 'res'" viewBox="-40 0 290 255" :width="width ?? 280" :height="(width ?? 280) * 255 / 290">
    <defs>
      <marker id="bd-a" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto"><path d="M0,0L10,5L0,10z" fill="#555" /></marker>
      <marker id="bd-a2" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-field)" /></marker>
      <marker id="bd-a3" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-learned)" /></marker>
    </defs>
    <text x="100" y="16" text-anchor="middle" class="v">x <tspan class="m">= h<tspan class="sub" dy="4">k</tspan></tspan></text>
    <!-- residual branch: weight → ReLU → weight -->
    <g class="part" :style="{ opacity: op('res') }">
      <line x1="100" y1="22" x2="100" y2="48" :class="on('res') ? 'ln-l' : 'ln'" :marker-end="on('res') ? 'url(#bd-a3)' : 'url(#bd-a)'" />
      <rect x="45" y="50" width="110" height="30" rx="4" class="bx l" :class="{ hot: on('res') }" /><text x="100" y="70" text-anchor="middle" class="b">weight layer</text>
      <line x1="100" y1="80" x2="100" y2="104" :class="on('res') ? 'ln-l' : 'ln'" :marker-end="on('res') ? 'url(#bd-a3)' : 'url(#bd-a)'" />
      <text x="112" y="97" class="s">ReLU</text>
      <rect x="45" y="106" width="110" height="30" rx="4" class="bx l" :class="{ hot: on('res') }" /><text x="100" y="126" text-anchor="middle" class="b">weight layer</text>
      <line x1="100" y1="136" x2="100" y2="168" :class="on('res') ? 'ln-l' : 'ln'" :marker-end="on('res') ? 'url(#bd-a3)' : 'url(#bd-a)'" />
      <path d="M38,50 C28,50 32,93 22,93 C32,93 28,136 38,136" fill="none" stroke="var(--c-learned)" stroke-width="1.6" />
      <text x="16" y="88" text-anchor="end" class="f">F(x)</text>
      <text x="16" y="106" text-anchor="end" class="m">= F<tspan class="sub" dy="4">θ</tspan><tspan class="sub2" dy="3">k</tspan></text>
    </g>
    <!-- identity shortcut -->
    <g class="part" :style="{ opacity: op('id') }">
      <path d="M100,30 H200 V182 H114" fill="none" stroke="var(--c-field)" :stroke-width="on('id') ? 3.4 : 2" marker-end="url(#bd-a2)" />
      <text x="206" y="100" class="id">x</text><text x="206" y="116" class="s">identity</text>
    </g>
    <g class="part" :style="{ opacity: op('sum') }">
      <circle cx="100" cy="182" r="12" fill="#fff" :stroke="on('sum') ? 'var(--c-focus)' : '#555'" :stroke-width="on('sum') ? 2.6 : 1.5" /><text x="100" y="187" text-anchor="middle" class="b">+</text>
    </g>
    <!-- output ReLU (dimmed when the update is simplified) -->
    <g class="part" :style="{ opacity: simplified ? 0.22 : op('relu') }">
      <line x1="100" y1="194" x2="100" y2="226" class="ln" marker-end="url(#bd-a)" />
      <text x="112" y="214" class="s" :class="{ hotT: on('relu') }">ReLU</text>
    </g>
    <text v-if="simplified" x="150" y="214" class="simp">Simplified</text>
    <text x="100" y="244" text-anchor="middle" class="v">F(x) + x <tspan class="m">= h<tspan class="sub" dy="4">k+1</tspan></tspan></text>
  </svg>

  <svg v-else viewBox="0 0 330 255" width="300" height="232">
    <defs><marker id="bo-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="#555" /></marker></defs>
    <text x="110" y="16" text-anchor="middle" class="v">h(t)</text>
    <line x1="110" y1="22" x2="110" y2="48" class="ln" marker-end="url(#bo-a)" />
    <rect x="25" y="50" width="170" height="44" rx="4" class="bx l" />
    <text x="110" y="69" text-anchor="middle" class="b">f<tspan class="sub" dy="3">θ</tspan><tspan dy="-3">(h, t)</tspan></text>
    <text x="110" y="86" text-anchor="middle" class="s">one net, same θ for all t</text>
    <line x1="110" y1="94" x2="110" y2="124" class="ln" marker-end="url(#bo-a)" />
    <text x="122" y="114" class="f">dh/dt</text>
    <rect x="25" y="126" width="170" height="44" rx="4" class="bx p" />
    <text x="110" y="145" text-anchor="middle" class="b">ODE solver</text>
    <text x="110" y="162" text-anchor="middle" class="s">h(t<tspan class="sub" dy="3">1</tspan><tspan dy="-3">) = h(t</tspan><tspan class="sub" dy="3">0</tspan><tspan dy="-3">) + ∫ f</tspan><tspan class="sub" dy="3">θ</tspan><tspan dy="-3"> dt</tspan></text>
    <!-- solver queries f at many times -->
    <path d="M195,148 H232 V72 H199" fill="none" stroke="var(--c-physics)" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#bo-a2)" />
    <defs><marker id="bo-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-physics)" /></marker></defs>
    <text x="238" y="94" class="s" style="fill: var(--c-physics)">evaluates f<tspan class="sub" dy="3">θ</tspan></text>
    <text x="238" y="111" class="s" style="fill: var(--c-physics)">at every t</text>
    <text x="238" y="128" class="s" style="fill: var(--c-physics)">it needs</text>
    <line x1="110" y1="170" x2="110" y2="200" class="ln" marker-end="url(#bo-a)" />
    <text x="110" y="218" text-anchor="middle" class="v">h(t<tspan class="sub" dy="3">1</tspan><tspan dy="-3">)</tspan></text>
    <text x="110" y="244" text-anchor="middle" class="s">depth → integration time t<tspan class="sub" dy="3">0</tspan><tspan dy="-3"> … t</tspan><tspan class="sub" dy="3">1</tspan></text>
  </svg>
</template>

<style scoped>
.sub { font-size: 11px; }
.sub2 { font-size: 8.5px; }
.ln { stroke: #555; stroke-width: 1.5; }
.ln-l { stroke: var(--c-learned); stroke-width: 2.6; }
.bx.l.hot { stroke-width: 3; }
.hotT { fill: var(--c-focus); font-weight: 700; }
.simp { font-size: 12px; font-weight: 700; fill: var(--c-focus); }
.part { transition: opacity var(--t-fast); }
.bx { fill: #fff; stroke-width: 1.8; }
.bx.l { stroke: var(--c-learned); fill: #f9eef6; }
.bx.p { stroke: var(--c-physics); fill: #eef6ee; }
.b { font-size: 13px; fill: var(--fg); font-weight: 600; }
.v { font-size: 15px; fill: var(--fg); font-weight: 700; font-style: italic; }
.m { font-size: 14px; fill: var(--fg); font-weight: 400; font-style: normal; }
.s { font-size: 13px; fill: var(--fg-muted); }
.f { font-size: 13px; fill: var(--c-learned); font-weight: 700; font-style: italic; }
.id { font-size: 14px; fill: var(--c-field); font-weight: 700; font-style: italic; }
</style>
