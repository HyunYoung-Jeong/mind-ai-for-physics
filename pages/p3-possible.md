---
layout: part
---

<div class="pt-title"><span class="pt-no">Part 3.</span> A Physics Foundation Model Is Possible</div>
<div class="pt-q">What if neural networks are already learning more physics than we can see?</div>
<div class="pt-flow"><span>Grokking</span><span class="p3-ar">→</span><span>Hidden Breakthroughs</span><span class="p3-ar">→</span><span>Open Discussion</span></div>

<!--
이제부터는 같은 질문에 대해 두 입장을 차례로 취해 보겠습니다. 먼저 **가능하다**는 쪽에서 생각해 보죠.

우리가 찾는 물리적 구조가 모델 안에 이미 생겼는데, 우리가 보는 지표에 잘 드러나지 않고 있다면 어떨까요? 학습이 진행되는 동안 무슨 일이 일어나는지 살펴보겠습니다. Grokking에서 시작해서 hidden breakthroughs를 거쳐, 마지막에 같이 이야기해 볼 질문으로 가겠습니다.
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Training Dynamics

<p class="subtitle">From Trained Models to the Learning Process</p>

<div class="td-grp" :class="{ 'p3-small': $clicks >= 2 }">
  <div class="td-col">
    <div class="td-m">Transfer</div>
    <div class="td-img" style="width: 250px">
      <FigFocus src="/figures/p3/rti-fig8b.png" alt="Mukhopadhyay et al. Fig. 8(b): zero-shot transfer to tank experiments" :aspect="1075/860"
        :boxes="[{ x: 0, y: 87, w: 100, h: 13, at: 1, label: 'Physical time' }]" />
    </div>
    <div class="td-q">What transfers?</div>
  </div>
  <div class="td-col">
    <div class="td-m">Steering</div>
    <div class="td-img" style="width: 247px"><img src="/figures/p3/steering-increased.png" alt="Fear et al. Fig. 6 (right), increased steering: spiral patterns"></div>
    <div class="td-q">What can we control?</div>
  </div>
  <div class="td-col">
    <div class="td-m">Probing</div>
    <div class="td-img" style="width: 182px"><img src="/figures/p3/probes-sim56-step80.png" alt="Rosenfeld and Sonnewald Fig. 4: Simulation 56, step 80, feature 8245"></div>
    <div class="td-q">What can we interpret?</div>
  </div>
</div>

<div class="key td-key fade" :class="{ off: $clicks >= 2 }">All three studies examine trained models.</div>

<div class="td-link fade" :class="{ off: $clicks < 2 }" />
<div class="td-axis fade" :class="{ off: $clicks < 2 }"><P3Axis :back="$clicks >= 3" /></div>

<div class="qframe td-qq fade" :class="{ off: $clicks < 3 }">When do these abilities emerge during training?</div>

<Src><a href="https://arxiv.org/abs/2606.01470" target="_blank">Mukhopadhyay et al., arXiv 2026</a> · <a href="https://arxiv.org/abs/2511.20798" target="_blank">Fear et al., arXiv 2025</a> · <a href="https://arxiv.org/abs/2606.11657" target="_blank">Rosenfeld &amp; Sonnewald, arXiv 2026</a></Src>

<style>
.td-grp { position: absolute; left: 124px; top: 112px; display: flex; gap: 24px; transform-origin: 0 0; transition: transform var(--t-slow, .6s) var(--ease, ease); }
.td-grp.p3-small { transform: translate(489px, -4px) scale(0.42); }
.td-col { display: flex; flex-direction: column; align-items: center; justify-content: flex-end; }
.td-m { font-size: 17px; font-weight: 700; color: var(--blue); margin-bottom: 4px; }
.td-img { height: 200px; display: flex; align-items: flex-end; }
.td-img img { width: 100%; display: block; }
.td-q { margin-top: 8px; font-size: 16px; color: var(--fg-muted); font-style: italic; }
.td-key { position: absolute; left: 124px; top: 400px; }
.td-link { position: absolute; left: 766px; top: 222px; height: 70px; border-left: 2px dashed var(--grid); }
.td-axis { position: absolute; left: 40px; top: 262px; width: 900px; }
.td-qq { position: absolute; left: 230px; right: 230px; top: 440px; font-size: 19px; }
</style>

<!--
방금 세 연구는 무엇이 다른 계로 옮겨 갔는지(Transfer), 무엇을 바꿀 수 있는지(Steering), 무엇을 읽어 낼 수 있는지(Probing)를 물었습니다. 세 연구가 본 건 모두 **학습을 마친 모델**입니다.

[click]
왼쪽 수조 그래프의 가로축을 보세요. 물리적 시간입니다. 오른쪽으로 가면 물이 점점 섞입니다.

[click]
이제 가로축을 바꾸겠습니다. 이 축에서 오른쪽으로 갈수록 달라지는 건 **모델이 얼마나 학습했는가**입니다. 초기화된 θ₀에서 시작해 학습을 마친 θ_N까지 가는 거죠. 지금까지 본 세 연구는 모두 맨 끝 θ_N 하나만 본 셈입니다.

[click]
그럼 그 앞의 체크포인트로 거슬러 가 보면 어떨까요? 같은 수조의 첫 두 장을 학습 초반, 중간, 마지막에 저장한 모델에 각각 넣어 보면, 언제부터 실험과 비슷한 성장률을 예측하기 시작했는지 물을 수 있습니다. 이런 능력은 학습 중 언제 생겨날까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Grokking

<p class="subtitle">Delayed Generalization</p>

<div class="gk-fig">
  <FigFocus src="/figures/p3/grokking-fig1-left.png" alt="Power et al. Fig. 1 (left): train and validation accuracy for modular division" :aspect="710/555"
    :covers="[{ x: 63.7, y: 7.6, w: 35.4, h: 77, until: 2 }]"
    :boxes="[
      { x: 40.5, y: 8.5, w: 23.2, h: 6.5, at: 0, label: 'Training accuracy ≈ 100%' },
      { x: 11.5, y: 77.5, w: 52.2, h: 6, at: 1, label: 'Validation accuracy ≈ 1%' },
    ]" />
  <svg class="gk-ov" viewBox="0 0 710 555">
    <defs>
      <marker id="gk-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10Z" fill="var(--c-focus)" /></marker>
    </defs>
    <rect v-if="$clicks >= 3" x="316" y="42" width="232" height="427" fill="var(--c-focus)" fill-opacity="0.13" />
    <g v-if="$clicks >= 2">
      <line x1="316" y1="42" x2="316" y2="469" class="gk-dl" />
      <line x1="548" y1="42" x2="548" y2="469" class="gk-dl" />
      <line x1="322" y1="250" x2="542" y2="250" stroke="var(--c-focus)" stroke-width="2.5" marker-start="url(#gk-ar)" marker-end="url(#gk-ar)" />
    </g>
  </svg>
</div>

<div class="gk-txt">
  <div v-if="$clicks === 2" class="key">Generalization emerges long after the model has fit the training data.</div>
  <div v-else-if="$clicks >= 3" class="qframe">What was happening inside the network during this period?</div>
</div>

<Src><a href="https://arxiv.org/abs/2201.02177" target="_blank">Power et al., arXiv 2022</a></Src>

<style>
.gk-fig { position: relative; width: 440px; margin: 0 auto; }
.gk-ov { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.gk-dl { stroke: var(--c-focus); stroke-width: 2; stroke-dasharray: 7 5; }
.gk-txt { position: absolute; left: 40px; right: 40px; top: 452px; display: flex; justify-content: center; }
.gk-txt .key { font-size: 19px; }
.gk-txt .qframe { font-size: 18px; }
</style>

<!--
이건 모듈러 나눗셈 문제입니다. 지금 보이는 구간에서 훈련 정확도는 거의 100%입니다.

[click]
그런데 검증 정확도는 1% 근처입니다. 여러분이라면 여기서 학습을 더 돌리시겠어요?

[click]
뒤쪽을 열어 보죠. 훈련 문제를 다 맞힌 뒤에도 한참을 더 지나서야 처음 보는 문제의 정확도가 올라갑니다. 이렇게 일반화가 뒤늦게 나타나는 현상을 **grokking**이라고 합니다.

[click]
제일 궁금한 부분은 두 점선 사이, 색칠한 구간입니다. 겉으로는 달라지는 게 거의 없어 보이는데, 신경망 안에서도 그랬을까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Grokking Dynamics

<p class="subtitle">Hidden Progress During Training</p>

<div class="gd-wrap fade" :class="{ dimmed: $clicks >= 3 }">
  <div class="gd-left">
    <div class="gd-lbl">Modular Addition</div>
    <div class="gd-fig">
      <FigFocus :src="$clicks < 1 ? '/figures/p3/grokking-fig7-nogreen.png' : '/figures/p3/grokking-fig7-restricted.png'"
        alt="Nanda et al. Fig. 7 (top right): train, test and restricted loss for modular addition" :aspect="1070/616"
        :covers="[{ x: 30, y: 0, w: 42, h: 11, until: 1 }, { x: 64, y: 47.8, w: 23.4, h: 8, until: 1 }]" />
      <svg class="gd-ov" viewBox="0 0 1070 616">
        <rect v-if="$clicks >= 2" x="174" y="68" width="223" height="420" fill="var(--c-focus)" fill-opacity="0.14" />
      </svg>
    </div>
  </div>
  <div class="gd-right">
    <div v-if="$clicks === 1" class="gd-def">
      <div class="gd-h">Restricted Loss</div>
      <div>Loss computed using only the key Fourier components.</div>
    </div>
    <div v-else-if="$clicks === 2" class="key">Internal progress can precede observable generalization.</div>
  </div>
</div>

<div class="gd-q fade" :class="{ off: $clicks < 3 }">If neural networks can discover mathematical structure, can they also discover physical structure?</div>

<Src><a href="https://openreview.net/forum?id=9XFSbDPmdW" target="_blank">Nanda et al., ICLR 2023</a></Src>

<style>
.gd-wrap { display: flex; align-items: center; gap: 28px; margin-top: 4px; }
.gd-left { width: 590px; flex: none; }
.gd-lbl { font-size: 14px; font-weight: 700; color: var(--fg-muted); text-transform: uppercase; letter-spacing: .03em; margin-left: 10px; }
.gd-fig { position: relative; }
.gd-ov { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.gd-right { flex: 1; font-size: 17px; }
.gd-def { border-left: 4px solid var(--c-physics); padding: 4px 0 4px 14px; line-height: 1.45; }
.gd-h { font-weight: 700; color: var(--c-physics); font-size: 19px; margin-bottom: 4px; }
.gd-q { position: absolute; left: 110px; right: 110px; top: 210px; text-align: center; font-size: 27px; font-weight: 700; color: var(--navy); line-height: 1.35; background: rgba(255, 255, 255, .9); padding: 18px 10px; }
</style>

<!--
이번에는 사전 영상에서 본 모듈러 **덧셈** 실험입니다. 파란 훈련 손실이 충분히 낮아진 뒤에도 빨간 테스트 손실은 한동안 높습니다.

[click]
연구진은 마지막 모델이 계산에 쓰는 핵심 Fourier 성분을 알아낸 다음, 과거의 각 체크포인트에서 그 성분만 남겨 손실을 다시 계산했습니다. 그게 초록색 **restricted loss**입니다.

[click]
색칠한 두 점선 사이를 보면 빨간 선보다 초록색 선이 먼저 내려갑니다. 나중에 답을 구할 때 쓰는 구조가 학습되는 과정을 이 지표가 먼저 포착한 겁니다. 겉으로 보이는 일반화보다 내부의 진전이 앞설 수 있다는 거죠.

[click]
신경망이 수학적 구조를 찾아낼 수 있다면, 물리적 구조도 찾아낼 수 있을까요? 물리 문제에서는 어떤 양을 찾아보면 좋을까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 5
---

# Ising Model

<p class="subtitle">Phase Classification</p>

<div class="is-spins" :class="{ 'p3-small': $clicks >= 3 }">
  <P3Spins :pairs="$clicks === 1 || $clicks === 2" :bounds="$clicks === 2" :labels="$clicks === 2" :phase-only="$clicks >= 3" />
</div>

<div class="is-bot">
  <div v-if="$clicks === 0" class="qframe">Which configuration has lower energy?</div>
  <div v-else-if="$clicks <= 2" class="is-eq">
    <Tex display e="\boxed{E=-J\sum_{\langle i,j\rangle}s_i s_j}\qquad s_i\in\{-1,+1\},\quad J>0" />
    <table class="ptab is-tab">
      <thead><tr><th class="c">Aligned</th><th class="c">Anti-aligned</th></tr></thead>
      <tbody>
        <tr><td class="c"><Tex e="\uparrow\uparrow" /></td><td class="c"><Tex e="\uparrow\downarrow" /></td></tr>
        <tr><td class="c"><Tex e="-J" /></td><td class="c"><Tex e="+J" /></td></tr>
      </tbody>
    </table>
  </div>
</div>

<div class="is-task fade" :class="{ off: $clicks < 3 }">
  <div class="is-pipe"><span class="p3-bx">Spin Configuration</span><span class="p3-ar">→</span><span class="p3-bx p3-cnn">CNN</span><span class="p3-ar">→</span><span class="p3-bx">Ordered / Disordered</span></div>
  <div class="is-no fade" :class="{ off: $clicks < 4 }">No temperature. No energy labels. No Hamiltonian.</div>
  <div class="qframe is-q fade" :class="{ off: $clicks < 5 }">Can the network discover energy on its own?</div>
</div>

<Src><a href="https://arxiv.org/abs/2502.01739" target="_blank">Manning-Coe et al., arXiv 2025</a></Src>

<style>
.is-spins { position: absolute; left: 250px; top: 96px; width: 480px; transform-origin: 0 0; transition: transform var(--t-slow, .6s) var(--ease, ease); }
.is-spins.p3-small { transform: translate(-210px, 90px) scale(0.82); }
.is-bot { position: absolute; left: 40px; right: 40px; top: 374px; display: flex; justify-content: center; }
.is-eq { display: flex; align-items: center; gap: 36px; font-size: 1.0em; }
.is-eq .katex-display { margin: 0; }
.is-tab { width: auto; font-size: 15px; }
.is-tab td, .is-tab th { padding: 2px 16px; }
.is-task { position: absolute; left: 470px; right: 40px; top: 200px; display: flex; flex-direction: column; gap: 26px; align-items: center; }
.is-pipe { display: flex; align-items: center; gap: 8px; font-size: 16px; font-weight: 600; }
.is-pipe .p3-bx { border: 1.5px solid var(--navy); border-radius: 4px; padding: 6px 9px; white-space: nowrap; }
.is-pipe .p3-bx.p3-cnn { background: color-mix(in srgb, var(--c-learned) 12%, white); border-color: var(--c-learned); color: var(--c-learned); }
.is-pipe .p3-ar { color: var(--fg-muted); }
.is-no { font-size: 18px; color: var(--fg-muted); }
.is-q { font-size: 19px; }
</style>

<!--
흑백 두 색은 서로 반대인 스핀 방향입니다. A와 B, 이 두 배열 중 어느 쪽의 에너지가 더 낮아 보이세요?

[click]
여기서는 이웃한 두 칸의 방향이 같으면 에너지에 -J, 다르면 +J를 더합니다. 표시한 칸처럼, 같은 색 두 칸은 -J, 다른 색 두 칸은 +J입니다.

[click]
그래서 검은색 칸이 총 몇 개인지보다 **서로 다른 색이 맞닿은 곳**을 세는 게 중요합니다. 그 경계를 표시해 보면, 반대 방향인 이웃 쌍이 A에는 62개, B에는 222개 있습니다. 따라서 A의 에너지가 더 낮습니다. A는 낮은 온도의 질서상, B는 높은 온도의 무질서상입니다.

[click]
이제 식과 숫자를 치우겠습니다. CNN에는 배열을 주고, 정답으로 질서상인지 무질서상인지만 알려 줍니다.

[click]
온도도, 에너지 라벨도, 이 식도 주지 않습니다.

[click]
이 상태에서, 모델 안에 에너지 정보가 스스로 생길까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Grokking in the Ising Model

<p class="subtitle">Learning Energy from Spin Configurations</p>

<div v-if="$clicks === 0" class="gi-acc">
  <div class="gi-fig">
    <FigFocus src="/figures/p3/ising-fig2a-accuracy.png" alt="Manning-Coe et al. Fig. 2(a): train and test accuracy of Ising phase classification" :aspect="1060/716"
      :boxes="[{ x: 17, y: 5, w: 33, h: 45, at: 0 }]" />
  </div>
  <div class="gi-leg">
    <div><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="#e8102e" stroke-width="3" stroke-dasharray="7 4" /></svg> Train · dashed</div>
    <div><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="#e8102e" stroke-width="3" /></svg> Test · solid</div>
    <div class="gi-note">Colour: initial weight scale</div>
  </div>
</div>
<div v-if="$clicks === 0" class="key gi-key">Grokking also occurs in physical systems.</div>

<div v-if="$clicks >= 1" class="gi-sc">
  <div class="gi-tt"><span class="p3-g">Grokking</span><span class="p3-s fade" :class="{ off: $clicks < 2 }">Steady Learning</span></div>
  <FigFocus src="/figures/p3/ising-fig3ab.png" alt="Manning-Coe et al. Fig. 3(a–b): neuron pre-activation versus normalized energy" :aspect="1685/540"
    :covers="[{ x: 50, y: 0, w: 50, h: 100, until: 2 }]"
    :boxes="[{ x: 15, y: 89, w: 26, h: 11, at: 1 }, { x: 0.5, y: 8, w: 4.2, h: 60, at: 1 }]" />
  <div class="figcap">Each point = one input configuration · y: pre-activation of one last-layer neuron</div>
</div>

<div v-if="$clicks >= 3" class="gi-take">
  <Tex display e="E=-J\sum_{\langle i,j\rangle}s_i s_j" />
  <div class="key"><span class="c-focus">Both models</span> developed internal representations strongly correlated with energy.</div>
</div>

<Src><a href="https://arxiv.org/abs/2502.01739" target="_blank">Manning-Coe et al., arXiv 2025</a></Src>

<style>
.gi-acc { display: flex; align-items: center; justify-content: center; gap: 26px; margin-top: 2px; }
.gi-fig { width: 500px; }
.gi-leg { display: flex; flex-direction: column; gap: 10px; font-size: 16px; font-weight: 600; }
.gi-leg svg { vertical-align: middle; margin-right: 6px; }
.gi-note { font-size: 13.5px; font-weight: 400; color: var(--fg-muted); }
.gi-key { position: absolute; left: 240px; top: 452px; }
.gi-sc { width: 760px; margin: 0 auto; }
.gi-tt { display: flex; font-size: 17px; font-weight: 700; margin-bottom: 2px; }
.gi-tt span { width: 50%; text-align: center; }
.gi-tt .p3-g { color: #e8102e; }
.gi-tt .p3-s { color: #1a2fe0; }
.gi-take { display: flex; align-items: center; justify-content: center; gap: 30px; margin-top: 4px; }
.gi-take .katex-display { margin: 0; }
.gi-take .key { font-size: 18px; }
</style>

<!--
먼저 진한 빨간색 두 선을 보세요. 훈련 정확도인 점선이 먼저 올라가고, 테스트 정확도인 실선은 한참 뒤에 따라옵니다. 색은 초기 가중치 크기를 나타냅니다. 이 물리 문제에서도 grokking이 관찰됩니다.

[click]
이제 점 하나가 스핀 배열 하나입니다. 가로축은 우리가 식으로 계산한 에너지이고, 세로축은 마지막 층 뉴런 하나가 활성화 함수를 통과하기 전의 값입니다. 왼쪽, grokking이 일어난 모델은 거의 한 줄로 오른쪽 위로 올라갑니다.

[click]
오른쪽은 **서서히 학습한 모델**입니다. 이쪽은 오른쪽 아래로 기울지만, 역시 거의 선을 이룹니다.

[click]
그러니까 두 모델 모두 에너지와 강하게 연결된 내부 표현을 만들었습니다. 그런데 뉴런 하나로 에너지를 꽤 잘 읽어 낼 수 있다는 것만으로, 모델이 분류할 때 실제로 그 정보를 썼는지도 알 수 있을까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 5
---

# The Emergence of Physical Representations

<p class="subtitle">From Representation to Generalization</p>

<div v-if="$clicks <= 1" class="em-cmp">
  <div class="em-col">
    <div class="figlbl">Modular Addition</div>
    <div class="em-fig" style="width: 410px">
      <img src="/figures/p3/grokking-fig7-restricted.png" alt="Nanda et al. Fig. 7 (top right): restricted loss">
      <svg viewBox="0 0 1070 616"><rect x="174" y="68" width="223" height="420" fill="var(--c-focus)" fill-opacity="0.14" /></svg>
    </div>
    <div class="em-cap">Fourier representation</div>
  </div>
  <div class="em-col">
    <div class="figlbl">Ising Model</div>
    <div class="em-fig" style="width: 450px">
      <img src="/figures/p3/ising-fig7a.png" alt="Manning-Coe et al. Fig. 7(a): correlation of neuron response with energy during grokking">
      <svg viewBox="0 0 862 340"><rect x="215" y="28" width="129" height="272" fill="var(--c-focus)" fill-opacity="0.14" /></svg>
    </div>
    <div class="em-ep">Epoch</div>
    <div class="em-cap">Energy correlation</div>
  </div>
</div>
<div v-if="$clicks === 1" class="key em-key">The dynamics of representation learning can be task-dependent.</div>

<div v-if="$clicks >= 2" class="em-oq">
  <P3Axis />
  <table class="ptab em-tab">
    <thead><tr><th></th><th>Open Questions</th></tr></thead>
    <tbody :class="{ dimmed: $clicks >= 5 }">
      <tr class="fade"><td><b>Representation</b></td><td>When can we read out energy?</td></tr>
      <tr class="fade" :class="{ off: $clicks < 3 }"><td><b>Utilization</b></td><td>When does the classifier start using it?</td></tr>
      <tr class="fade" :class="{ off: $clicks < 4 }"><td><b>Generalization</b></td><td>When does it generalize to unseen temperatures?</td></tr>
    </tbody>
  </table>
  <div class="em-q fade" :class="{ off: $clicks < 5 }">Can meaningful changes occur even when the loss curve looks smooth?</div>
</div>

<Src><a href="https://openreview.net/forum?id=9XFSbDPmdW" target="_blank">Nanda et al., ICLR 2023</a> · <a href="https://arxiv.org/abs/2502.01739" target="_blank">Manning-Coe et al., arXiv 2025</a></Src>

<style>
.em-cmp { display: flex; justify-content: center; align-items: flex-end; gap: 30px; margin-top: 18px; }
.em-col { display: flex; flex-direction: column; align-items: center; }
.em-fig { position: relative; }
.em-fig img { width: 100%; display: block; }
.em-fig svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.em-ep { font-size: 17px; color: #2a3f5f; margin-top: -2px; }
.em-cap { margin-top: 6px; font-size: 16px; font-weight: 600; color: var(--fg-muted); border-top: 2px solid var(--navy); padding-top: 4px; width: 100%; text-align: center; }
.em-key { position: absolute; left: 190px; top: 440px; }
.em-oq { margin: 0 auto; width: 900px; }
.em-tab { width: 640px; margin: -14px auto 0; font-size: 17px; }
.em-tab td:first-child { width: 170px; color: var(--navy); }
.em-tab tr.off td { border-color: transparent; }
.em-q { text-align: center; font-size: 22px; font-weight: 700; color: var(--navy); margin-top: 18px; }
</style>

<!--
왼쪽 덧셈 실험에선 테스트 손실이 떨어지기 전에 초록색 선이 먼저 움직였습니다. 오른쪽 Ising 실험에서도 비슷한 신호가 보일까요? 점선 사이에서 에너지와 뉴런 반응의 상관을 나타내는 빨간 실선은 거의 평평합니다.

[click]
적어도 이 실험의 이 지표에서는 같은 식의 선행 신호가 뚜렷하지 않았습니다. 표현이 학습되는 양상은 과제에 따라 다를 수 있습니다.

[click]
그래서 학습 축 위에서 세 시점을 따로 물어보고 싶습니다. 먼저, 언제부터 에너지를 읽을 수 있었는지.

[click]
언제부터 분류기가 그 정보를 실제로 썼는지.

[click]
그리고 언제부터 새로운 온도의 배열에도 일반화했는지입니다.

[click]
손실 곡선이 매끈해 보일 때도 의미 있는 변화가 일어날 수 있을까요? 여러 결과를 한 숫자로 평균 내는 과정에서 이런 변화를 놓칠 수도 있지 않을까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 4
---

# Hidden Breakthroughs

<p class="subtitle">What Loss Curves Hide</p>

<div class="hb-ch" :class="{ 'p3-left': $clicks >= 3 }">
  <P3LossCurves :indiv="$clicks >= 1" :hl="$clicks >= 2" />
</div>

<div class="qframe hb-q fade" :class="{ off: $clicks >= 3 }">Is the model learning gradually?</div>

<div class="hb-r fade" :class="{ off: $clicks < 3 }">
  <Tex class="eqc" display e="\boxed{\mathcal L_{\mathrm{total}}=\sum_{k=1}^{K}w_k\mathcal L_k}\qquad \sum_{k=1}^{K}w_k=1" />
  <div class="eqlab"><span><Tex e="\mathcal L_k" /> Mean loss of subpopulation <i>k</i></span><span class="sep">·</span><span><Tex e="w_k" /> Its share</span></div>
  <table class="ptab hb-tab">
    <thead><tr><th>Example</th><th class="r">Value</th></tr></thead>
    <tbody>
      <tr><td>Subpopulation weight</td><td class="r">1%</td></tr>
      <tr><td>Loss reduction in this group</td><td class="r">1.0</td></tr>
      <tr class="fade" :class="{ off: $clicks < 4, hl: $clicks >= 4 }"><td>Aggregate loss reduction</td><td class="r"><b>0.01</b></td></tr>
    </tbody>
  </table>
  <div class="key hb-key fade" :class="{ off: $clicks < 4 }">A smooth loss curve can hide abrupt changes in individual skills.</div>
</div>

<Src><a href="https://iclr.cc/virtual/2026/poster/10008294" target="_blank">Kangaslahti et al., ICLR 2026</a></Src>

<style>
.hb-ch { position: absolute; left: 225px; top: 98px; width: 530px; transform-origin: 0 0; transition: transform var(--t-slow, .6s) var(--ease, ease); }
.hb-ch.p3-left { transform: translate(-190px, 20px) scale(0.86); }
.hb-q { position: absolute; left: 330px; right: 330px; top: 448px; font-size: 18px; }
.hb-r { position: absolute; left: 520px; right: 36px; top: 104px; display: flex; flex-direction: column; gap: 6px; }
.hb-r .eqc { font-size: 0.92em; }
.hb-tab tr.off td { border-color: transparent; }
.hb-tab td, .hb-tab th { padding: 4px 10px; }
.hb-r .katex-display { margin: 0; }
.hb-tab { font-size: 15px; }
.hb-key { font-size: 17px; margin-top: 4px; }
</style>

<!--
이 빨간 평균 손실 곡선만 보면 모델이 조금씩 고르게 좋아진 것처럼 보입니다. 정말 그럴까요?

[click]
뒤에 가려진 개별 곡선을 열어 보겠습니다. 회색 선 하나씩은 어느 순간 뚝 떨어집니다.

[click]
청록색처럼 일찍 떨어지는 것도, 주황색처럼 늦게 떨어지는 것도 있습니다. 그 시점이 서로 달라서 전부 평균을 내면 빨간 선처럼 매끈해질 수 있습니다.

[click]
전체 손실은 각 집단의 평균 손실 L_k에 그 집단의 비중 w_k를 곱해 더한 겁니다. 전체의 1%를 차지하는 문제에서만 손실이 1만큼 줄었다고 해 보죠.

[click]
그 집단에서는 큰 변화지만 전체 평균은 0.01만 내려갑니다. 매끈한 손실 곡선이 개별 능력의 급격한 변화를 가릴 수 있다는 거죠. 그럼 실제 모델에서 비슷한 능력을 쓰는 문제들을 어떻게 찾아서 묶을 수 있을까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 7
---

# Hidden Breakthroughs in Language Models

<p class="subtitle">Learning to Carry</p>

<div class="lc-all fade" :class="{ dimmed: $clicks >= 7 }">
  <div class="lc-add p3-l1" :class="{ 'p3-up': $clicks >= 2 }"><P3Addition a="123" b="214" sum="337" tens :ans="$clicks >= 1" /></div>
  <div class="lc-add p3-l2" :class="{ 'p3-up': $clicks >= 2 }"><P3Addition a="128" b="219" sum="347" tens :ones="$clicks === 1" :carry="$clicks >= 1" :ans="$clicks >= 1" /></div>

  <table v-if="$clicks === 1" class="ptab lc-tab">
    <thead><tr><th class="c">No Carry</th><th class="c">Carry</th></tr></thead>
    <tbody>
      <tr><td class="c"><Tex e="2+1=3" /></td><td class="c"><Tex e="2+1+\htmlClass{tc-learned}{1}=4" /></td></tr>
      <tr><td class="c"><Tex e="123+214=337" /></td><td class="c"><Tex e="128+219=347" /></td></tr>
    </tbody>
  </table>

  <div v-if="$clicks >= 2" class="lc-polca">
    <div class="lc-h">POLCA</div>
    <div class="p3-st">Decompose loss changes</div>
    <div class="p3-dn fade" :class="{ off: $clicks < 3 }">↓</div>
    <div class="p3-st fade" :class="{ off: $clicks < 3 }">Cluster similar learning trajectories</div>
    <div class="p3-dn fade" :class="{ off: $clicks < 4 }">↓</div>
    <div class="p3-st fade" :class="{ off: $clicks < 4 }">Identify shared skills</div>
  </div>

  <div v-if="$clicks >= 2" class="lc-fig">
    <FigFocus src="/figures/p3/polca-fig4f.png" alt="Kangaslahti et al. Fig. 4(f): digit and carry composition of the three POLCA clusters" :aspect="979/705"
      :boxes="[{ x: 70.5, y: 64.5, w: 20.5, h: 6.5, at: 5 }, { x: 14.3, y: 39.5, w: 12.6, h: 41.5, at: [6, 7], label: 'Cluster 1' }]" />
    <div class="key lc-key fade" :class="{ off: $clicks < 6 }"><span class="c-focus">≈90%</span> of tokens in Cluster 1 required carrying.</div>
  </div>
</div>

<div class="lc-q fade" :class="{ off: $clicks < 7 }">What might be hidden in the loss curves of physics simulation models?</div>

<Src><a href="https://iclr.cc/virtual/2026/poster/10008294" target="_blank">Kangaslahti et al., ICLR 2026</a></Src>

<style>
.lc-add { position: absolute; top: 100px; font-size: 44px; transition: all var(--t-slow, .6s) var(--ease, ease); }
.lc-add.p3-l1 { left: 215px; }
.lc-add.p3-l2 { left: 600px; }
.lc-add.p3-up { top: 104px; font-size: 27px; }
.lc-add.p3-l1.p3-up { left: 60px; }
.lc-add.p3-l2.p3-up { left: 250px; }
.lc-tab { position: absolute; left: 190px; width: 600px; top: 390px; font-size: 16px; }
.lc-tab td, .lc-tab th { width: 50%; padding: 4px 10px; }
.lc-polca { position: absolute; left: 60px; top: 292px; width: 360px; display: flex; flex-direction: column; align-items: center; gap: 2px; }
.lc-h { font-size: 17px; font-weight: 800; color: var(--blue); letter-spacing: .05em; margin-bottom: 4px; }
.lc-polca .p3-st { border: 1.5px solid var(--key-line); background: var(--key-fill); border-radius: 4px; padding: 5px 12px; font-size: 16px; font-weight: 600; color: var(--navy); width: 100%; text-align: center; }
.lc-polca .p3-dn { color: var(--fg-muted); font-size: 18px; line-height: 1.1; }
.lc-fig { position: absolute; left: 480px; top: 100px; width: 440px; }
.lc-key { font-size: 17px; margin-top: 8px; }
.lc-q { position: absolute; left: 110px; right: 110px; top: 230px; text-align: center; font-size: 27px; font-weight: 700; color: var(--navy); line-height: 1.35; background: rgba(255, 255, 255, .85); padding: 18px 10px; }
</style>

<!--
두 문제의 십의 자리 숫자는 모두 2와 1이고, 답의 일의 자리도 7입니다. 빈칸에 들어갈 숫자는 각각 얼마인가요?

[click]
왼쪽은 3입니다. 오른쪽은 8 더하기 9가 17이어서 1을 올려 줘야 하니까 4입니다. 오른쪽 십의 자리를 맞히려면 한 자리 전의 계산까지 이용해야 하죠.

[click]
연구진은 POLCA로 먼저 각 출력 토큰의 손실 변화에 어떤 파라미터 방향이 기여했는지 나눴습니다.

[click]
그다음 학습 양상이 비슷한 토큰을 묶었습니다.

[click]
그리고 각 묶음이 어떤 능력을 공유하는지 봅니다. 오른쪽 그림은 묶음마다 토큰이 몇 자리 숫자인지를 색으로 나눈 겁니다.

[click]
빗금이 받아올림이 필요한 토큰입니다.

[click]
**첫 번째 집단 안에서 약 90%**가 그런 토큰이었습니다. 전체 평균에서는 잘 안 보이던 받아올림이라는 공통점이 이렇게 드러납니다.

[click]
그렇다면 물리 시뮬레이션 모델의 손실 곡선에는 뭐가 숨어 있을까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Hidden Breakthroughs in Physics Simulation

<p class="subtitle">Beyond Field Prediction Error</p>

<div class="pe-wrap"><P3Errors :rows="$clicks + 1" :dim="$clicks >= 3" /></div>

<div class="key pe-q fade" :class="{ off: $clicks < 3 }">Could a model acquire different physical capabilities at different stages of training?</div>

<style>
.pe-wrap { margin-top: -2px; }
.pe-q { position: absolute; left: 60px; right: 60px; top: 452px; font-size: 19px; }
</style>

<!--
여기부터는 제가 어떤 실험을 해 보면 좋을지 그려 본 **가상의 예시**입니다. 학습 중인 모델을 일정한 간격으로 저장하고, 매번 같은 문제를 세 가지 기준으로 평가한다고 해 보겠습니다.

첫째는 각 격자점의 예측 오차, field MSE입니다. 이 곡선은 매끄럽게 내려갑니다.

[click]
둘째로, 질량이 드나들거나 생기고 사라지지 않는 계에서 예측한 총질량이 처음과 얼마나 다른지 재 보겠습니다. 이 오차는 어느 시점에 갑자기 줄어듭니다.

[click]
셋째로, 같은 초기조건에서 같은 길이 H만큼 자기 출력을 다시 넣어 보는 rollout 오차입니다. 질량 오차가 줄어드는 시점과 장기 예측이 좋아지는 시점이 그림처럼 서로 다를 수도 있겠죠.

[click]
세로축은 각 오차를 자기 초기값으로 나눈 겁니다. 여기선 세 선의 높이보다 **언제 달라졌는지**를 비교하고 싶습니다. 모델이 학습의 서로 다른 단계에서 서로 다른 물리적 능력을 얻을 수 있을까요?
-->

---
section: Part 3 · A Physics Foundation Model Is Possible
---

# Open Discussion

<div class="od">
  <div class="p3-q1">What if physics is already emerging inside neural networks, and we simply have not learned how to observe it?</div>
  <div class="p3-q2">What would convince you that a neural network has learned physics?</div>
</div>

<style>
.od { position: absolute; left: 110px; right: 110px; top: 110px; bottom: 60px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; gap: 30px; }
.od .p3-q1 { font-size: 30px; font-weight: 800; color: var(--navy); line-height: 1.35; }
.od .p3-q2 { font-size: 22px; color: var(--fg-muted); line-height: 1.4; }
</style>

<!--
혹시 신경망 안에서는 이미 물리적 구조가 생겨나고 있는데, 우리가 아직 그걸 관찰하는 방법을 못 찾은 걸까요?

여러분이라면 **어떤 증거를 봤을 때 이 신경망이 물리를 배웠다고 납득하시겠어요?**

(답을 기다린 뒤, 필요하면) 아까 Ising 모델에서 뉴런 하나의 반응으로 에너지를 읽을 수 있었죠. 그 정도면 충분한지, 한 가지 더 확인한다면 뭘 해 보고 싶은지 편하게 말씀해 주세요.
-->
