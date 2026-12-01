<!-- W7/9 section divider: full-width colored title band (navy | green | brown), content below. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

const props = withDefaults(defineProps<{ heading?: string, band?: 'navy' | 'green' | 'brown' }>(), { band: 'navy' })
const { $page } = useSlideContext()
const color = computed(() => `var(--${props.band}-band)`)
</script>

<template>
  <div class="slidev-layout mind-section">
    <div class="band" :style="{ background: color }">{{ heading }}</div>
    <div class="body"><slot /></div>
    <div class="pg">{{ String($page).padStart(2, '0') }}</div>
  </div>
</template>

<style scoped>
.mind-section { padding: 0; position: relative; }
.band { height: 66px; display: flex; align-items: center; padding: 0 36px; color: #fff; font-size: 30px; font-weight: 400; letter-spacing: -0.005em; }
.body { padding: 26px 40px; }
</style>
