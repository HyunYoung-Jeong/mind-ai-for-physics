<!--
  S17 · "Which frames did the model actually see?"  (slide frontmatter: clicks: 6)
  0 two true frames + two empty slots      1 training target Δu = u_{n+1} − u_n
  2 first prediction û_{n+1} = u_n + Δû     3 window slides (oldest frame drops)
  4 question frame (slot 2 = "?")          5 second prediction û_{n+2}
  6 two evaluation lanes: rollout (RTI tank, next) vs true-input (feature probes, not shown today)
  History length k = 2 matches the RTI-transfer setup (Walrus default τ = 6 in 2D).
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'
import type { Slot } from './FrameStrip.vue'

const { $clicks } = useSlideContext()
const s = computed(() => $clicks.value)

const slots = computed<Slot[]>(() => {
  const st = s.value
  const out: Slot[] = [
    { key: 'a', pos: 0, kind: 'true', t: 3, label: 'u_{n-1}', dim: st >= 3 },
    { key: 'b', pos: 1, kind: 'true', t: 4, label: 'u_{n}' },
  ]
  if (st === 0) out.push({ key: 'c', pos: 2, kind: 'empty', label: '' })
  else if (st === 1) out.push({ key: 'c', pos: 2, kind: 'target', t: 5, label: 'u_{n+1}\\ \\text{(target)}' })
  else out.push({ key: 'c', pos: 2, kind: 'pred', t: 5, label: '\\hat u_{n+1}' })
  if (st < 4) out.push({ key: 'd', pos: 3, kind: 'empty', label: '' })
  else out.push({ key: 'd', pos: 3, kind: st === 4 ? 'ask' : 'pred', t: 6, label: '\\hat u_{n+2}' })
  return out
})
const win = computed<[number, number]>(() => (s.value >= 3 ? [1, 2] : [0, 1]))
const delta = computed(() => (s.value === 2 ? 2 : s.value >= 5 ? 3 : null))

const EQ = [
  String.raw`U_n=(\htmlClass{tc-field}{u_{n-1}},\,\htmlClass{tc-field}{u_n})\qquad k=2\ \text{whole-field snapshots}`,
  String.raw`\text{train on simulations:}\quad \Delta u_{n+1}=\htmlClass{tc-field}{u_{n+1}}-\htmlClass{tc-field}{u_n}\quad(\text{per-field normalized }L_1)`,
  String.raw`\htmlClass{tc-learned}{\widehat{\Delta u}_{n+1}}=\htmlClass{tc-learned}{M_\theta}(U_n),\qquad \htmlClass{tc-learned}{\hat u_{n+1}}=\htmlClass{tc-field}{u_n}+\htmlClass{tc-learned}{\widehat{\Delta u}_{n+1}}`,
  String.raw`U_{n+1}=(\htmlClass{tc-field}{u_n},\,\htmlClass{tc-learned}{\hat u_{n+1}})\qquad\text{drop the oldest, append the prediction}`,
  String.raw`\htmlClass{tc-learned}{\hat u_{n+2}}=\htmlClass{tc-learned}{\hat u_{n+1}}+\htmlClass{tc-learned}{M_\theta}(\htmlClass{tc-field}{u_n},\htmlClass{tc-learned}{\hat u_{n+1}})`,
]
const eq = computed(() => EQ[s.value === 4 ? 3 : Math.min(s.value, 4)])
</script>

<template>
  <div class="wr">
    <FrameStrip :slots="slots" :window="win" :delta="delta" />

    <div class="eq" :class="{ 'is-context': s === 4 || s >= 6 }"><Tex :e="eq" display /></div>

    <div v-if="s === 4" class="qframe">
      Filling the second slot — did the model see the true <Tex e="u_{n+1}" />?
    </div>

    <div v-if="s >= 6" class="lanes">
      <div class="lane">
        <div class="name">rollout <span class="muted">· tank experiment (next)</span></div>
        <div class="cells">
          <i v-for="j in 2" :key="`t${j}`" class="cell tr" /><i v-for="j in 7" :key="`p${j}`" class="cell pr" />
        </div>
        <div class="note muted">2 observed frames, then its own outputs fed back</div>
      </div>
      <div class="lane">
        <div class="name">true inputs <span class="muted">· feature probes (not shown today)</span></div>
        <div class="cells">
          <span v-for="j in 2" :key="j" class="grp"><span class="st muted">{{ j === 1 ? 'step n' : 'step n+1' }}</span><span class="row"><i v-for="m in 6" :key="m" class="cell tr" /><i class="cell pr" /></span></span>
        </div>
        <div class="note muted">every step: 6 true past frames → one prediction</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.wr { display: flex; flex-direction: column; align-items: center; gap: 6px; padding-top: 34px; }
.eq { min-height: 64px; font-size: 20px; transition: opacity var(--t-fast); }
.lanes { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; width: 860px; }
.lane .name { font-size: 17px; }
.cells { display: flex; gap: 5px; margin: 6px 0 4px; align-items: flex-end; min-height: 36px; }
.cell { width: 22px; height: 15px; border-radius: 2px; display: inline-block; }
.cell.tr { border: 2px solid var(--c-field); background: color-mix(in srgb, var(--c-field) 30%, transparent); }
.cell.pr { border: 2px dashed var(--c-learned); }
.grp { display: flex; flex-direction: column; gap: 2px; margin-right: 14px; }
.grp .row { display: flex; gap: 5px; }
.grp .st { font-size: 12px; }
.note { font-size: 14px; }
</style>
