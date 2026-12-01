<!-- Source band (W1/5 "Sources …" line) + evidence badge. badge: schematic | paper figure | computed | analogy | thought experiment -->
<script setup lang="ts">
defineProps<{ badge?: string | string[] }>()
</script>

<template>
  <div class="src-band">
    <span v-for="b in [badge ?? []].flat()" :key="b" class="badge">{{ b }}</span>
    <span class="lead">Sources</span>
    <span><slot /></span>
  </div>
</template>
