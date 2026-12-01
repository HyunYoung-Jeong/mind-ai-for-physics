<!-- Inline KaTeX for use inside SVG overlays / components (markdown slides use $…$ directly). -->
<script setup lang="ts">
import { computed } from 'vue'
import katex from 'katex'

const props = defineProps<{ e: string, display?: boolean }>()
const html = computed(() => katex.renderToString(props.e, {
  displayMode: !!props.display,
  throwOnError: false,
  strict: false,
  trust: (ctx: { command: string }) => ctx.command === '\\htmlClass',
}))
</script>

<template>
  <span v-html="html" />
</template>
