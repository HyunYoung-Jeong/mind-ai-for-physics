<!--
  A video whose playback follows the click step: play=false → paused on the first frame; play=true → plays (loops).
  Print/export renders the poster frame. Paused again when the slide is left.
-->
<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import { onSlideLeave, useNav } from '@slidev/client'

const props = defineProps<{ src: string, poster: string, play: boolean }>()
const { isPrintMode } = useNav()
const v = ref<HTMLVideoElement | null>(null)
const base = import.meta.env.BASE_URL
const url = (p: string) => (p.startsWith('/') ? base + p.slice(1) : p)
const sync = () => {
  if (!v.value) return
  if (props.play && !isPrintMode.value) v.value.play().catch(() => {})
  else { v.value.pause(); v.value.currentTime = 0 }
}
watch(() => props.play, sync)
onMounted(sync)
onSlideLeave(() => { v.value?.pause() })
</script>

<template>
  <video ref="v" :src="url(src)" :poster="url(poster)" muted loop playsinline preload="auto" />
</template>
