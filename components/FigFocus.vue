<!--
  A paper figure with click-driven focus boxes: the active boxes stay bright, the rest of the figure dims.
  boxes: [{ x, y, w, h, at, label?, below? }] in PERCENT of the image; `at` = click step(s) where the box is active.
  covers: [{ x, y, w, h, until }] hide a region (answer first, reveal later) while the click step < until.
  The figure itself is never edited; boxes only direct attention (design-system: dim beside, never redraw data).
-->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

interface Box { x: number, y: number, w: number, h: number, at: number | number[], label?: string, below?: boolean }
interface Cover { x: number, y: number, w: number, h: number, until: number }
const props = defineProps<{ src: string, alt: string, boxes?: Box[], covers?: Cover[], step?: number, aspect: number }>()
const { $clicks } = useSlideContext()
const s = computed(() => props.step ?? $clicks.value)
const active = computed(() => (props.boxes ?? []).filter(b => [b.at].flat().includes(s.value)))
// public/ paths in a prop skip Vite's base rewrite, so prefix BASE_URL (/mind-ai-for-physics/ on Pages)
const url = computed(() => props.src.startsWith('/') ? import.meta.env.BASE_URL + props.src.slice(1) : props.src)
const uid = Math.random().toString(36).slice(2, 8)
</script>

<template>
  <div class="ff" :style="{ aspectRatio: String(aspect) }">
    <img :src="url" :alt="alt">
    <svg class="ov" viewBox="0 0 100 100" preserveAspectRatio="none">
      <defs>
        <mask :id="`m${uid}`">
          <rect x="0" y="0" width="100" height="100" fill="#fff" />
          <rect v-for="(b, i) in active" :key="i" :x="b.x" :y="b.y" :width="b.w" :height="b.h" fill="#000" />
        </mask>
      </defs>
      <rect v-if="active.length" x="0" y="0" width="100" height="100" fill="#fff" fill-opacity="0.72" :mask="`url(#m${uid})`" />
      <rect v-for="(c, i) in (covers ?? []).filter(c => s < c.until)" :key="`c${i}`" :x="c.x" :y="c.y" :width="c.w" :height="c.h" fill="#eef0f3" />
      <rect v-for="(b, i) in active" :key="`s${i}`" :x="b.x" :y="b.y" :width="b.w" :height="b.h" fill="none"
            stroke="var(--c-focus)" stroke-width="2.5" vector-effect="non-scaling-stroke" rx="0.6" />
    </svg>
    <div v-for="(b, i) in active.filter(b => b.label)" :key="`l${i}`" class="lab"
         :style="{ ...(b.x + b.w / 2 > 55 ? { right: `${100 - b.x - b.w}%` } : { left: `${b.x}%` }), top: b.below ? `calc(${b.y + b.h}% + 3px)` : `calc(${b.y}% - 22px)` }">{{ b.label }}</div>
  </div>
</template>

<style scoped>
.ff { position: relative; width: 100%; }
.ff img { position: absolute; inset: 0; width: 100%; height: 100%; display: block; }
.ov { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.lab { position: absolute; font-size: 12.5px; font-weight: 700; color: #fff; background: var(--c-focus); padding: 1px 6px; border-radius: 3px; white-space: nowrap; }
</style>
