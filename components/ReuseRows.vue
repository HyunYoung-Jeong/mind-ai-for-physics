<!--
  S1d · three problems, one blob. Left: the same initial distribution + each problem's conditions.
  Right: the field at the same time t, computed EXACTLY for that problem (heat: diffusion; holes: + recombination;
  dye: + flow). Middle: step 0 three separately trained models; step 1 one shared model (a question, not a result).
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import { CMAPS, field, renderField } from '../utils/fields'

const props = defineProps<{ step?: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)

const D = 0.02, S0 = 0.13, T = 0.8, X0: [number, number] = [-0.3, 0]
const ROWS = [
  { key: 'heat', name: 'heat', cond: 'α, plate edges', p: { D, s0: S0, x0: X0, t: T } },
  { key: 'holes', name: 'holes', cond: 'D<sub>p</sub>, lifetime τ<sub>p</sub>', p: { D, s0: S0, x0: X0, t: T, lambda: 0.8 } },
  { key: 'dye', name: 'dye', cond: 'D<sub>c</sub>, flow v →', p: { D, s0: S0, x0: X0, t: T, v: [0.5, 0] as [number, number] } },
]
const XC = ((X0[0] + 1) / 2) * 96 // initial center in thumbnail px
const init = ROWS.map(r => renderField(field({ D, s0: S0, x0: X0, t: 0 }), CMAPS[r.key], 1, 96))
const out = ROWS.map(r => renderField(field(r.p), CMAPS[r.key], 0.5, 96)) // brighter range so faint fields stay visible
</script>

<template>
  <div class="rr">
    <div class="hd"><span>initial field + conditions</span><span /><span>model</span><span /><span>field at the same time t</span></div>
    <div class="grid5">
      <template v-for="(r, k) in ROWS" :key="r.key">
        <div class="cin" :style="{ gridRow: k + 1 }">
          <img :src="init[k]" alt=""><div><b>{{ r.name }}</b><div class="cond" v-html="r.cond" /></div>
        </div>
        <div class="ar" :style="{ gridRow: k + 1 }">→</div>
        <div v-if="s < 1" class="mdl" :style="{ gridRow: k + 1 }">model {{ k + 1 }}<span>trained on {{ r.name }} only</span></div>
        <div class="ar" :style="{ gridRow: k + 1, gridColumn: 4 }">→</div>
        <div class="cout" :style="{ gridRow: k + 1, gridColumn: 5 }"><img :src="out[k]" alt="">
          <!-- initial-center cross (same mark as 1b): drifted vs. in place -->
          <svg viewBox="0 0 96 96" class="x0"><path :d="`M${XC - 8},48h5m6,0h5M${XC},40v5m0,6v5`" stroke="#888" stroke-width="1.4" fill="none" /></svg></div>
      </template>
      <div v-if="s >= 1" class="shared">one shared model<span class="q">Shared mathematical structures?</span></div>
    </div>
  </div>
</template>

<style scoped>
.rr { display: flex; flex-direction: column; gap: 4px; }
.hd, .grid5 { display: grid; grid-template-columns: 230px 40px 190px 40px 1fr; align-items: center; }
.hd { font-size: 13px; color: var(--fg-muted); }
.grid5 { grid-template-rows: repeat(3, 94px); }
.cin { grid-column: 1; display: flex; align-items: center; gap: 10px; font-size: 14px; }
.cin img, .cout img { width: 88px; height: 88px; border: 1px solid var(--rule); display: block; }
.cond { font-size: 12.5px; color: var(--fg-muted); }
.ar { grid-column: 2; text-align: center; color: var(--fg-muted); font-size: 22px; }
.mdl { grid-column: 3; border: 1.5px solid var(--c-learned); border-radius: 6px; padding: 8px 10px; color: var(--c-learned); font-weight: 700; font-size: 14px; display: flex; flex-direction: column; }
.mdl span { font-weight: 400; font-size: 11.5px; color: var(--fg-muted); }
.shared { grid-column: 3; grid-row: 1 / 4; align-self: stretch; margin: 6px 0; border: 2px solid var(--c-learned); background: #f9eef6; border-radius: 8px; display: flex; flex-direction: column; justify-content: center; align-items: center; color: var(--c-learned); font-weight: 700; font-size: 15px; text-align: center; padding: 10px; }
.shared .q { margin-top: 8px; font-size: 14px; color: var(--c-focus); }
.cout { grid-column: 5; position: relative; width: 90px; }
.x0 { position: absolute; left: 1px; top: 1px; width: 88px; height: 88px; }
</style>
