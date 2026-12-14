---
layout: part
clicks: 2
---

<div class="pt-title p4t"><span class="pt-no">Part {{ $clicks >= 1 ? 4 : 3 }}.</span> A Physics Foundation Model Is <span class="lw"><span v-if="$clicks >= 1">Im</span>{{ $clicks >= 1 ? 'p' : 'P' }}ossible</span></div>
<div class="pt-q fade" :class="{ off: $clicks < 2 }">Even if a neural network learns physical structure, does it understand physics?</div>
<div class="pt-flow fade" :class="{ off: $clicks < 2 }"><span>Prediction &amp; Explanation</span><span class="ar">→</span><span>Model Identifiability</span><span class="ar">→</span><span>Scientific Discovery</span></div>

<style>
.p4t .lw { display: inline-block; min-width: 5.3em; text-align: left; color: var(--c-focus); }
</style>

<!--
이번에는 Part 3의 제목을 그대로 띄워 두었습니다. "A Physics Foundation Model Is Possible."

[click]
제목 앞쪽은 그대로 두고 마지막 단어에 두 글자만 붙여 보겠습니다. **Impossible**, Part 4는 이 입장에서 생각해 볼게요.

[click]
신경망이 물리적 구조를 배운다 해도, 그게 물리를 이해한 걸까요?
- 지금까지 우리가 관측한 모든 결과를 두 설명이 똑같이 잘 맞힌다고 해 보죠. 모델을 아무리 키워도 그 자료만 보고 어느 설명이 맞는지 하나로 정할 수 있을까요?
- 아래 흐름처럼, 예측과 설명 사이에 어떤 간격이 있는지(Prediction & Explanation), 같은 자료로 설명을 하나로 정할 수 있는지(Model Identifiability), 그리고 그 간격을 좁히려면 무엇이 필요한지(Scientific Discovery) 차례로 보겠습니다.
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 4
---

# Exponential Decay

<p class="subtitle">A Perfect Prediction</p>

<div v-if="$clicks < 4" class="ed-one">
  <CoolingCurve :width="640" :height="320" :labels="false" :curve="$clicks >= 1" :curve-from="1.6" curve-color="var(--c-learned)"
    :points="[...[0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4, 1.6].map(t => ({ t, kind: 'obs' })), ...($clicks >= 2 ? [1.8, 2, 2.2, 2.4, 2.6, 2.8, 3, 3.2, 3.4, 3.6, 3.8, 4].map(t => ({ t, kind: 'truth' })) : [])]" />
  <div class="ed-leg">
    <span><i class="dot obs"></i>Observed data</span>
    <span :class="{ off: $clicks < 1 }" class="fade"><i class="ed-ln"></i>Model prediction</span>
    <span :class="{ off: $clicks < 2 }" class="fade"><i class="dot tr"></i>Ground truth</span>
  </div>
</div>
<div v-else class="ed-two">
  <div>
    <div class="figlbl">Radioactive Decay</div>
    <CoolingCurve :width="430" :height="270" :y0="1000" :y-max="1200" :half="20" :x-max="80" :x-ticks="[0, 20, 40, 60, 80]" :y-ticks="[0, 250, 500, 750, 1000]"
      x-label="Time (s)" y-label="Remaining nuclei N̄(t)" :curve-from="32" curve-color="var(--c-learned)"
      :points="[...[0, 4, 8, 12, 16, 20, 24, 28, 32].map(t => ({ t, kind: 'obs' })), ...[36, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76, 80].map(t => ({ t, kind: 'truth' }))]" />
  </div>
  <div>
    <div class="figlbl">Newton's Law of Cooling</div>
    <CoolingCurve :width="430" :height="270" :curve-from="1.6" curve-color="var(--c-learned)" y-label="Temperature difference ΔT(t) (K)"
      :points="[...[0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4, 1.6].map(t => ({ t, kind: 'obs' })), ...[1.8, 2, 2.2, 2.4, 2.6, 2.8, 3, 3.2, 3.4, 3.6, 3.8, 4].map(t => ({ t, kind: 'truth' }))]" />
  </div>
</div>

<div class="ed-msg">
  <span v-if="$clicks === 0" class="c-focus">Can you predict what happens next?</span>
  <span v-else-if="$clicks === 1" class="c-focus">Can you predict what happens next?</span>
  <span v-else-if="$clicks === 2">Perfect prediction.</span>
  <span v-else-if="$clicks === 3" class="c-focus">Can you tell what is decaying?</span>
  <span v-else>The same curve can describe different physical phenomena.</span>
</div>

<style>
.ed-one { display: flex; flex-direction: column; align-items: center; margin-top: 4px; }
.ed-leg { display: flex; gap: 26px; font-size: 14px; color: var(--fg-muted); margin-top: 2px; }
.ed-leg .dot { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 6px; vertical-align: 1px; }
.ed-leg .obs { background: var(--c-field); } .ed-leg .tr { background: var(--fg); }
.ed-leg .ed-ln { display: inline-block; width: 22px; height: 3px; background: var(--c-learned); margin-right: 6px; vertical-align: 4px; }
.ed-two { display: flex; justify-content: center; gap: 30px; margin-top: 14px; }
.ed-two .figlbl { margin-bottom: 4px; }
.ed-msg { position: absolute; left: 40px; right: 40px; top: 462px; text-align: center; font-size: 21px; font-weight: 700; color: var(--navy); }
</style>

<!--
축 이름을 잠시 가렸습니다. 여기까지 점을 봤을 때 오른쪽에는 어떤 모양이 이어질 것 같으세요?

[click]
모델은 이렇게 예측했습니다. 새로 그려진 선이 모델의 예측입니다.

[click]
이제 실제 값(Ground truth)을 열어 보면 전부 선 위에 놓입니다. 이번 사고실험에서는 오차가 정확히 0입니다. 완벽한 예측이죠.

[click]
그러면 한 가지만 더 여쭤볼게요. **지금 무엇이 줄어들고 있었을까요?**

[click]
왼쪽은 방사성 붕괴로, 붕괴하지 않고 남을 것으로 기대되는 원자핵의 개수 N̄(t)입니다. 오른쪽은 뉴턴의 냉각 법칙으로, 물체와 주변의 온도 차이 ΔT(t)입니다. 축을 열기 전까지 두 그림은 같았습니다. 같은 곡선이 전혀 다른 물리 현상을 기술할 수 있습니다.
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 6
---

# Prediction, Explanation, and Discovery

<p class="subtitle">Three Different Questions</p>

<div class="pe-graphs" :class="{ dimmed: $clicks === 6 }">
  <div>
    <div class="pe-nm" :class="{ on: $clicks === 1 }">Radioactive Decay · <Tex e="\bar N(t)" /></div>
    <CoolingCurve :width="290" :height="118" :y0="1000" :y-max="1200" :half="20" :x-max="80" :labels="false" :curve-from="32"
      :curve-color="$clicks === 0 ? 'var(--c-learned)' : 'var(--c-prior)'"
      :points="[0, 4, 8, 12, 16, 20, 24, 28, 32].map(t => ({ t, kind: 'obs' }))" />
  </div>
  <div>
    <div class="pe-nm" :class="{ on: $clicks === 1 }">Newton's Law of Cooling · <Tex e="\Delta T(t)" /></div>
    <CoolingCurve :width="290" :height="118" :labels="false" :curve-from="1.6"
      :curve-color="$clicks === 0 ? 'var(--c-learned)' : 'var(--c-prior)'"
      :points="[0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4, 1.6].map(t => ({ t, kind: 'obs' }))" />
  </div>
</div>

<div v-if="$clicks <= 2" class="pe-cols">
  <div class="pe-col">
    <div class="pe-h">Prediction</div>
    <div class="pe-q">What will happen?</div>
    <Tex display e="y(t+\Delta t)=\;\htmlClass{tc-learned}{?}" />
    <div class="pe-goal">Predict future observations.</div>
  </div>
  <div class="pe-col fade" :class="{ off: $clicks < 1 }">
    <div class="pe-h">Explanation</div>
    <div class="pe-q">Why does it happen?</div>
    <ul><li>Radioactive decay</li><li>Heat exchange with the environment</li></ul>
    <div class="pe-goal">Identify the underlying physical mechanism.</div>
  </div>
  <div class="pe-col fade" :class="{ off: $clicks < 2 }">
    <div class="pe-h">Discovery</div>
    <div class="pe-q">What new physical relationships can we uncover?</div>
    <ul><li>Formulate new hypotheses</li><li>Design experiments to distinguish them</li><li>Test new predictions</li></ul>
    <div class="pe-goal">Discover and validate new physical knowledge.</div>
  </div>
</div>
<div v-else-if="$clicks <= 5" class="pe-cols compact">
  <div v-for="(c, i) in [['Prediction', 'What will happen?', 'Future observations'], ['Explanation', 'Why does it happen?', 'Physical mechanisms'], ['Discovery', 'What can we discover?', 'New physical knowledge']]"
       :key="c[0]" class="pe-col" :class="{ hl: $clicks - 3 === i }">
    <div class="pe-h">{{ c[0] }}</div>
    <div class="pe-q">{{ c[1] }}</div>
    <div class="pe-goal">{{ c[2] }}</div>
  </div>
</div>
<div v-else class="pe-final">Does perfect prediction uniquely determine the underlying physics?</div>

<style>
.pe-graphs { display: flex; justify-content: center; gap: 60px; transition: opacity var(--t-fast); }
.pe-nm { font-size: 14px; font-weight: 700; color: var(--navy); text-align: center; padding: 1px 6px; border-radius: 3px; transition: background var(--t-fast), color var(--t-fast); }
.pe-nm.on { color: var(--c-focus); background: color-mix(in srgb, var(--c-focus) 10%, white); }
.pe-cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 8px; }
.pe-col { border-top: 3px solid var(--blue); padding: 6px 10px 0; font-size: 14.5px; line-height: 1.35; transition: background var(--t-fast); }
.pe-h { font-size: 19px; font-weight: 800; color: var(--blue); }
.pe-q { font-weight: 700; margin: 2px 0 4px; }
.pe-col ul { margin: 2px 0 4px; padding-left: 18px; } .pe-col li { margin: 1px 0; }
.pe-col .katex-display { margin: 8px 0; font-size: 1.1em; }
.pe-goal { color: var(--fg-muted); font-style: italic; }
.pe-cols.compact { margin-top: 22px; text-align: center; }
.pe-cols.compact .pe-col { padding: 12px 10px; font-size: 17px; }
.pe-cols.compact .pe-goal { font-style: normal; }
.pe-cols.compact .pe-col.hl { background: color-mix(in srgb, var(--c-focus) 9%, white); border-top-color: var(--c-focus); }
.pe-cols.compact .pe-col.hl .pe-h { color: var(--c-focus); }
.pe-final { margin-top: 70px; text-align: center; font-size: 27px; font-weight: 800; color: var(--navy); line-height: 1.35; padding: 0 60px; }
</style>

<!--
위에 방금 본 두 곡선을 작게 띄워 두었습니다. 먼저 **prediction**입니다. 오른쪽 물체가 1분 뒤에 주변보다 몇 도 더 뜨거울지, 즉 y(t+Δt)가 얼마인지를 묻는 게 prediction입니다. 방금 모델은 이 질문에 완벽하게 답했습니다.

[click]
**Explanation**은 왜 줄어드느냐를 묻습니다. 왼쪽은 원자핵의 붕괴, 오른쪽은 물체와 주변이 열을 주고받는 과정으로 설명합니다. 위의 두 이름이 바로 이 설명에 해당합니다.

[click]
**Discovery**까지 가려면 새로운 관계를 제안하고, 그 관계가 옳을 때와 그렇지 않을 때 관측이 어떻게 달라질지 알아낸 뒤 실제로 시험해 봐야 합니다.

[click]
정리하면, prediction은 앞으로 무엇이 관측될지를 맞히는 일입니다.

[click]
Explanation은 그 뒤에 있는 물리적 메커니즘을 찾는 일입니다.

[click]
Discovery는 새로운 물리 지식을 찾고 검증하는 일입니다.

[click]
그럼 질문은 이겁니다. **완벽한 예측이 그 밑에 있는 물리를 하나로 정해 줄까요?** 처음 곡선을 정확히 맞히고도 이 두 현상을 구별하기 어려웠던 이유부터 보죠.
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 5
---

# Exponential Decay

<p class="subtitle">Different Physics, Identical Mathematics</p>

<div v-if="$clicks <= 1" class="xd-two">
  <div class="xd-col">
    <div class="figlbl">Radioactive Decay</div>
    <CoolingCurve :width="400" :height="210" :y0="1000" :y-max="1200" :half="20" :x-max="80" :x-ticks="[0, 20, 40, 60, 80]" :y-ticks="[0, 500, 1000]"
      x-label="Time (s)" y-label="N̄(t)" curve-color="var(--c-learned)" :points="[0, 4, 8, 12, 16, 20, 24, 28, 32].map(t => ({ t, kind: 'obs' }))" />
    <Tex display e="\frac{d\htmlClass{tc-field}{\bar N}}{dt}=-\htmlClass{tc-learned}{\lambda}\htmlClass{tc-field}{\bar N},\qquad \htmlClass{tc-field}{\bar N}(t)=\htmlClass{tc-field}{\bar N_0}e^{-\htmlClass{tc-learned}{\lambda} t}" />
  </div>
  <div class="xd-col">
    <div class="figlbl">Newton's Law of Cooling</div>
    <CoolingCurve :width="400" :height="210" :y-ticks="[0, 10, 20]" y-label="ΔT(t) (K)" curve-color="var(--c-learned)"
      :points="[0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4, 1.6].map(t => ({ t, kind: 'obs' }))" />
    <Tex display e="\frac{d\htmlClass{tc-field}{\Delta T}}{dt}=-\htmlClass{tc-learned}{\gamma}\htmlClass{tc-field}{\Delta T},\qquad \htmlClass{tc-field}{\Delta T}(t)=\htmlClass{tc-field}{\Delta T_0}e^{-\htmlClass{tc-learned}{\gamma} t}" />
  </div>
</div>
<div v-if="$clicks === 1" class="xd-map">
  <Tex e="\htmlClass{tc-field}{\bar N},\;\htmlClass{tc-field}{\Delta T}\longrightarrow \htmlClass{tc-field}{y}\qquad\qquad \htmlClass{tc-learned}{\lambda},\;\htmlClass{tc-learned}{\gamma}\longrightarrow \htmlClass{tc-learned}{k}" />
</div>

<div v-if="$clicks >= 2" class="xd-one" :class="{ fin: $clicks >= 4 }">
  <div v-if="$clicks <= 3" class="fade" :class="{ dimmed: $clicks === 3 }">
    <CoolingCurve :width="540" :height="250" :y0="1" :y-max="1.2" :half="0.6931471805599453" :x-max="4" :y-ticks="[0, 0.5, 1]"
      x-label="s = kt" y-label="y(t) / y₀" curve-color="var(--fg)" v-slot="{ x, y, u }">
      <path :d="'M' + [...Array(101).keys()].map(i => [x(i * 0.04), y(u(i * 0.04))].join(',')).join('L')" fill="none" stroke="var(--c-learned)" stroke-width="2.6" stroke-dasharray="8 6" />
      <text :x="x(1.35)" :y="y(0.62)" class="xd-lg" fill="var(--fg)">Radioactive decay, s = λt</text>
      <text :x="x(1.35)" :y="y(0.48)" class="xd-lg" fill="var(--c-learned)">Newton's cooling, s = γt</text>
    </CoolingCurve>
  </div>
  <div class="xd-eq fade" :class="{ off: $clicks < 3 }">
    <Tex display :e="$clicks >= 4 ? '\\boxed{\\frac{d\\htmlClass{tc-focus}{y}}{dt}=-k\\htmlClass{tc-focus}{y}}\\qquad \\htmlClass{tc-focus}{y}(t)=\\htmlClass{tc-focus}{y_0}e^{-kt}' : '\\boxed{\\frac{d\\htmlClass{tc-field}{y}}{dt}=-\\htmlClass{tc-learned}{k}\\htmlClass{tc-field}{y}}\\qquad \\htmlClass{tc-field}{y}(t)=\\htmlClass{tc-field}{y_0}e^{-\\htmlClass{tc-learned}{k}t}'" />
  </div>
  <div v-if="$clicks >= 4" class="xd-q">
    <div class="c-focus">What does <Tex e="y" /> represent?</div>
    <div class="xd-key fade" :class="{ off: $clicks < 5 }">Mathematical structure alone does not determine physical meaning.</div>
  </div>
</div>

<style>
.xd-two { display: flex; justify-content: center; gap: 36px; margin-top: 2px; }
.xd-col { display: flex; flex-direction: column; align-items: center; }
.xd-col .katex-display { margin: 6px 0 0; font-size: 1.05em; }
.xd-map { text-align: center; font-size: 24px; margin-top: 8px; }
.xd-one { display: flex; flex-direction: column; align-items: center; margin-top: 0; position: relative; }
.xd-lg { font-size: 14px; font-weight: 700; }
.xd-eq { margin-top: -8px; font-size: 1.25em; }
.xd-eq .katex-display { margin: 4px 0; }
.xd-one.fin { min-height: 360px; justify-content: center; }
.xd-one.fin .xd-eq { font-size: 1.6em; }
.xd-q { text-align: center; font-size: 22px; font-weight: 700; margin-top: 26px; }
.xd-key { color: var(--navy); margin-top: 6px; font-size: 20px; }
</style>

<!--
왼쪽은 아직 남아 있는 핵이 많을수록 단위 시간에 붕괴할 것으로 기대되는 수도 많습니다. dN̄/dt = −λN̄입니다. 오른쪽은 주변과 온도 차이가 클수록 더 빠르게 식습니다. dΔT/dt = −γΔT입니다.

[click]
두 경우 모두 지금 남아 있는 양에 비례해 줄어듭니다. 감소하는 양 N̄과 ΔT를 y로, 비례상수 λ와 γ를 k로 바꿔 쓰면 같은 미분방정식이 됩니다.

[click]
세로축을 처음 값으로 나누고, 가로축을 각 계의 고유한 시간 단위 s = kt로 바꾸면 두 곡선이 하나로 겹칩니다. 실선이 방사성 붕괴, 점선이 뉴턴의 냉각입니다.

[click]
그리고 남는 건 이 식 하나입니다. dy/dt = −ky, y(t) = y₀e^(−kt).

[click]
여기서 계의 이름을 지워 볼게요. 식만 보고 **y가 무엇을 세거나 재는 값인지** 알아낼 수 있을까요?

[click]
수학적 구조만으로는 물리적 의미가 정해지지 않습니다.
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 6
---

# Mathematics and Physics

<p class="subtitle">Abstract Structures and Physical Reality</p>

<div v-if="$clicks <= 2" class="mp-one">
  <P4Lattice :s="68" :hl-v="$clicks === 0" :hl-e="$clicks === 1" :path="$clicks === 2" />
  <Tex display :e="`G=\\bigl(${$clicks === 0 ? '\\htmlClass{tc-focus}{V}' : 'V'},\\,${$clicks === 1 ? '\\htmlClass{tc-focus}{E}' : 'E'}\\bigr)`" />
  <div class="eqlab"><span><Tex e="V" /> Vertices</span><span class="sep">·</span><span><Tex e="E" /> Edges</span></div>
  <div class="mp-key fade" :class="{ off: $clicks < 2 }">The graph itself is the object of study.</div>
</div>
<template v-else>
  <div class="mp-three">
    <div v-for="(m, i) in [['ising', 'Ising Model', 'Spin', 's_i', 'Spin interaction', '-J\\,s_i s_j'], ['temp', 'Heat Transfer', 'Temperature', 'T_i', 'Heat transfer', '\\propto T_j-T_i'], ['spring', 'Mechanical System', 'Displacement', '\\mathbf u_i', 'Elastic force', 'k\\,(\\mathbf u_j-\\mathbf u_i)']]" :key="m[0]" class="mp-c">
      <div class="figlbl">{{ m[1] }}</div>
      <P4Lattice :mode="m[0]" :s="56" :vtx="$clicks >= 4" :edge="$clicks >= 5" />
      <div class="mp-q">{{ m[2] }} <Tex :e="$clicks >= 4 ? `\\htmlClass{tc-focus}{${m[3]}}` : m[3]" /></div>
      <div class="mp-e fade" :class="{ off: $clicks < 5 }">{{ m[4] }} <Tex :e="m[5]" /></div>
    </div>
  </div>
  <table class="ptab mp-cmp fade" :class="{ off: $clicks < 6 }">
    <thead><tr><th class="c">Mathematics</th><th class="c">Physics</th></tr></thead>
    <tbody><tr><td class="c">What properties does this structure have?</td><td class="c">What does this structure represent?</td></tr></tbody>
  </table>
</template>

<Src><a href="https://plato.stanford.edu/entries/structuralism-mathematics/" target="_blank">Stanford Encyclopedia of Philosophy</a></Src>

<style>
.mp-one { display: flex; flex-direction: column; align-items: center; margin-top: 8px; }
.mp-one .katex-display { margin: 8px 0 2px; font-size: 1.35em; }
.mp-key { margin-top: 14px; font-size: 21px; font-weight: 700; color: var(--navy); }
.mp-three { display: flex; justify-content: space-around; margin-top: 4px; }
.mp-c { display: flex; flex-direction: column; align-items: center; gap: 2px; }
.mp-q { font-size: 16px; font-weight: 600; margin-top: 2px; }
.mp-e { font-size: 15px; color: var(--c-focus); font-weight: 600; }
.mp-cmp { width: 820px; margin: 18px auto 0; font-size: 17px; }
.mp-cmp th { font-size: 16px; }
</style>

<!--
수학에서 그래프를 연구한다면 정점과 변을 정의하는 순간, 우리가 다룰 대상이 정해집니다. G = (V, E)에서 먼저 정점 V입니다.

[click]
그리고 정점을 잇는 변 E입니다.

[click]
이 두 점 사이에 경로가 있는지는 이 구조만 보고도 물을 수 있습니다. 수학에서는 그래프 자체가 연구 대상입니다.

[click]
이제 똑같은 격자 세 개를 물리계에 써 보죠. 왼쪽은 Ising 모델, 가운데는 열전달, 오른쪽은 역학계입니다.

[click]
같은 위치의 점이 왼쪽에선 스핀 s_i, 가운데에선 온도 T_i, 오른쪽에선 질점의 변위 u_i를 담습니다.

[click]
그 점 옆의 선도 스핀 사이의 상호작용, 열이 전달되는 경로, 스프링에 의한 탄성력으로 의미가 바뀝니다.

[click]
수학에서는 이 구조가 어떤 성질을 갖는지 연구할 수 있었습니다. 물리에서는 한 가지 질문이 더 필요합니다. **이 구조가 무엇을 나타내는가**, 즉 자연에서 무엇을 이 점과 선에 대응시킬까요?
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 8
---

# Ontology and Formalism

<p class="subtitle">Domain-Specific Representations</p>

<div v-if="$clicks === 0" class="of-cards">
  <div class="of-card on">
    <div class="of-h">Ontology</div>
    <div class="of-t">What entities and quantities do we consider?</div>
  </div>
  <div class="of-card fo">
    <div class="of-h">Formalism</div>
    <div class="of-t">How do we represent them mathematically?</div>
  </div>
</div>
<template v-else>
  <table class="ptab of-tab">
    <thead><tr><th>Domain</th><th class="on">Ontology</th><th class="fo">Formalism</th></tr></thead>
    <tbody>
      <tr v-for="(r, i) in [['Classical Mechanics', 'Particles, forces, positions', 'Phase space, ODEs'], ['Fluid Dynamics', 'Density, velocity, pressure', 'Continuum fields, PDEs'], ['Electromagnetism', 'Charges, electric and magnetic fields', 'Vector calculus, field equations'], ['Quantum Mechanics', 'Quantum states, observables', 'Hilbert spaces, operators'], ['Statistical Mechanics', 'Microstates, ensembles', 'Probability distributions, partition functions']]"
          :key="r[0]" v-show="$clicks >= i + 1" :class="{ dimmed: $clicks >= 6 }">
        <td class="dm">{{ r[0] }}</td><td>{{ r[1] }}</td><td>{{ r[2] }}</td>
      </tr>
      <tr v-if="$clicks >= 6" class="gp">
        <td class="dm">General Physics</td>
        <td><span class="qm" :class="{ hot: $clicks === 6 || $clicks === 8 }">?</span></td>
        <td><span class="qm" :class="{ hot: $clicks >= 7 }">?</span></td>
      </tr>
    </tbody>
  </table>
  <div class="of-q fade" :class="{ off: $clicks < 8 }">Can a single framework determine the right physical entities and representations across domains?</div>
</template>

<style>
.of-cards { display: flex; justify-content: center; gap: 50px; margin-top: 70px; }
.of-card { width: 340px; border: 2px solid; border-radius: 6px; padding: 26px 22px; text-align: center; }
.of-card.on { border-color: var(--c-field); } .of-card.fo { border-color: var(--c-learned); }
.of-h { font-size: 30px; font-weight: 800; }
.of-card.on .of-h { color: var(--c-field); } .of-card.fo .of-h { color: var(--c-learned); }
.of-t { font-size: 18px; margin-top: 12px; line-height: 1.4; }
.of-tab { font-size: 16px; margin-top: 4px; }
.of-tab th { font-size: 16px; }
.of-tab th.on { color: var(--c-field); } .of-tab th.fo { color: var(--c-learned); }
.of-tab td { padding: 7px 10px; }
.of-tab td.dm { font-weight: 700; color: var(--navy); width: 200px; }
.of-tab tr.dimmed td { opacity: var(--op-context); }
.of-tab tr.dimmed { opacity: 1; }
.of-tab tr.gp td { font-weight: 700; border-top: 2px solid var(--navy); }
.qm { display: inline-block; font-size: 22px; font-weight: 800; color: var(--fg-muted); padding: 0 8px; border-radius: 4px; transition: all var(--t-fast); }
.qm.hot { color: var(--c-focus); background: color-mix(in srgb, var(--c-focus) 12%, white); }
.of-q { margin-top: 18px; text-align: center; font-size: 20px; font-weight: 700; color: var(--navy); }
</style>

<!--
여기서 **ontology**는 어떤 대상과 물리량을 기본으로 놓을지, **formalism**은 그걸 어떤 수학적 언어로 표현할지를 뜻합니다.

[click]
입자 운동이라면 입자, 힘, 위치를 정하고 상공간에서 운동방정식을 씁니다.

[click]
유체라면 밀도, 속도, 압력을 공간에 펼쳐 놓고 연속체 장의 PDE로 변화를 씁니다.

[click]
전자기학은 전하와 전기장, 자기장을 놓고 벡터 미적분으로 장 방정식을 씁니다.

[click]
양자역학에선 상태와 관측량을 놓고 Hilbert 공간과 연산자를 씁니다.

[click]
통계역학은 미시상태와 앙상블을 놓고 확률분포와 분배함수를 씁니다. 각 분야 안에서는 이런 선택과 기술 방식이 아주 잘 정리돼 있습니다.

[click]
제가 질문을 던지고 싶은 곳은 맨 아래 **General Physics** 행입니다. 먼저 ontology 칸입니다. 낯선 현상 앞에서 어떤 대상을 기본으로 택해야 할까요?

[click]
그리고 formalism 칸입니다. 그걸 어떤 식으로 기술해야 할까요?

[click]
여러 분야가 수학적 도구를 공유하더라도, 이 두 칸을 분야와 상관없이 일괄해서 정해 주는 하나의 기준이 있을까요?
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 3
---

# Physical Descriptions Across Scales

<p class="subtitle">One System, Multiple Representations</p>

<div v-if="$clicks <= 2" class="gs-row">
  <div class="gs-left">
    <P4GasBox :view="['micro', 'meso', 'macro'][$clicks]" :B="250" :animate="$clicks === 0" :tag="$clicks === 0" :dist="$clicks === 1" :cell="$clicks >= 1" />
  </div>
  <div class="gs-right">
    <div class="gs-lv">{{ ['Microscopic Description', 'Mesoscopic Description', 'Macroscopic Description'][$clicks] }}</div>
    <div class="gs-nm">{{ ['Molecular Dynamics', 'Kinetic Theory', 'Continuum Mechanics'][$clicks] }}</div>
    <Tex display :e="['m_i\\frac{d^2\\mathbf r_i}{dt^2}=\\mathbf F_i', '\\frac{\\partial f}{\\partial t}+\\mathbf v\\cdot\\nabla_{\\mathbf x}f=C[f]', '\\frac{\\partial\\rho}{\\partial t}+\\nabla\\cdot(\\rho\\mathbf u)=0'][$clicks]" />
    <div class="gs-sub">{{ ['Newton’s second law for each molecule', 'Boltzmann equation, no external force', 'Mass conservation'][$clicks] }}</div>
    <table class="ptab gs-tab">
      <thead><tr><th class="c on">Ontology</th><th class="c fo">Formalism</th></tr></thead>
      <tbody><tr>
        <td class="c">{{ ['Individual particles', 'Particle distributions', 'Continuous fields'][$clicks] }}</td>
        <td class="c">{{ ['Newtonian mechanics', 'Phase-space dynamics', 'Continuum PDEs'][$clicks] }}</td>
      </tr></tbody>
    </table>
  </div>
</div>
<template v-else>
  <div class="gs-three">
    <div v-for="v in ['micro', 'meso', 'macro']" :key="v" class="gs-c">
      <P4GasBox :view="v" :B="196" cell />
    </div>
  </div>
  <table class="ptab gs-cmp">
    <thead><tr><th class="c">Microscopic</th><th class="c">Mesoscopic</th><th class="c">Macroscopic</th></tr></thead>
    <tbody>
      <tr><td class="c">Individual particles</td><td class="c">Velocity distributions</td><td class="c">Density and velocity fields</td></tr>
      <tr><td class="c"><Tex e="\{\mathbf r_i,\mathbf v_i\}" /></td><td class="c"><Tex e="f(\mathbf x,\mathbf v,t)" /></td><td class="c"><Tex e="\rho,\ \mathbf u,\ T" /></td></tr>
    </tbody>
  </table>
  <div class="gs-q">Which representation should a foundation model choose?</div>
</template>

<Src><a href="https://www.damtp.cam.ac.uk/user/gio10/afd_notes.pdf" target="_blank">Ogilvie, University of Cambridge</a></Src>

<style>
.gs-row { display: flex; gap: 40px; align-items: flex-start; margin-top: 6px; padding-left: 30px; }
.gs-left { width: 330px; display: flex; justify-content: center; }
.gs-right { flex: 1; padding-top: 18px; }
.gs-lv { font-size: 14px; font-weight: 700; color: var(--fg-muted); text-transform: uppercase; letter-spacing: .03em; }
.gs-nm { font-size: 27px; font-weight: 800; color: var(--blue); margin: 2px 0 4px; }
.gs-right .katex-display { margin: 14px 0 2px; font-size: 1.4em; text-align: left; }
.gs-right .katex-display > .katex { text-align: left; }
.gs-sub { font-size: 14px; color: var(--fg-muted); margin-bottom: 22px; }
.gs-tab { width: 420px; font-size: 17px; }
.gs-tab th.on { color: var(--c-field); } .gs-tab th.fo { color: var(--c-learned); }
.gs-three { display: flex; justify-content: space-around; margin-top: 2px; }
.gs-cmp { width: 900px; margin: 8px auto 0; font-size: 15.5px; table-layout: fixed; }
.gs-cmp td { padding: 4px 10px; }
.gs-q { text-align: center; margin-top: 10px; font-size: 20px; font-weight: 700; color: var(--c-focus); }
</style>

<!--
굳이 다른 분야까지 갈 필요도 없습니다. 이 상자 안의 같은 기체를 같은 시각에 세 가지 방식으로 보겠습니다. 먼저 미시적 기술입니다. 분자 하나를 따라가면 위치와 속도가 필요하고, 분자마다 뉴턴 제2법칙을 씁니다.

[click]
반대로 공간 한 곳을 정해 놓고 그곳을 지나는 분자들을 모으면, 어떤 속도가 얼마나 자주 나타나는지 분포 f(x, v, t)를 만들 수 있습니다. 이게 운동론이고, 외력이 없을 때 Boltzmann 방정식으로 기술합니다.

[click]
더 큰 규모에서 흐름을 보고 싶다면 작은 영역마다 입자가 얼마나 모였는지, 평균적으로 어느 방향으로 움직이는지로 밀도장과 유속장을 만듭니다. 이 수준에서는 질량 보존식으로 흐름을 기술할 수 있습니다.

[click]
세 기술을 나란히 놓았습니다. 특정 분자와의 충돌이 궁금할 때와 상자 전체의 흐름이 궁금할 때, 같은 입력을 고를까요? **범용 모델이라면 이 셋 중 무엇을 기준으로 선택해야 할까요?**
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 7
---

# Cross-Domain Physics

<p class="subtitle">The Challenge of a General Physical Language</p>

<div v-if="$clicks === 0" class="cd-one">
  <FigFocus src="/figures/p4/walrus-path.png" alt="McCabe et al. Walrus Fig. 1 (bottom): input field stack, processing blocks, next-step prediction" :aspect="2019/599"
    :boxes="[{ x: 1.5, y: 14, w: 21.5, h: 86, at: 0 }]" />
  <Tex display e="\htmlClass{tc-field}{U_t}\xrightarrow{\;\text{Walrus}\;}\htmlClass{tc-learned}{\hat u_{t+\Delta t}}" />
</div>
<div v-else-if="$clicks <= 5" class="cd-two">
  <ul class="cd-list">
    <li v-for="(it, i) in ['Physical quantities', 'Spatial dimensions', 'Spatial discretization', 'Temporal resolution', 'Field representation']" :key="it"
        class="fade" :class="{ off: $clicks < i + 1, cur: $clicks === i + 1 }">{{ it }}</li>
  </ul>
  <div class="cd-fig">
    <img src="/figures/p4/walrus-input.png" alt="Walrus Fig. 1: stacked input frames of several datasets">
    <svg viewBox="0 0 361 380" class="cd-ov">
      <g v-if="$clicks === 1" class="cd-tag">
        <text x="300" y="70">ρ</text><text x="318" y="96">u</text>
      </g>
      <g v-if="$clicks === 2" class="cd-tag">
        <line x1="88" y1="300" x2="150" y2="300" marker-end="url(#cd-a)" /><line x1="88" y1="300" x2="88" y2="238" marker-end="url(#cd-a)" />
        <text x="154" y="306">x</text><text x="80" y="232">y</text>
      </g>
      <g v-if="$clicks === 3">
        <line v-for="k in 9" :key="`v${k}`" :x1="95 + k * 19.5" :x2="95 + k * 19.5" y1="92" y2="287" class="cd-grid" />
        <line v-for="k in 9" :key="`h${k}`" :y1="92 + k * 19.5" :y2="92 + k * 19.5" x1="95" x2="290" class="cd-grid" />
      </g>
      <g v-if="$clicks === 4" class="cd-tag">
        <path d="M296,72 l14,-16" /><text x="312" y="52">t − 2Δt, …, t − Δt, t</text>
      </g>
      <defs><marker id="cd-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-focus)" /></marker></defs>
    </svg>
  </div>
</div>
<div v-else class="cd-flow" :class="{ fin: $clicks === 7 }">
  <div class="cd-b">Physical Phenomenon</div><div class="cd-ar">↓</div>
  <div class="cd-b sel"><span>Ontology</span><span class="cd-plus">+</span><span>Formalism</span></div><div class="cd-ar">↓</div>
  <div class="cd-b">Physical Representation</div><div class="cd-ar">↓</div>
  <div class="cd-b">Foundation Model</div><div class="cd-ar">↓</div>
  <div class="cd-b">Prediction</div>
  <div v-if="$clicks === 7" class="cd-q">Can AI discover the language of physics itself?</div>
</div>

<Src><a href="https://proceedings.mlr.press/v306/mccabe26a.html" target="_blank">McCabe et al., ICML 2026</a></Src>

<style>
.cd-one { margin-top: 10px; }
.cd-one .katex-display { margin: 14px 0 0; font-size: 1.5em; }
.cd-two { display: flex; align-items: center; justify-content: center; gap: 60px; margin-top: 10px; }
.cd-list { list-style: none; padding: 0; margin: 0; font-size: 21px; font-weight: 600; }
.cd-list li { padding: 8px 14px; border-left: 4px solid var(--rule); margin: 6px 0; }
.cd-list li.cur { border-left-color: var(--c-focus); color: var(--c-focus); }
.cd-fig { position: relative; width: 342px; height: 360px; }
.cd-fig img { width: 100%; height: 100%; display: block; }
.cd-ov { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.cd-tag text { font-size: 22px; font-weight: 800; font-style: italic; fill: var(--c-focus); paint-order: stroke; stroke: #fff; stroke-width: 4px; }
.cd-tag line, .cd-tag path { stroke: var(--c-focus); stroke-width: 2.5; fill: none; }
.cd-grid { stroke: #fff; stroke-width: 1.2; opacity: 0.85; }
.cd-flow { display: flex; flex-direction: column; align-items: center; margin-top: 2px; }
.cd-b { border: 1.5px solid var(--fg-muted); border-radius: 5px; padding: 5px 18px; font-size: 18px; font-weight: 600; min-width: 260px; text-align: center; transition: opacity var(--t-fast); }
.cd-b.sel { border: 2.5px solid var(--c-learned); color: var(--c-learned); font-weight: 800; display: flex; justify-content: center; gap: 14px; background: color-mix(in srgb, var(--c-learned) 7%, white); }
.cd-b.sel .cd-plus { font-weight: 400; }
.cd-ar { font-size: 18px; color: var(--fg-muted); line-height: 1.2; transition: opacity var(--t-fast); }
.cd-flow.fin .cd-b:not(.sel), .cd-flow.fin .cd-ar { opacity: 0; }
.cd-q { position: absolute; left: 40px; right: 40px; top: 240px; text-align: center; font-size: 30px; font-weight: 800; color: var(--navy); background: rgba(255,255,255,.92); padding: 16px 0; }
</style>

<!--
Walrus의 구조도를 한 번만 더 보겠습니다. 이번에는 그림 맨 왼쪽, 모델에 들어가기 직전의 입력 스택에서 멈춰 보죠. 이 입력 U_t가 들어가서 다음 장 û_{t+Δt}가 나옵니다.

[click]
우리가 이 입력을 넣는 순간 이미 많은 걸 정했습니다. 먼저 분자들을 어떤 물리량으로 요약할지, 여기서는 밀도 ρ와 속도 u입니다.

[click]
공간을 몇 차원으로 볼지도 정했습니다.

[click]
공간을 얼마나 잘게 나눌지, 즉 격자도 정했습니다.

[click]
몇 초 간격으로 저장할지, 시간 해상도도 정했습니다.

[click]
그리고 이 모든 걸 장(field)으로 표현한다는 것 자체도 우리가 고른 겁니다.

[click]
그림을 위로 한 칸 더 늘려 보면, 실제 현상에서 ontology와 formalism을 골라 모델이 읽을 물리적 표현을 만드는 과정이 보입니다. 그 아래가 앞에서 본 foundation model의 예측입니다.

[click]
AI가 이 앞단, ontology와 formalism까지 맡아서 **물리를 기술할 언어 자체를 스스로 찾을 수 있을까요?** 설령 좋은 언어를 제안했다 해도, 그게 자연에 맞는지는 어떻게 확인할까요?
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 4
---

# Mathematics vs. Physics

<p class="subtitle">Verification and Validation</p>

<div class="vv">
  <div class="vv-col">
    <div class="vv-h">Mathematics</div>
    <div class="vv-b">Conjecture</div><div class="vv-ar">↓</div>
    <div class="vv-b">Proof<span class="vv-tag">AlphaProof</span></div><div class="vv-ar">↓</div>
    <div class="vv-b">Formal Verification<span class="vv-tag">Lean</span></div><div class="vv-ar fade" :class="{ off: $clicks < 1 }">↓</div>
    <div class="vv-end ok fade" :class="{ off: $clicks < 1 }">✓</div>
  </div>
  <div class="vv-col">
    <div class="vv-h fade" :class="{ off: $clicks < 2 }">Physics</div>
    <div class="vv-b fade" :class="{ off: $clicks < 2 }">Hypothesis</div><div class="vv-ar fade" :class="{ off: $clicks < 2 }">↓</div>
    <div class="vv-b fade" :class="{ off: $clicks < 2 }">Prediction</div><div class="vv-ar fade" :class="{ off: $clicks < 3 }">↓</div>
    <div class="vv-b ex fade" :class="{ off: $clicks < 3 }">Experimental Validation</div><div class="vv-ar fade" :class="{ off: $clicks < 3 }">↓</div>
    <div class="vv-end q fade" :class="{ off: $clicks < 3 }">?</div>
  </div>
</div>

<div class="vv-msg fade" :class="{ off: $clicks < 4 }">
  <div>A proof tells us what follows from our assumptions.</div>
  <div>An experiment tests how well those assumptions describe the world.</div>
</div>

<Src><a href="https://doi.org/10.1038/s41586-025-09833-y" target="_blank">Hubert et al., Nature 2025</a></Src>

<style>
.vv { display: flex; justify-content: center; gap: 120px; margin-top: 4px; }
.vv-col { display: flex; flex-direction: column; align-items: center; width: 300px; }
.vv-h { font-size: 22px; font-weight: 800; color: var(--blue); margin-bottom: 8px; }
.vv-b { position: relative; width: 260px; border: 1.5px solid var(--fg-muted); border-radius: 5px; padding: 6px 0; text-align: center; font-size: 18px; font-weight: 600; }
.vv-b.ex { border: 2.5px solid var(--c-learned); color: var(--c-learned); font-weight: 800; }
.vv-tag { position: absolute; left: calc(100% + 10px); top: 50%; transform: translateY(-50%); font-size: 13px; font-weight: 600; color: var(--fg-muted); border: 1px solid var(--rule); border-radius: 3px; padding: 1px 6px; white-space: nowrap; }
.vv-ar { font-size: 18px; color: var(--fg-muted); line-height: 1.25; }
.vv-end { font-size: 36px; font-weight: 800; line-height: 1.1; }
.vv-end.ok { color: var(--c-physics); } .vv-end.q { color: var(--c-learned); }
.vv-msg { text-align: center; margin-top: 22px; font-size: 19px; font-weight: 700; color: var(--navy); line-height: 1.5; }
</style>

<!--
수학에서 먼저 보겠습니다. 추측이 있고, AlphaProof가 형식 증명을 제안하면, Lean은 정해진 가정과 추론 규칙 안에서 그 증명이 유효한지 검사할 수 있습니다.

[click]
그러면 여기서 체크 표시를 할 수 있습니다.

[click]
물리학에서도 가설을 세우고 그 가설에서 어떤 예측이 나오는지 수학적으로 유도하고 검증할 수 있습니다. 그런데 오른쪽에서 체크 표시를 하려면 한 가지가 더 필요합니다.

[click]
바로 실험적 검증입니다. 가령 열방정식의 해를 완벽하게 구했다고 해 보죠. 손에 들고 있는 실제 물체에서도 열이 그 방식으로 전달되는지는 무엇과 비교해야 할까요? 그래서 끝이 체크가 아니라 물음표입니다.

[click]
증명은 가정에서 무엇이 따라오는지 알려 줍니다. 실험은 그 가정이 실제 세계를 얼마나 잘 설명하는지 시험합니다.
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 5
---

# The Role of Experiments

<p class="subtitle">What if AI had unlimited computational power?</p>

<ul v-if="$clicks <= 2" class="ex-list">
  <li v-for="(it, i) in ['Unlimited computational power', 'Perfect numerical solvers', 'Access to all existing experimental data']" :key="it" class="fade" :class="{ off: $clicks < i }">{{ it }}</li>
</ul>
<template v-else>
  <div class="ex-top">
    <P4Ring :k="$clicks >= 4 ? 2 : 1" initial="solid" title="Initial Temperature" :tex="$clicks >= 4 ? 'T_0(x)=\\sin 2x' : 'T_0(x)=\\sin x'" :w="300" :h="88" />
  </div>
  <div v-if="$clicks >= 4" class="ex-cap">Remaining amplitude after the same interval</div>
  <div class="ex-cols">
    <div class="ex-c" :class="{ dimmed: $clicks >= 5 }">
      <div class="ex-h">Hypothesis A · Thermal Diffusion</div>
      <div v-if="$clicks === 3" class="ex-d">Heat flows between neighboring points.</div>
      <P4Ring :k="$clicks >= 4 ? 2 : 1" initial="faint" :curves="[{ amp: $clicks >= 4 ? 0.0625 : 0.5 }]" :obs="$clicks === 3" title="Prediction" :w="262" :h="100" />
      <div class="ex-v">{{ $clicks >= 4 ? '6.25%' : '50%' }}</div>
    </div>
    <div class="ex-c" :class="{ dimmed: $clicks >= 5 }">
      <div class="ex-h">Hypothesis B · Local Cooling</div>
      <div v-if="$clicks === 3" class="ex-d">Each point exchanges heat with its surroundings.</div>
      <P4Ring :k="$clicks >= 4 ? 2 : 1" initial="faint" :curves="[{ amp: 0.5 }]" :obs="$clicks === 3" title="Prediction" :w="262" :h="100" />
      <div class="ex-v">50%</div>
    </div>
    <div v-if="$clicks >= 4" class="ex-c">
      <div class="ex-h">Actual Measurement</div>
      <P4Ring :k="2" empty :q-hot="$clicks >= 5" title="Measurement" :w="262" :h="100" />
      <div class="ex-v" :class="{ hot: $clicks >= 5 }">?</div>
    </div>
  </div>
  <div class="ex-msg">
    <span v-if="$clicks === 3">Both hypotheses fit all the available data.</span>
    <span v-else-if="$clicks === 5" class="c-learned">Can more computation fill in the missing measurement?</span>
  </div>
</template>

<style>
.ex-list { list-style: none; padding: 0; margin: 90px auto 0; width: 520px; font-size: 26px; font-weight: 700; color: var(--navy); }
.ex-list li { padding: 10px 0 10px 18px; border-left: 4px solid var(--blue); margin: 14px 0; }
.ex-top { display: flex; justify-content: center; }
.ex-cap { text-align: center; font-size: 15px; font-weight: 700; color: var(--navy); margin-top: 6px; }
.ex-cols { display: flex; justify-content: center; gap: 30px; margin-top: 6px; }
.ex-c { display: flex; flex-direction: column; align-items: center; transition: opacity var(--t-fast); }
.ex-h { font-size: 15.5px; font-weight: 800; color: var(--navy); }
.ex-d { font-size: 13px; color: var(--fg-muted); margin-bottom: 3px; }
.ex-v { font-size: 22px; font-weight: 800; color: var(--c-learned); margin-top: 1px; line-height: 1.2; }
.ex-v.hot { color: var(--c-learned); }
.ex-c:nth-child(3) .ex-v:not(.hot) { color: var(--c-prior); }
.ex-msg { text-align: center; font-size: 19px; font-weight: 700; color: var(--navy); margin-top: 4px; }
</style>

<!--
AI에 무한한 계산 능력을 줬다고 가정해 보겠습니다.

[click]
완벽한 수치해법도 줍니다.

[click]
그리고 지금까지 얻은 모든 실험 데이터도 줍니다.

[click]
지금까지는 고리를 따라 온도가 한 번 오르내리도록 해 두고(sin x), 모든 위치의 온도 변화를 빠짐없이 관측했습니다.
- 세로축은 주변 온도와의 차이입니다. 가설 A는 이웃끼리 열을 주고받는다는 것, 열확산입니다. 가설 B는 앞에서 본 Newton 냉각을 각 지점에 독립적으로 적용한 것, 국소 냉각입니다.
- 각각의 계수를 맞추면 두 설명이 지금까지 모든 위치와 시각에서 같은 예측을 냅니다. 둘 다 같은 시간 뒤 50%가 남는다고 말합니다. 이 시각을 기억해 두죠.

[click]
이번에는 처음 진폭을 유지한 채 고리를 따라 **두 번** 오르내리게 하고(sin 2x), 똑같은 시간이 지난 뒤를 보겠습니다. 열확산은 파수가 두 배라 감쇠율이 네 배가 됩니다. 그래서 절반을 네 번 곱한 **6.25%**가 남습니다. 각 점이 주변과 독립적으로 식는다면 여전히 **50%**가 남습니다.

[click]
둘 다 계산한 값입니다. 오른쪽 빈칸에는 실제 센서가 읽은 값을 써야 합니다. **계산을 더 오래 돌리는 것만으로 이 물음표를 채울 수 있을까요?**
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 8
---

# AI and Experimentation

<p class="subtitle">The Limits of Computation</p>

<ul v-if="$clicks <= 5" class="ae-list">
  <li v-for="(it, i) in ['Generate hypotheses', 'Derive predictions', 'Run simulations', 'Design experiments', 'Control experimental equipment', 'Analyze measurements']" :key="it" class="fade" :class="{ off: $clicks < i }">{{ it }}</li>
</ul>
<div v-else-if="$clicks === 6" class="ae-cyc">
  <svg viewBox="0 0 760 300" width="760" height="300">
    <defs><marker id="ae-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--fg-muted)" /></marker></defs>
    <rect x="40" y="105" width="190" height="90" rx="8" fill="#fff" stroke="var(--navy)" stroke-width="2" />
    <text x="135" y="160" text-anchor="middle" class="ae-t">AI</text>
    <rect x="510" y="105" width="210" height="90" rx="8" fill="color-mix(in srgb, var(--c-learned) 8%, white)" stroke="var(--c-learned)" stroke-width="2.5" />
    <text x="615" y="158" text-anchor="middle" class="ae-t pw">Physical World</text>
    <path d="M135,100 C135,40 615,40 615,98" fill="none" stroke="var(--fg-muted)" stroke-width="2.2" marker-end="url(#ae-a)" />
    <path d="M615,200 C615,262 135,262 135,202" fill="none" stroke="var(--fg-muted)" stroke-width="2.2" marker-end="url(#ae-a)" />
    <text x="375" y="40" text-anchor="middle" class="ae-l">Experimental Design</text>
    <text x="375" y="282" text-anchor="middle" class="ae-l">Measurement</text>
  </svg>
</div>
<div v-else class="ae-fin">
  <div class="ae-key">No amount of computation can replace new empirical evidence.</div>
  <div class="ae-q fade" :class="{ off: $clicks < 8 }">What if AI could decide what to measure next?</div>
</div>

<Src><a href="https://doi.org/10.1038/srep25890" target="_blank">Wigley et al., Sci. Rep. 2016</a></Src>

<style>
.ae-list { list-style: none; padding: 0; margin: 26px auto 0; width: 480px; font-size: 23px; font-weight: 700; color: var(--navy); }
.ae-list li { padding: 6px 0 6px 18px; border-left: 4px solid var(--blue); margin: 10px 0; }
.ae-cyc { display: flex; justify-content: center; margin-top: 30px; }
.ae-t { font-size: 28px; font-weight: 800; fill: var(--navy); }
.ae-t.pw { fill: var(--c-learned); font-size: 25px; }
.ae-l { font-size: 18px; font-weight: 700; fill: var(--fg-muted); }
.ae-fin { display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 340px; text-align: center; }
.ae-key { font-size: 30px; font-weight: 800; color: var(--navy); max-width: 760px; line-height: 1.3; }
.ae-q { font-size: 22px; font-weight: 600; color: var(--c-focus); margin-top: 30px; }
</style>

<!--
AI가 할 수 있는 일을 하나씩 늘려 보겠습니다. 먼저 가설을 제안할 수 있습니다.

[click]
그 가설에서 예측을 유도할 수 있습니다.

[click]
시뮬레이션을 돌릴 수 있습니다.

[click]
두 가설을 가려낼 실험을 설계할 수 있습니다.

[click]
실험 장비를 제어하는 일도 자동화할 수 있습니다.

[click]
측정 결과를 분석하는 일도 마찬가지입니다. 실제로 초저온 원자 실험에서는 머신러닝이 실험 결과를 받아 다음 실험 조건을 조정한 사례가 있습니다.

[click]
이 과정을 전부 자동화하더라도 아래쪽 화살표를 따라가 보세요. AI가 실험을 설계해 내보내도, 새 측정값은 여전히 **실제 물리계**에서 돌아옵니다.

[click]
기존 증거로 두 설명을 구별할 수 없을 때, 계산만 늘려서는 둘을 가를 새 증거가 생기지 않습니다. 어떤 계산도 새로운 경험적 증거를 대신할 수 없습니다.

[click]
그렇다면 AI에게 다음에 무슨 일이 일어날지와 함께, **다음에 무엇을 측정할지**도 정하게 하면 어떨까요?
-->

---
section: Part 4 · A Physics Foundation Model Is Impossible
clicks: 1
---

# Beyond Simulation

<p class="subtitle">Towards Scientific Discovery <span class="rv">Research Vision</span></p>

<div class="bs-cols">
  <div class="bs-c">
    <div class="bs-h">Current Evidence</div>
    <P4Ring :k="1" initial="solid" title="Initial Temperature" tex="\sin x" :w="300" :h="70" />
    <div class="bs-ar">↓</div>
    <P4Ring :k="1" initial="faint" :curves="[{ amp: 0.5 }, { amp: 0.5, dash: true }]" title="Predictions" :w="300" :h="100" />
    <div class="bs-cap">Both models predict the same decay.</div>
  </div>
  <div class="bs-c fade" :class="{ off: $clicks < 1 }">
    <div class="bs-h c-focus">Proposed Experiment</div>
    <P4Ring :k="2" initial="solid" title="Initial Temperature" tex="\sin 2x" :w="300" :h="70" />
    <div class="bs-ar">↓</div>
    <P4Ring :k="2" initial="faint" :curves="[{ amp: 0.0625, label: '6.25%', lx: Math.PI, dy: 15 }, { amp: 0.5, dash: true, label: '50%' }]" title="Predictions" :w="300" :h="100" />
    <div class="bs-cap">The two predictions separate.</div>
  </div>
</div>
<div class="bs-leg"><span><i></i>Thermal diffusion</span><span><i class="bs-dash"></i>Local cooling</span></div>

<div class="bs-msg fade" :class="{ off: $clicks < 1 }">
  <div class="bs-strong">Double the spatial frequency. Measure the amplitude after the same interval.</div>
  <div>Diffusion leaves 6.25% of the initial amplitude. Local cooling leaves 50%.</div>
</div>

<style>
.rv { margin-left: 10px; font-size: 11px; font-weight: 700; color: var(--c-focus); border: 1px solid currentColor; border-radius: 3px; padding: 0 5px; text-transform: uppercase; vertical-align: 1px; }
.bs-cols { display: flex; justify-content: center; gap: 70px; margin-top: 0; }
.bs-c { display: flex; flex-direction: column; align-items: center; }
.bs-h { font-size: 17px; font-weight: 800; color: var(--navy); margin-bottom: 3px; }
.bs-ar { color: var(--fg-muted); line-height: 1.1; font-size: 15px; }
.bs-cap { font-size: 15px; font-weight: 700; color: var(--navy); margin-top: 2px; }
.bs-leg { display: flex; justify-content: center; gap: 26px; font-size: 13.5px; color: var(--fg-muted); margin-top: 4px; }
.bs-leg i { display: inline-block; width: 24px; height: 0; border-top: 2.6px solid var(--c-learned); margin-right: 6px; vertical-align: 4px; }
.bs-leg i.bs-dash { border-top-style: dashed; }
.bs-msg { text-align: center; font-size: 16px; color: var(--fg); margin-top: 6px; line-height: 1.45; }
.bs-msg .bs-strong { font-weight: 800; color: var(--navy); font-size: 18px; }
</style>

<!--
방금은 제가 고리의 초기 온도 분포를 바꿨습니다. 이번에는 모델이 먼저 이렇게 제안한다고 상상해 보죠. 이건 연구 비전입니다.
- "지금 조건에서는 두 설명 모두 50%를 예측합니다." 왼쪽처럼 실선과 점선이 겹칩니다.

[click]
- "처음에 물결을 두 번 만들고, 같은 시간이 지난 뒤 진폭을 재 주세요. 그러면 열확산은 6.25%, 국소 냉각은 50%를 예측합니다."
- 이렇게 측정만 제안하는 게 아니라 **왜 그 측정이 두 설명을 구별하는 데 도움이 되는지**까지 제시하는 모델이 제가 생각하는 다음 단계입니다.
-->

---
section: Closing · Beyond Prediction
clicks: 3
---

# From Simulation to Discovery

<table v-if="$clicks <= 2" class="ptab sd-tab">
  <thead><tr><th>Approach</th><th>What we provide</th><th>What AI learns or explores</th></tr></thead>
  <tbody>
    <tr><td class="ap">PINN (forward problem)</td><td>Governing equations, initial conditions, boundary conditions</td><td>A solution to one problem</td></tr>
    <tr><td class="ap">Neural Operator</td><td>Input and output function pairs</td><td>A map from inputs to solutions</td></tr>
    <tr><td class="ap">MeshGraphNets</td><td>Meshes and simulation trajectories</td><td>Local rules for updating the state</td></tr>
    <tr v-show="$clicks >= 1"><td class="ap">Physics Foundation Model</td><td>Trajectories across physical systems</td><td>Dynamics and transferable features</td></tr>
    <tr v-show="$clicks >= 2"><td class="ap">Future AI Scientist <span class="rv">Research Vision</span></td><td>Observations and access to experiments</td><td>Physical quantities, candidate models, and experiments to test them</td></tr>
  </tbody>
</table>
<template v-else>
  <div class="sd-figs">
    <div class="sd-l">
      <P4Spins :cell="13" />
      <div class="figcap">Ordered spin configuration (Part 3)</div>
    </div>
    <div class="sd-r">
      <div class="sd-row">
        <P4Ring :k="1" initial="solid" title="Initial" tex="\sin x" :w="180" :h="74" />
        <span class="sd-ar">→</span>
        <P4Ring :k="1" initial="faint" :curves="[{ amp: 0.5 }, { amp: 0.5, dash: true }]" title="Predictions agree" :w="200" :h="74" />
      </div>
      <div class="sd-row">
        <P4Ring :k="2" initial="solid" title="Initial" tex="\sin 2x" :w="180" :h="74" />
        <span class="sd-ar">→</span>
        <P4Ring :k="2" initial="faint" :curves="[{ amp: 0.0625, label: '6.25%', lx: Math.PI, dy: 15 }, { amp: 0.5, dash: true, label: '50%' }]" title="Predictions diverge" :w="200" :h="74" />
      </div>
      <div class="figcap">Thermal diffusion (solid) vs. local cooling (dashed), Part 4</div>
    </div>
  </div>
  <div class="sd-q">Has AI Learned Physics, or Just Its Outcomes?</div>
</template>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a> · <a href="https://jmlr.org/papers/v24/21-1524.html" target="_blank">Kovachki et al., JMLR 2023</a> · <a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a> · <a href="https://proceedings.mlr.press/v306/mccabe26a.html" target="_blank">McCabe et al., ICML 2026</a> · <a href="https://arxiv.org/abs/2502.01739" target="_blank">Manning-Coe et al., arXiv 2025</a></Src>

<style>
.sd-tab { font-size: 16px; margin-top: 10px; }
.sd-tab th { font-size: 15px; }
.sd-tab td { padding: 10px 10px; vertical-align: top; }
.sd-tab td.ap { font-weight: 700; color: var(--navy); width: 250px; }
.rv { margin-left: 6px; font-size: 10px; font-weight: 700; color: var(--c-focus); border: 1px solid currentColor; border-radius: 3px; padding: 0 4px; text-transform: uppercase; vertical-align: 2px; white-space: nowrap; }
.sd-figs { display: flex; justify-content: center; align-items: center; gap: 60px; margin-top: 18px; }
.sd-l, .sd-r { display: flex; flex-direction: column; align-items: center; gap: 4px; }
.sd-row { display: flex; align-items: center; gap: 8px; }
.sd-ar { font-size: 20px; color: var(--fg-muted); }
.sd-q { text-align: center; margin-top: 26px; font-size: 30px; font-weight: 800; color: var(--navy); }
</style>

<!--
처음엔 방정식과 초기·경계 조건을 주고 문제 하나의 해를 구했습니다. PINN입니다. Neural operator에는 입력과 출력 함수 쌍을 줘서 입력에서 해로 가는 사상을 배우게 했고, MeshGraphNets에는 메시와 시뮬레이션 궤적을 주고 상태를 갱신하는 국소 규칙을 배우게 했습니다.

[click]
Walrus 같은 physics foundation model에서는 여러 물리계의 궤적을 한 모델에 보여 주고 무엇이 다른 계로 옮겨 가는지 봤습니다.

[click]
표 맨 아래에는 미래의 AI scientist를 놓았습니다. 관측과 실험 접근권을 주면, 모델이 어떤 물리량을 볼지, 어떤 가설을 세울지, 둘을 가려낼 실험은 뭔지까지 제안하는 미래입니다.

[click]
오늘 두 장면을 같이 기억해 주시면 좋겠습니다. 왼쪽은 Part 3의 정렬된 스핀 배치입니다. 에너지를 알려 주지 않았는데도 모델 안에서 에너지와 함께 변하는 신호가 나타났습니다. 오른쪽은 Part 4입니다. 지금 조건에서는 열확산과 국소 냉각의 예측이 완벽하게 겹쳐서, 온도를 다 맞히고도 어느 설명이 맞는지 알 수 없었습니다. 물결을 두 번 만드는 새 실험에서야 두 예측이 갈라졌습니다.

그래서 처음 질문으로 돌아가겠습니다. **AI는 물리를 배운 걸까요, 아니면 그 결과를 예측하는 법을 배운 걸까요?** 여러분이 지금 이 둘을 구별하려고 어떤 증거를 떠올리셨는지가 궁금합니다.
-->

---
layout: part
clicks: 1
---

<div class="fq">
  <div>Could AI develop its own mathematical language for physics?</div>
  <div class="fade" :class="{ off: $clicks < 1 }">And could it use that language to predict a phenomenon humanity has never observed?</div>
</div>

<style>
.fq { display: flex; flex-direction: column; gap: 34px; max-width: 820px; font-size: 34px; font-weight: 700; color: var(--navy); line-height: 1.3; }
</style>

<!--
마지막으로 두 가지 질문을 남기겠습니다. **AI가 물리 현상을 설명하기 위한 자신만의 수학적 언어를 만들어 낼 수 있을까요?**

[click]
*[잠시 멈춘 뒤]* **그리고 그 언어로 인류가 아직 한 번도 관측하지 못한 현상을 예측할 수 있을까요?**

들어 주셔서 감사합니다.
-->
