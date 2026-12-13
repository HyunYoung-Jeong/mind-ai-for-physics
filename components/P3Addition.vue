<!--
  S63 · A three-digit column addition (a + b = sum) with the tens digit of the answer blanked until `ans`.
  tens: highlight the tens-digit inputs · ones: highlight the ones column with its partial sum · carry: magenta carry digit.
-->
<script setup lang="ts">
const props = defineProps<{ a: string, b: string, sum: string, ans?: boolean, tens?: boolean, ones?: boolean, carry?: boolean }>()
const onesSum = Number(props.a[2]) + Number(props.b[2])
</script>

<template>
  <div class="p3a">
    <div class="p3a-g">
      <span /><span /><span class="p3a-cy" :class="{ off: !carry }">1</span><span /><span />
      <span /><span>{{ a[0] }}</span><span :class="{ 'p3a-hl': tens }">{{ a[1] }}</span><span :class="{ 'p3a-ho': ones }">{{ a[2] }}</span><span />
      <span>+</span><span>{{ b[0] }}</span><span :class="{ 'p3a-hl': tens }">{{ b[1] }}</span><span :class="{ 'p3a-ho': ones }">{{ b[2] }}</span>
      <span class="p3a-note" :class="{ off: !ones }">{{ a[2] }} + {{ b[2] }} = <b class="p3a-cm">{{ String(onesSum)[0] }}</b>{{ String(onesSum)[1] }}</span>
      <span class="p3a-rule" /><span />
      <span /><span>{{ sum[0] }}</span><span class="p3a-blank"><i :class="{ off: !ans }">{{ sum[1] }}</i></span><span>{{ sum[2] }}</span><span />
    </div>
  </div>
</template>

<style scoped>
.p3a { display: inline-block; font-family: "KaTeX_Main", serif; }
.p3a-g { display: grid; grid-template-columns: repeat(4, 1.05em) auto; align-items: center; justify-items: center; line-height: 1.25; }
.p3a-g > span { min-height: 1.25em; }
.p3a-rule { grid-column: 1 / 5; justify-self: stretch; border-top: 2px solid var(--fg); min-height: 0 !important; height: 0; margin: 2px 0 4px; }
.p3a-cy { color: var(--c-learned); font-weight: 700; font-size: 0.7em; transition: opacity var(--t-fast); }
.p3a-hl { color: var(--c-focus); font-weight: 700; }
.p3a-ho { outline: 2px solid var(--c-focus); outline-offset: -1px; border-radius: 3px; width: 100%; text-align: center; }
.p3a-blank { border: 2px solid var(--fg-muted); border-radius: 3px; width: 0.85em; height: 1.1em; display: flex; align-items: center; justify-content: center; }
.p3a-blank i { font-style: normal; color: var(--c-focus); font-weight: 700; transition: opacity var(--t-fast); }
.p3a-note { font-size: 0.55em; color: var(--c-focus); white-space: nowrap; margin-left: 0.5em; justify-self: start; font-family: var(--font-sans); font-weight: 600; transition: opacity var(--t-fast); }
.p3a-cm { color: var(--c-learned); }
.off { opacity: 0; }
</style>
