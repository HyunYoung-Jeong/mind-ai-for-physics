<!-- W1/5 cover: navy field, small series label, two-line title (default slot), presenter block. -->
<script setup lang="ts">
defineProps<{ week?: string | number, speaker?: string, affiliation?: string }>()
</script>

<template>
  <div class="slidev-layout mind-cover">
    <div class="series">MIND SEMINAR · WEEK {{ week }}</div>
    <div class="title"><slot /></div>
    <div class="who">
      <div>Presenter: {{ speaker }}</div>
      <div v-if="affiliation">{{ affiliation }}</div>
    </div>
  </div>
</template>

<style scoped>
.mind-cover { background: var(--navy); color: #fff; padding: 44px 52px; position: relative; }
.series { font-size: 10px; font-weight: 600; color: #9fb7d9; letter-spacing: .02em; }
.title { margin-top: 112px; }
.title :deep(h1) { font-size: 38px; font-weight: 700; color: #fff; border: none; margin: 0; padding: 0; line-height: 1.2; }
.title :deep(p) { font-size: 25px; font-weight: 700; margin: 6px 0 0; color: #fff; opacity: 1; }
.title :deep(.hl) { color: var(--cover-yellow); }
.who { position: absolute; left: 52px; bottom: 58px; font-size: 14px; font-weight: 600; line-height: 1.45; }
</style>
