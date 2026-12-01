<!-- W1/5 content slide: small blue section label, bold title with hairline rule (from h1 CSS), page number. -->
<script setup lang="ts">
import { useSlideContext } from '@slidev/client'

defineProps<{ section?: string }>()
const { $page } = useSlideContext()
</script>

<template>
  <div class="slidev-layout default">
    <div v-if="section" class="sec-label">{{ section }}</div>
    <slot />
    <div class="pg">{{ String($page).padStart(2, '0') }}</div>
  </div>
</template>
