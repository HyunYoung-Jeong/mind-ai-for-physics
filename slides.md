---
theme: default
title: "AI for Physics — From Solving Equations to Learning Physics"
info: MIND Seminar · AI for Physics
colorSchema: light
canvasWidth: 980
aspectRatio: 16/9
fonts:
  provider: none
transition: fade
duration: 50min
timer: countdown
drawings:
  persist: false
layout: cover
week: 11
speaker: "Hyun Young Jeong"
affiliation: "Rural Systems Engineering · Electric & Computer Engineering | Seoul National University"
---

# AI for Physics:

From Solving Equations to <span class="hl">Learning Physics</span>

<!--
첫 멘트: 이번 주 발표는 AI for Physics가 주제입니다. 그중에서 저는 Scientific Machine Learning, SciML이라 불리는 분야를 소개하고, 최신 트렌드인 physics foundation model과 이로부터 생기는 논의들을 다뤄 보겠습니다.
오늘은 AI가 물리 방정식을 빠르게 푸는 데서 출발해, 그 방정식이 표현하는 원리까지 배울 수 있는지 따라가 보겠습니다.
-->

---
section: Introduction
---

# <span class="ini">M</span>emory, <span class="ini">I</span>ntelligence, <span class="ini">N</span>ext-generation <span class="ini">D</span>evices

<Roadmap :route="['SciML methods', 'Devices', 'Foundation models', 'Walrus', 'Evidence of physics learning', 'AI & discovery']" :active="-1" />

<style>
.ini { color: var(--blue-bright); }
</style>

<!--
MIND 세미나의 마지막 주제입니다. 메모리, 지능, 차세대 소자를 거쳐 왔고, 오늘은 AI와 물리가 만나는 지점입니다.
-->

---
section: Introduction
title: AlphaFold
---

<div class="af-pair">
  <img src="/figures/alphafold-structures-experimental.png" alt="Protein structures determined experimentally" />
  <img src="/figures/alphafold-structures-predicted.png" alt="Protein structures predicted by AlphaFold" />
</div>

<style>
.af-pair { position: absolute; left: 36px; right: 36px; top: 0; bottom: 0; display: grid; grid-template-columns: 1fr 1fr; align-items: center; gap: 14px; }
.af-pair img { display: block; width: 100%; height: auto; border-radius: 4px; }
</style>

---
src: ./pages/p1-simulation.md
---

---
src: ./pages/p1-pinn.md
---

---
src: ./pages/p1-operators.md
---

---
src: ./pages/p1-mesh.md
---

---
src: ./pages/p2-dynamics.md
---

---
src: ./pages/p2-walrus.md
---

---
src: ./pages/p3-possible.md
---

---
src: ./pages/p4-impossible.md
---
