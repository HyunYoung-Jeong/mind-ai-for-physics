<!--
  Slide 44 · autoregressive rollout. Frame k sits in slot k − s (s = window start): slots 0–2 = input window,
  slot 3 = model output. step 0 → s = 0, step 1 → s = 1, step 2 → s = 3, played as two moves (s = 2, then 3)
  when stepping forward from 1; jumps straight to the final state otherwise and in print mode.
  Frames: procedural cylinder wake (DynField kind="wake"), fixed view and colour range.
-->
<script setup lang="ts">
import { onBeforeUnmount, ref, watch } from 'vue'
import { useNav } from '@slidev/client'

const props = defineProps<{ step: number }>()
const { isPrintMode } = useNav()
const target = (k: number) => [0, 1, 3][Math.max(0, Math.min(2, k))]
const s = ref(target(props.step))
let timer: ReturnType<typeof setTimeout> | undefined
watch(() => props.step, (n, o) => {
  clearTimeout(timer)
  if (n === 2 && o === 1 && !isPrintMode.value) {
    s.value = 2
    timer = setTimeout(() => { s.value = 3 }, 1400)
  }
  else s.value = target(n)
})
onBeforeUnmount(() => clearTimeout(timer))

const FW = 150, FH = 89, G = 14, OX = 668
const slotX = (q: number) => (q >= 3 ? OX : q * (FW + G))
const frames = [0, 1, 2, 3, 4, 5, 6]
const q = (k: number) => k - s.value
const vis = (k: number) => q(k) >= 0 && q(k) <= 3
const lbl = (k: number) => (k <= 2 ? `u_{${k}}` : `\\hat u_{${k}}`)
</script>

<template>
  <div class="dr">
    <div class="legend"><span class="sw obs" />Observed<span class="sw pred" />Predicted</div>
    <div class="win-lbl" :style="{ width: `${3 * FW + 2 * G}px` }"><span>Input window</span></div>
    <div class="stage">
      <div v-for="k in frames" :key="k" class="fr" :class="[k <= 2 ? 'obs' : 'pred', { gone: !vis(k), out: q(k) === 3 }]"
           :style="{ transform: `translateX(${slotX(Math.max(q(k), -1))}px)` }">
        <DynField kind="wake" :t="k * 0.6" :w="FW - 5" :h="FH - 5" />
        <div class="cap" :class="k <= 2 ? 'c-field' : 'c-learned'"><Tex :e="lbl(k)" /></div>
      </div>
      <svg class="mdl" :width="OX - (3 * FW + 2 * G)" :height="FH" :style="{ left: `${3 * FW + 2 * G}px` }">
        <defs><marker id="dr-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="#555" /></marker></defs>
        <line x1="6" :y1="FH / 2" x2="40" :y2="FH / 2" stroke="#555" stroke-width="1.8" marker-end="url(#dr-a)" />
        <rect x="44" y="12" width="102" :height="FH - 24" rx="6" fill="#f9eef6" stroke="var(--c-learned)" stroke-width="2" />
        <text x="95" :y="FH / 2 - 6" text-anchor="middle" class="mtx">Model</text>
        <line x1="150" :y1="FH / 2" x2="184" :y2="FH / 2" stroke="#555" stroke-width="1.8" marker-end="url(#dr-a)" />
      </svg>
      <div class="gth" :style="{ left: `${3 * FW + 2 * G + 44}px`, top: `${FH / 2 + 2}px` }"><Tex e="\mathcal G_\theta" /></div>
    </div>
    <div class="final fade" :class="{ off: s !== 3 }">
      <Tex display e="\hat u_{n+1}=\htmlClass{tc-learned}{\mathcal G_\theta}(\hat u_{n-k+1},\ldots,\hat u_n)" />
      <div class="key">Small one-step errors can accumulate over a rollout.</div>
    </div>
  </div>
</template>

<style scoped>
.dr { position: relative; width: 818px; margin: 0 auto; }
.legend { display: flex; justify-content: flex-end; align-items: center; gap: 6px; font-size: 14px; color: var(--fg-muted); margin-bottom: 4px; }
.sw { display: inline-block; width: 26px; height: 14px; border-radius: 2px; margin-left: 12px; }
.sw.obs { border: 2.5px solid var(--c-field); }
.sw.pred { border: 2.5px dashed var(--c-learned); }
.win-lbl { height: 26px; border: 2px solid var(--c-focus); border-bottom: none; border-radius: 6px 6px 0 0; margin-bottom: 6px; position: relative; top: 8px; }
.win-lbl span { position: absolute; top: -12px; left: 50%; transform: translateX(-50%); background: #fff; padding: 0 8px; font-size: 15px; font-weight: 700; color: var(--c-focus); white-space: nowrap; }
.stage { position: relative; height: 128px; }
.fr { position: absolute; top: 0; left: 0; width: 150px; transition: transform var(--t-slow) var(--ease), opacity var(--t-fast) var(--ease); }
.fr > .dynf { border-radius: 3px; }
.fr.obs > :first-child, .fr.pred > :first-child { box-sizing: content-box; }
.fr.obs > :first-child { border: 2.5px solid var(--c-field); }
.fr.pred > :first-child { border: 2.5px dashed var(--c-learned); }
.fr.gone { opacity: 0; }
.fr.out:not(.gone) { transition: transform var(--t-slow) var(--ease), opacity var(--t-fast) var(--ease) 0.6s; }
.cap { text-align: center; font-size: 19px; margin-top: 3px; }
.mdl { position: absolute; top: 0; overflow: visible; }
.mtx { font-size: 15px; font-weight: 700; fill: var(--c-learned); }
.gth { position: absolute; width: 102px; text-align: center; font-size: 20px; color: var(--c-learned); }
.final { margin-top: 18px; text-align: center; font-size: 1.1em; }
.final .key { display: inline-block; text-align: left; font-size: 18px; margin-top: 4px; }
</style>
