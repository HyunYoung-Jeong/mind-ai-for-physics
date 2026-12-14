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
안녕하세요. 이번 주 발표는 AI for Physics가 주제입니다. 그중에서 저는 Scientific Machine Learning, SciML이라 불리는 분야를 소개하고, 최신 트렌드인 physics foundation model과 이로부터 생기는 논의들을 다뤄 보겠습니다.

오늘 같이 생각해 보고 싶은 질문은 이겁니다. **AI가 물리 현상을 정확히 예측하면, 어디까지 물리를 배웠다고 말할 수 있을까요?**

가령 원기둥 뒤에 생길 소용돌이의 위치를 정확히 맞히는 모델이 있다고 해 보죠. 이 모델이 소용돌이가 생기는 이유까지 알아냈다고 할 수 있을까요?

제목처럼 AI가 물리 방정식을 빠르게 푸는 데서 출발하겠습니다. 먼저 계산을 얼마나 줄일 수 있는지 살펴보고, 뒤로 갈수록 그 방정식이 표현하는 원리까지 배웠는지, 즉 모델이 무엇을 배웠는지 확인하는 쪽으로 질문을 바꿔 보겠습니다.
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

<!--
사전 영상에서 본 AlphaFold를 떠올려 보세요. 아미노산 서열을 주면 단백질의 입체 구조를 예측합니다.

왼쪽 그래프는 실험으로 밝혀낸 단백질 구조의 누적 개수입니다. 60년 넘는 세월 동안 전 세계 과학자들이 고생 끝에 찾아낸 구조가 약 15만 개였습니다.

오른쪽은 AlphaFold 이후입니다. 세로축 눈금을 보세요. 왼쪽은 15만까지, 오른쪽은 2억이 넘습니다. 자연에 존재하는 거의 모든 단백질, 2억 개 이상의 구조를 예측으로 얻었습니다. 구조를 얻는 속도 자체가 달라진 거죠.

다만 영상에서 예측 구조를 갱신하는 과정을 보면 결합의 기하학적 제약이 깨지는 순간도 있었습니다. 모델이 답을 고쳐 가는 순서를 실제 단백질이 접히는 시간 순서로 읽으면 곤란하겠죠.

여기서 두 가지가 궁금해집니다. 유체나 전자기장 계산도 이렇게 빨라질 수 있을까요? 그리고 한 물리계에서 배운 지식이 다른 물리계에서도 통할까요?
-->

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
