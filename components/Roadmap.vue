<!--
  Seminar roadmap in the series style (week list from the Week 9 deck, p.2) + today's route boxes (W7/9).
  route: part labels for today's talk; active: index of the highlighted part (-1 = none).
-->
<script setup lang="ts">
withDefaults(defineProps<{ route?: string[], active?: number }>(), { route: () => [], active: -1 })

const rows = [
  [['W1', 'Device'], ['W2', 'Turing'], ['W3', 'CPU'], ['W5', 'Memory(pt1.)'], ['W6', 'Algorithms']],
  [['W7', 'QC(pt1.)'], ['W8', 'Information theory &\nOptical computing'], ['W9', 'QC(pt2.)'], ['W10', 'Memory(pt2.)'], ['W11', 'AI & Physics?']],
]
const NOW = 'W11'
</script>

<template>
  <div class="rm">
    <div v-for="(row, r) in rows" :key="r" class="row" :class="`r${r}`">
      <div class="line" />
      <div v-for="[w, name] in row" :key="w" class="stop" :class="{ now: w === NOW }">
        <i class="dot" />
        <div class="w">{{ w }}</div>
        <div class="n">{{ name }}</div>
      </div>
    </div>

    <div v-if="route.length" class="route">
      <div class="route-lbl">AI &amp; Physics: today's route</div>
      <div class="boxes">
        <template v-for="(p, i) in route" :key="p">
          <div class="box" :class="{ on: i === active }">{{ p }}</div>
          <span v-if="i < route.length - 1" class="arr">→</span>
        </template>
      </div>
    </div>
  </div>
</template>

<style scoped>
.rm { display: flex; flex-direction: column; gap: 20px; padding: 6px 30px 0; }
.row { position: relative; display: grid; grid-template-columns: repeat(5, 1fr); }
.row.r1 { margin-left: 50px; }
.line { position: absolute; left: 10%; right: 10%; top: 7px; height: 2px; background: var(--rule); }
.stop { position: relative; text-align: center; font-size: 13px; color: var(--fg-muted); line-height: 1.3; white-space: pre-line; }
.dot { display: block; width: 14px; height: 14px; border-radius: 50%; margin: 0 auto 6px; background: #8e9bb0; border: 1.5px solid #526071; }
.now .dot { background: var(--c-focus); border-color: var(--c-focus); }
.now { color: var(--c-focus); font-weight: 700; }
.route { margin-top: 6px; }
.route-lbl { font-size: 13px; color: var(--blue); margin-bottom: 8px; }
.boxes { display: flex; align-items: center; gap: 6px; }
.box { flex: 1; min-height: 46px; display: grid; place-items: center; text-align: center; font-size: 12.5px; line-height: 1.25; color: var(--navy); border: 1.5px solid var(--key-line); border-radius: 3px; padding: 4px 6px; }
.box.on { background: #fbe3d3; border-color: #f0a46e; }
.arr { color: var(--fg-muted); font-size: 13px; }
</style>
