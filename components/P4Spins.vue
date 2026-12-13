<!-- Slide 78. Ordered 16 × 16 spin configuration A of slide 59 (cells copied from docs/images/part3-spins-illustration.svg). -->
<script setup lang="ts">
withDefaults(defineProps<{ cell?: number }>(), { cell: 13 })
const A = ['0101111111111111', '1111011111111111', '1111111111111111', '1111111111111111', '1111111110110111', '1111111111100011', '1111101111110110', '1110111111111111',
  '1111111111110111', '1111011111111111', '1110001110111111', '1110001111111111', '1110001111111111', '1111111111111111', '1111111111111111', '1111111111111111']
</script>

<template>
  <svg :viewBox="`0 0 ${16 * cell} ${16 * cell}`" :width="16 * cell" :height="16 * cell" class="sp">
    <template v-for="(row, r) in A" :key="r">
      <rect v-for="(s, c) in row" v-show="s === '1'" :key="c" :x="c * cell" :y="r * cell" :width="cell" :height="cell" fill="#18252e" />
    </template>
    <rect x="0" y="0" :width="16 * cell" :height="16 * cell" fill="none" stroke="#152c43" stroke-width="1.5" />
  </svg>
</template>

<style scoped>
.sp { display: block; background: #fff; }
</style>
