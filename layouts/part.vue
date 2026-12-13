<!-- Part divider (slides 38, 55, 66): centered part title, subtitle question, one-line flow of the part.
     Content goes in the default slot using .pt-title / .pt-q / .pt-flow (styles/index.css). -->
<script setup lang="ts">
import { useSlideContext } from '@slidev/client'

const { $page } = useSlideContext()
</script>

<template>
  <div class="slidev-layout part">
    <div class="pt-body"><slot /></div>
    <div class="pg">{{ String($page).padStart(2, '0') }}</div>
  </div>
</template>

<style scoped>
.part { position: relative; padding: 0 60px; border-top: 10px solid var(--navy-band); }
.pt-body { height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; gap: 0; }
</style>
