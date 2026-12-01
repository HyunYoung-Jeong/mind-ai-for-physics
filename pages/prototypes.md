---
section: V · Walrus
clicks: 6
---

# Which frames did the model actually see?

<WalrusRollout />

<Src badge="schematic">procedural thumbnails · McCabe et al. 2026 (Walrus) Eqs. 1, 4 · k = 2 as in Mukhopadhyay et al. 2026</Src>

<!--
속도나 농도처럼 공간 전체에 걸친 장 하나를 u_n이라고 쓰겠습니다. 왼쪽 두 장, 파란 실선 테두리는 실제 시뮬레이션 프레임입니다. 오른쪽 빈칸 두 개를 모델이 채웁니다.

[click] 학습할 때는 시뮬레이션에서 다음 프레임을 알고 있으니 정답은 두 실제 장의 차이 Δu = u_{n+1} − u_n입니다. 물리장마다 변화량의 크기로 정규화한 L1 손실을 씁니다.

[click] 추론: 모델이 변화량을 예측하고 마지막 실제 장에 더합니다. 자주색 점선 테두리는 모델 출력입니다.

[click] 다음 예측: 가장 오래된 프레임이 빠지고 방금 만든 예측이 들어갑니다. 노란 괄호가 모델의 입력입니다.

[click] 질문: 두 번째 빈칸을 채울 때 실제 u_{n+1}을 보았나요? 이 답이 뒤의 실험들을 가릅니다.

[click] 두 번째 빈칸이 채워집니다. 답: 아니요, 자기 예측을 봤습니다. 입력에 모자 쓴 예측이 섞여 있습니다.

[click] 평가 방식은 두 가지입니다. 바로 다음 수조 실험은 첫 두 장만 실제이고 이후는 자기 예측을 다시 넣는 rollout입니다. 오늘 다루지 않는 feature probe 연구(Sparse Probes)는 매 시점 실제 과거 6장을 새로 넣습니다(오른쪽 step n, step n+1: 창이 한 칸씩 밀림). 그래서 그쪽 결과는 rollout 누적 오차로 설명할 수 없습니다.
참고: Walrus 기본 이력은 2D에서 6장, 3D에서 3장입니다. 여기서 k = 2는 RTI 실험 설정입니다.
-->

---
layout: section
heading: "VI. Can SciML Actually Learn Physics?"
band: brown
---

<div class="sec-q">Accurate prediction is evidence of successful modeling.<br>Is it also evidence of <span class="c-focus">physical understanding</span>?</div>

<div class="three">
  <div><b>Behavior</b><span>Does it predict an unfamiliar tank?</span><em>Emergent Transfer · next</em></div>
  <div><b>Intervention</b><span>Can an internal direction create or remove vortices?</span><em>Physics Steering · not shown today</em></div>
  <div><b>Representation</b><span>Does one feature keep its meaning?</span><em>Sparse Probes · not shown today</em></div>
</div>

<style>
.sec-q { font-size: 24px; font-weight: 700; color: var(--navy); line-height: 1.4; margin: 18px 0 34px; }
.three { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.three > div { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px; font-size: 16px; }
.three b { color: var(--blue); font-size: 17px; }
.three em { margin-top: auto; font-style: normal; font-size: 12px; color: var(--fg-muted); }
</style>

<!--
지금까지 Walrus가 잘 예측한다는 것을 봤습니다. 정확한 예측은 모델링이 성공했다는 증거입니다. 그런데 물리를 이해했다는 증거이기도 할까요? 세 가지 종류의 증거로 나눠 묻겠습니다: 행동, 개입, 표현.
-->

---
section: VI · Behavior
clicks: 3
---

# Which growth rate would you bet on?

<div class="crumbs"><span class="on">behavior</span><span>intervention</span><span>representation</span></div>

<div class="grid grid-cols-[260px_1fr] gap-8 items-start">
<div>
  <RtiTank :w="210" />
  <div class="lbl muted mt-1">Rayleigh–Taylor instability: heavy fluid on top; the mixed layer <span class="c-focus">h(t)</span> grows.</div>
</div>
<div>
  <div v-if="$clicks === 1" class="paper-fig" style="width: 470px"><img src="/figures/et-fig7.png" alt="Fig. 7: DNS vs experimental initial conditions"></div>
  <div v-if="$clicks >= 2">
    <AlphaBets style="width: 100%; height: auto" />
    <div v-if="$clicks >= 3" class="qframe mt-2">A model fine-tuned only on simulations gets the tank's first two frames. Which band does its late-time α enter?</div>
  </div>
</div>
</div>

<Src :badge="$clicks === 1 ? 'paper figure' : 'schematic'">Mukhopadhyay et al. 2026, arXiv 2606.01470v2 · Fig. 7 · bands = literature values quoted in its abstract</Src>

<!--
투명한 수조에서 무거운 유체를 위에, 가벼운 유체를 아래에 두고 칸막이를 뺍니다. 경계가 흔들리면 가벼운 유체는 솟고 무거운 유체는 파고들어, 뒤섞인 층 h(t)가 두꺼워집니다. 이것이 Rayleigh–Taylor instability입니다.

[click] 논문 Fig. 7. 왼쪽은 이상화된 DNS의 초기 경계로 짧은 파장의 작은 교란입니다. 오른쪽은 칸막이를 뺀 실제 수조로, 칸막이가 남긴 큰 규모 구조가 있습니다.

[click] 혼합층이 얼마나 빨리 자라는지는 무차원 성장계수 α로 잽니다. 문헌에서 이상화된 시뮬레이션은 약 0.02–0.03, 실제 수조는 약 0.06–0.07로, 대략 세 배 차이가 납니다. 이 세 배는 이 논문이 측정한 비율이 아니라 문헌값입니다.

[click] 질문: RTI를 시뮬레이션으로만 배운 모델에 수조의 첫 두 장을 주면, 이후 어느 띠로 들어갈까요? 손을 들어 봅시다. A, 시뮬레이션 쪽? B, 수조 쪽?
-->

---
section: VI · Behavior
clicks: 6
---

# One model, two initial histories

<div class="crumbs"><span class="on">behavior</span><span>intervention</span><span>representation</span></div>

<div v-if="$clicks >= 3" class="summary is-context">
  trained: no RTI → 10 DNS slices &nbsp;·&nbsp; given: 2 DNS | 2 tank frames, then rollout &nbsp;·&nbsp; measured: <Tex e="\alpha=\dot h^2/(8A_t g h)" />
</div>

<div v-else class="cards">
  <div class="card">
    <div class="hd">what was trained</div>
    <div>Walrus pretrained <b>without RTI</b> → fine-tuned on 10 slices of <b>one</b> 3D DNS run</div>
    <div class="muted lbl">then weights fixed for (a) and (b)</div>
  </div>
  <div class="card" v-if="$clicks >= 1">
    <div class="hd">what was given</div>
    <div class="row"><span class="tag">(a)</span><i class="cell tr" /><i class="cell tr" /><i v-for="j in 4" :key="j" class="cell pr" /><span class="lbl muted">&nbsp;DNS start</span></div>
    <div class="row"><span class="tag">(b)</span><i class="cell tr ex" /><i class="cell tr ex" /><i v-for="j in 4" :key="j" class="cell pr" /><span class="lbl muted">&nbsp;tank start</span></div>
    <div class="muted lbl">zero experimental training of any kind</div>
  </div>
  <div class="card" v-if="$clicks >= 2">
    <div class="hd">what was measured</div>

$\alpha(t)=\dfrac{\htmlClass{tc-learned}{\dot h}^{2}}{8\,A_t\,g\,\htmlClass{tc-learned}{h}}$

  <div class="muted lbl">h: mixed-layer thickness from the predicted concentration · A<sub>t</sub>: density contrast (Atwood no.) · same formula on the reference</div>
  </div>
</div>

<div class="chart">
  <AlphaBets v-if="$clicks === 3" windows style="width: 640px; height: auto" />
  <div v-if="$clicks >= 4" class="legend8">same weights <i>W</i> (DNS-fine-tuned) · <b>black</b> = reference · <b class="c8-blue">blue</b> = DNS start · <b class="c8-gold">gold</b> = tank start</div>
  <div v-if="$clicks >= 4" class="figs">
    <div class="paper-fig"><img src="/figures/et-fig8a-axis.png" alt="Fig. 8a"></div>
    <div class="paper-fig" :style="{ visibility: $clicks >= 5 ? 'visible' : 'hidden' }"><div class="f8b">
      <img src="/figures/et-fig8b-axis.png" alt="Fig. 8b">
      <!-- added: (b) shares (a)'s y-axis (verified: identical tick rows in the paper PDF); ticks at 0.15/0.10/0.05 = 12.2/35.2/58.3 % of crop height -->
      <span class="tk8" style="top: 12.2%">0.15</span><span class="tk8" style="top: 35.2%">0.10</span><span class="tk8" style="top: 58.3%">0.05</span>
      <div class="band8" />
      <span class="band8-lb">tank α<br>0.06–0.07</span>
    </div></div>
  </div>
</div>

<div v-if="$clicks >= 6" class="takeaway">가중치가 같아도 첫 두 장에 따라 후기 성장이 달라졌다. 원인 성분은 아직 분리되지 않았다.</div>

<Src :badge="$clicks >= 4 ? 'paper figure' : $clicks === 3 ? 'schematic' : []">Mukhopadhyay et al. 2026, arXiv 2606.01470v2 · Eq. 5, Fig. 8 (b: ±1 s.d., 3 runs; b ticks/band added) · late-time growth only</Src>

<style>
.cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; font-size: 15px; transition: opacity var(--t-fast); }
.card { border: 1px solid color-mix(in srgb, var(--fg) 18%, transparent); border-radius: 6px; padding: 8px 12px; min-height: 104px; }
.card .hd { font-size: 12px; text-transform: uppercase; letter-spacing: .06em; color: var(--fg-muted); margin-bottom: 4px; }
.card .katex-display { margin: 2px 0; }
.card .row { display: flex; align-items: center; gap: 4px; margin: 3px 0; }
.card .tag { width: 26px; color: var(--fg-muted); }
.cell { width: 16px; height: 11px; border-radius: 2px; display: inline-block; }
.cell.tr { border: 2px solid var(--c-field); background: color-mix(in srgb, var(--c-field) 30%, transparent); }
.cell.tr.ex { background: color-mix(in srgb, var(--c-field) 70%, transparent); }
.cell.pr { border: 2px dashed var(--c-learned); }
.summary { font-size: 14px; white-space: nowrap; }
.summary .katex { font-size: 1em; }
.chart { margin-top: 8px; display: flex; flex-direction: column; align-items: center; gap: 8px; }
.figs { display: grid; grid-template-columns: 1270fr 1070fr; gap: 34px; width: 730px; }
.f8b { position: relative; line-height: 0; } .f8b img { display: block; width: 100%; }
.tk8 { position: absolute; line-height: 1; right: calc(100% + 6px); transform: translateY(-50%); font-size: 12px; color: var(--fg-muted); }
.band8 { position: absolute; left: 3.3%; width: 93%; top: 48.75%; height: 4.6%; background: var(--c-focus); opacity: .28; }
.band8-lb { position: absolute; line-height: 1.15; left: calc(100% + 12px); top: 51%; transform: translateY(-50%); white-space: nowrap; font-size: 13px; color: var(--c-focus); font-weight: 600; }
.legend8 { font-size: 16px; color: var(--fg-muted); }
.legend8 b { color: var(--fg); } .legend8 .c8-blue { color: #3a7ebf; } .legend8 .c8-gold { color: #d89a22; }
.verdict { font-size: 17px; max-width: 760px; text-align: center; }
</style>

<!--
그림을 읽는 순서는 네 단계입니다. 무엇을 학습했나, 무엇을 줬나, 무엇을 쟀나, 그리고 비교.

학습: 사전학습에서 RTI는 빠져 있습니다. 그다음 이상화된 RTI DNS로 미세조정합니다. 이 그림의 모델은 3D DNS 한 번의 실행에서 자른 2D 단면 10장으로 미세조정했습니다. (a)와 (b)에서 가중치는 같습니다.

[click] 입력: (a)에는 보지 않은 DNS의 첫 두 장, (b)에는 실제 수조의 첫 두 장을 넣습니다. 그 뒤는 둘 다 자기 예측을 되먹이는 rollout입니다. 여기서 zero-shot은 실험 데이터로 학습한 횟수가 0이라는 뜻입니다. 첫 두 관측은 출발 상황을 알려주는 추론 입력입니다.

[click] 측정: 모델 출력은 매 시각의 농도장입니다. 거기서 혼합층 두께 h를 구하고 (논문 Eq. 1: h = 6∫c̄(1−c̄)dz, 문턱값이 아니라 적분 폭) 성장계수 α = ḣ²/(8A_t g h)를 계산합니다. A_t는 두 유체의 밀도 대비, Atwood 수입니다. 같은 정의를 참조 데이터에도 씁니다.

[click] 아까의 두 띠와, 논문이 비교에 쓰는 후기 구간입니다. DNS는 t ≳ 50, 수조는 t ≈ 25–42입니다. 수조가 칸막이 때문에 더 일찍 자기유사 구간에 들어갑니다.

[click] Fig. 8a: DNS로 시작하면 참조(검정)와 예측(파랑)이 후기에 약 0.02로 모입니다.

[click] Fig. 8b: 수조로 시작하면 초기 구간은 크게 어긋나지만, 25–42 구간에서 예측(금색)이 실험(검정)의 높은 α 띠로 들어갑니다.

[click] 판단: 가중치가 같아도 첫 두 장에 따라 다른 후기 성장 특성이 나왔습니다. 저자들은 이것이 DNS–실험 차이가 상당 부분 초기 방출 조건에서 온다는 견해를 지지한다고 말합니다. 다만 초기 조건의 어느 성분이 원인인지는 독립적으로 바꿔 본 비교가 필요합니다. 그리고 주장은 후기 성장 진단 수준이지, 매 시각 장의 정확한 재현이 아닙니다.
다리 질문: "어떤 초기 정보가 이 차이를 만들었는지 모델 안에서도 찾아낼 수 있을까요?"
(Q&A: Fig. 9는 실험 샘플 2개로 추가 미세조정한 별도 조건 — 주로 초기 구간이 개선됨. Fig. 10 성층 실험은 3D 모델, DNS 참조와 비교.)
-->

---
section: VI · From Walrus to grokking
clicks: 5
---

# Can a model learn a rule we never gave it?

<div v-if="$clicks === 0" class="recap">
  <div class="r"><span class="k">behavior</span>Tank's late-time growth reached from two observed frames</div>
  <div class="r nst"><span class="k">intervention</span>One internal direction suppressed or induced vortices in shear flow<em>not shown today</em></div>
  <div class="r nst"><span class="k">representation</span>Feature 8245's early match did not persist across trajectories<em>not shown today</em></div>
  <div class="qframe mt-6">How would we recognize a representation the model found on its own?</div>
</div>

<div v-else class="grid grid-cols-2 gap-6 items-start">
<div>
  <div class="lbl mb-1">Task: <span class="c-field">a</span> + <span class="c-field">b</span> mod 113, one-layer transformer</div>
  <GrokCurve :show="$clicks >= 1" />
  <div v-if="$clicks < 5" class="lbl muted">train acc ≈ 100% early; held-out pairs jump after ≈10k epochs</div>
  <div v-else class="lbl">Ablate a key frequency → loss rises sharply; ablate others → no harm.</div>
</div>
<div>
  <ModClock v-if="$clicks >= 2" :start="2" />
</div>
</div>

<div v-if="$clicks >= 5" class="bottom">
  <span class="qframe">Here we knew the rule to check against. For a tank, what would we check against?</span>
</div>

<Src :badge="$clicks === 0 ? [] : $clicks >= 2 ? ['schematic curve', 'computed (ideal algorithm)', 'analogy: clock'] : 'schematic curve'">Nanda et al. 2023 §3, §4.1, §4.4, §5.2 (curve after Fig. 2) · term: Power et al. 2022</Src>

<style>
.recap { display: flex; flex-direction: column; gap: 14px; margin-top: 30px; font-size: 20px; }
.recap .r { display: flex; gap: 16px; align-items: baseline; }
.recap .nst { color: var(--fg-muted); }
.recap .nst em { font-style: normal; font-size: 13px; border: 1px solid var(--rule); border-radius: 3px; padding: 0 6px; white-space: nowrap; }
.recap .k { width: 150px; color: var(--fg-muted); font-size: 15px; text-transform: uppercase; letter-spacing: .05em; padding-top: 3px; }
.bottom { position: absolute; left: 40px; right: 40px; bottom: 44px; display: flex; justify-content: flex-end; gap: 20px; font-size: 15px; align-items: center; }
.bottom .qframe { font-size: 16px; }
</style>

<!--
방금 본 수조 실험에, 오늘 자세히 다루지 않은 두 연구 결과를 한 줄씩 덧붙이면: Walrus는 낯선 수조의 후기 성장을 예측했고, 내부 방향 하나를 조작하자 출력의 와류가 달라졌습니다(다른 연구). 그러나 같은 특징에 '회전'이라는 이름을 붙여 다른 궤적까지 따라가기는 어려웠습니다. 그러면 사람이 이름 붙여 주지 않은 표현을 모델이 스스로 찾아 쓰는지 어떻게 알아볼까요?

[click] 별도 사례입니다. 작은 Transformer에 두 정수를 주고 (a+b) mod 113을 맞히게 합니다. 가능한 쌍의 30%만 학습에 씁니다. 훈련 쌍은 금방 거의 다 맞힙니다. 같은 예시로 계속 업데이트하면, 한참 뒤 약 1만 epoch에서야 보지 않은 쌍도 맞힙니다. 이 늦은 일반화를 grokking이라 부릅니다. (곡선 모양은 개략도이고, 구간 경계 1.4k/9.4k/14k는 Nanda §5.2 값입니다. 'grokking'이라는 이름은 Power et al. 2022 — 그들의 Fig. 1은 mod 97 나눗셈입니다.)

[click] 시계에서 10시에 4시간을 더하면 원을 따라 네 칸 돌아 2시가 됩니다. 비유입니다.

[click] Nanda 등의 모델은 수를 여러 주파수의 원 위의 각도로 표현합니다. 주파수 하나(k = 14)로 각 후보 c의 점수 cos(w(a+b−c))를 원 둘레에 그리면 정답 c = 22가 최고점이지만 거의 같은 높이의 후보가 있습니다.

[click] 다섯 개의 핵심 주파수를 더하면 정답에서만 보강 간섭이 일어나 봉우리가 하나만 남습니다. 이것은 이상화된 알고리즘의 계산이며, 학습된 네트워크의 logit 자체는 아닙니다.

[click] 연구진이 핵심 주파수 성분을 하나 지우면 loss가 크게 오르고, 다른 주파수를 지우면 영향이 없었습니다. 입출력 예시만으로 학습한 모델 안에서 표현과 그것을 쓰는 계산법을 함께 확인한 것입니다.
다리 질문: "여기서는 사람이 정답 규칙을 알고 있어서 검산할 수 있었습니다. 수조를 본 모델이 우리가 써 본 적 없는 상태변수를 골랐다면, 무엇으로 검산할까요?"
발표자 메모: '오래 학습'은 같은 구조에서 최적화 스텝을 더 밟았다는 뜻. 층수, 스텝 수, 데이터 양·다양성은 별개 변수. 정규화(weight decay) 없이는 grokking이 관찰되지 않았음(Nanda §5.3).
-->
