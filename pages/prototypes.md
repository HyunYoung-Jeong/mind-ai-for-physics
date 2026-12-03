---
layout: section
heading: "V. Walrus: A Cross-Domain Foundation Model"
band: green
---

<div class="sec-q">One model, many physical systems:<br>what does it predict, how is it built, and how well does it do?</div>

<div class="three5">
  <div><b>The task</b><span>predict the next field from a short history, for 19 kinds of simulation</span></div>
  <div><b>The design</b><span>patching and normalization for heterogeneous physics</span></div>
  <div><b>The results</b><span>one-step accuracy, rollout stability, transfer after fine-tuning</span></div>
</div>

<style>
.sec-q { font-size: 24px; font-weight: 700; color: var(--navy); line-height: 1.4; margin: 30px 0 30px; }
.three5 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.three5 > div { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px; font-size: 15.5px; }
.three5 b { color: var(--blue); font-size: 17px; }
</style>

<!--
Part V에서는 cross-domain physics foundation model인 Walrus를 봅니다. 무엇을 예측하는지, 서로 다른 물리를 어떻게 한 모델에 넣는지, 결과가 어떤지를 차례로 봅니다.
-->

---
section: V · Walrus
clicks: 1
---

# Walrus · A Cross-Domain Physics Foundation Model

<p class="subtitle">One prediction task across 19 simulation scenarios</p>

<div class="wfigs">
  <figure><img src="/figures/walrus-shear.png" alt="shear flow tracer"><figcaption>shear flow · tracer</figcaption></figure>
  <figure><img src="/figures/walrus-mhd.png" alt="MHD turbulence density"><figcaption>MHD turbulence · density</figcaption></figure>
  <figure><img src="/figures/walrus-grayscott.png" alt="Gray–Scott concentration A"><figcaption>Gray–Scott · concentration A</figcaption></figure>
  <figure><img src="/figures/walrus-maze.png" alt="acoustic pressure in a maze"><figcaption>acoustics in a maze · pressure</figcaption></figure>
</div>

<div v-if="$clicks === 0" class="qframe mt-4">Part I asked whether one shared model could serve several systems. Here: four trajectories from <b>different equations</b>, one model asked for each future.</div>
<div v-if="$clicks >= 1" class="task17 mt-4">
  <div class="flow17"><span class="c-field">fields at past steps</span> → <span class="mdl17">Walrus · 1.3B parameters</span> → <span class="c-learned">fields at the next step</span></div>
  <div class="facts17">pretrained on <b>19 continuum-dynamics scenarios</b> (astrophysics, acoustics, fluids, …) · one common task: <b>how will the spatial field change next?</b></div>
</div>

<Src badge="paper figure">McCabe et al. 2026 (Walrus), arXiv 2511.15684v2, App. Figs. 16, 35, 26, 22 (reference simulations) · model card: huggingface.co/polymathic-ai/walrus</Src>

<style>
.wfigs { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; align-items: end; }
.wfigs figure { margin: 0; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.wfigs img { height: 170px; width: auto; max-width: 100%; object-fit: contain; border: 1px solid var(--rule); }
.wfigs figcaption { font-size: 14px; color: var(--fg-muted); }
.task17 { display: flex; flex-direction: column; gap: 8px; }
.flow17 { font-size: 18px; display: flex; gap: 10px; align-items: center; }
.mdl17 { border: 1.5px solid var(--c-learned); color: var(--c-learned); border-radius: 4px; padding: 2px 10px; font-weight: 700; }
.facts17 { font-size: 15px; }
</style>

<!--
1d에서 던진 공유 모델 질문과 함께 네 참조 시뮬레이션을 보여줍니다. 전단류의 tracer(Fig. 16), MHD 난류의 밀도(Fig. 35), Gray–Scott의 농도 A(Fig. 26), 미로 속 음압(Fig. 22)입니다.
"도입에서는 같은 초기 분포에 이류·감쇠·공급을 더해 서로 다른 미래를 보았습니다. 여기서는 서로 다른 방정식에서 얻은 네 궤적의 미래를 한 모델에 묻습니다."

[click] 온도장 한 장은 각 위치의 온도를, 속도장 한 장은 각 위치의 속도 성분을 담습니다. 이를 일정한 시간 간격으로 기록하면 모델이 따라갈 수 있는 궤적이 됩니다. Walrus는 천체물리·음향·유체 등 연속체 동역학 19개 시나리오로 사전학습한 13억 파라미터 모델입니다. 서로 다른 현상에서 다음 순간 공간 분포가 어떻게 달라질지를 공통 과제로 삼습니다.
-->

---
section: V · Walrus
clicks: 6
---

# Walrus · Training and Rollout

<p class="subtitle">From Observed Frames to a Rollout</p>

<WalrusRollout />

<Src badge="schematic">procedural thumbnails · McCabe et al. 2026 (Walrus) Eqs. 1, 4 · k = 2 as in Mukhopadhyay et al. 2026</Src>

<!--
속도나 농도처럼 공간 전체에 걸친 장 하나를 u_n이라고 쓰겠습니다. 왼쪽 두 장, 파란 실선 테두리는 실제 시뮬레이션 프레임입니다. 오른쪽 빈칸 두 개를 모델이 채웁니다.

[click] 학습할 때는 시뮬레이션에서 다음 프레임을 알고 있으니 정답은 두 실제 장의 차이 Δu = u_{n+1} − u_n입니다. 물리장마다 변화량의 크기로 정규화한 L1 손실을 씁니다.

[click] 추론: 모델이 변화량을 예측하고 마지막 실제 장에 더합니다. 자주색 점선 테두리는 모델 출력입니다.

[click] 다음 예측: 가장 오래된 프레임이 빠지고 방금 만든 예측이 들어갑니다. 노란 괄호가 모델의 입력입니다.

[click] 질문: 두 번째 빈칸을 채울 때 실제 u_{n+1}을 보았나요? 이 답이 뒤의 실험들을 가릅니다.

[click] 두 번째 빈칸이 채워집니다. 답: 아니요, 자기 예측을 봤습니다. 입력에 모자 쓴 예측이 섞여 있습니다.

[click] 평가 방식은 두 가지입니다. 바로 다음 수조 실험은 첫 두 장만 실제이고 이후는 자기 예측을 다시 넣는 rollout입니다. 뒤에서 볼 feature probe 연구(Sparse Probes)는 매 시점 실제 과거 6장을 새로 넣습니다(오른쪽 step n, step n+1: 창이 한 칸씩 밀림). 그래서 그쪽 결과는 rollout 누적 오차로 설명할 수 없습니다.
참고: Walrus 기본 이력은 2D에서 6장, 3D에서 3장입니다. 여기서 k = 2는 RTI 실험 설정입니다.
-->

---
section: V · Walrus
clicks: 2
---

# Walrus · Patching and Normalization

<p class="subtitle">How Does Walrus Handle Heterogeneous Physics?</p>

<div class="grid grid-cols-2 gap-8">
<div class="card19">
  <div class="hd">Different spatial resolution → adaptive-compute patching</div>
  <svg viewBox="0 0 420 170" width="420" height="170">
    <g v-for="(c, j) in [{ x: 20, n: 4, s: 120, lab: 'coarse grid' }, { x: 230, n: 4, s: 150, lab: 'fine grid' }]" :key="j">
      <rect :x="c.x" :y="150 - c.s" :width="c.s" :height="c.s" fill="#eef4f4" stroke="var(--c-field)" />
      <g v-for="k in 32" :key="k" stroke="var(--grid)" stroke-width="0.5" opacity="0.6">
        <line v-if="k % (j ? 1 : 2) === 0" :x1="c.x + k * c.s / 32" :x2="c.x + k * c.s / 32" :y1="150 - c.s" y2="150" />
        <line v-if="k % (j ? 1 : 2) === 0" :x1="c.x" :x2="c.x + c.s" :y1="150 - c.s + k * c.s / 32" :y2="150 - c.s + k * c.s / 32" />
      </g>
      <g v-for="k in c.n - 1" :key="`p${k}`" stroke="var(--c-learned)" stroke-width="2">
        <line :x1="c.x + k * c.s / c.n" :x2="c.x + k * c.s / c.n" :y1="150 - c.s" y2="150" />
        <line :x1="c.x" :x2="c.x + c.s" :y1="150 - c.s + k * c.s / c.n" :y2="150 - c.s + k * c.s / c.n" />
      </g>
      <text :x="c.x + c.s / 2" y="166" text-anchor="middle" class="t19">{{ c.lab }}</text>
    </g>
  </svg>
  <div class="tx19">Larger inputs are grouped into <b class="c-learned">larger patches</b>, so the number of tokens (and the compute) stays manageable.</div>
</div>
<div class="card19 layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
  <div class="hd">Different variables and scales → asymmetric normalization</div>
  <div class="sc19">
    <div><span class="v">velocity</span><i style="width: 22%" /></div>
    <div><span class="v">pressure</span><i style="width: 95%" /></div>
    <div><span class="v">change Δu per step</span><i style="width: 6%" /></div>
  </div>
  <div class="tx19">Velocity and pressure differ in units and range, and the change per step is much smaller than the field itself. Inputs and changes are each scaled with their <b>own</b> statistics.</div>
</div>
</div>

<div v-if="$clicks >= 2" class="more19 mt-4"><span class="muted">also:</span> 2D and 3D in one shared representation · factorized space–time attention · tensor-aware augmentation (scalar / vector / tensor under rotation, reflection) · patch jittering against rollout artifacts</div>

<Src badge="schematic">after the Walrus model card (huggingface.co/polymathic-ai/walrus) and McCabe et al. 2026 · patch counts and bar lengths are illustrative</Src>

<style>
.card19 { display: flex; flex-direction: column; gap: 8px; }
.card19 .hd { font-size: 14px; font-weight: 700; color: var(--blue); }
.t19 { font-size: 12px; fill: var(--fg-muted); }
.tx19 { font-size: 15px; line-height: 1.5; }
.sc19 { display: flex; flex-direction: column; gap: 10px; padding: 14px 0 10px; }
.sc19 > div { display: grid; grid-template-columns: 150px 1fr; align-items: center; font-size: 14px; }
.sc19 i { display: block; height: 14px; background: var(--c-field); border-radius: 2px; }
.more19 { font-size: 14.5px; padding: 6px 12px; border: 1px solid var(--rule); border-radius: 4px; }
</style>

<!--
화면에서는 두 가지 선택을 따라갑니다.
첫째, 해상도가 큰 입력은 더 크게 묶어 토큰 수를 조절합니다(adaptive-compute patching). 그림의 격자와 패치 수는 설명용입니다.

[click] 둘째, 속도와 압력처럼 단위와 변화 폭이 다른 변수는 각 장과 변화량의 스케일을 고려해 정규화합니다(asymmetric normalization). 한 스텝의 변화량은 장 자체보다 훨씬 작으므로 따로 스케일을 맞춥니다.

[click] 나머지 설계는 질문이 나오면 설명합니다.
- Different spatial dimensions → Shared representation: 2D/3D 시스템을 공통 모델로 처리
- Spatial and temporal dependencies → Factorized space-time attention: 공간 상호작용과 시간 문맥을 효율적으로 결합
- Tensor transformation → Tensor-aware augmentation: 회전·반사 등의 변환에서 scalar/vector/tensor 특성을 고려
- Rollout artifacts → Patch jittering: 반복 patch 위치에서 나타나는 구조적인 오차를 완화하려는 설계
-->

---
section: V · Walrus
clicks: 2
---

# Walrus · Forecast Accuracy, Stability, and Transfer

<p class="subtitle">How Well Does Walrus Predict, Roll Out, and Transfer?</p>

<div class="grid grid-cols-3 gap-4">
  <div class="mcard19"><b>one-step</b><span>error of the first prediction from true past frames</span></div>
  <div class="mcard19"><b>rollout</b><span>error after feeding its own predictions back, over many steps</span></div>
  <div class="mcard19"><b>transfer</b><span>error on new downstream tasks after fine-tuning</span></div>
</div>

<div class="grid grid-cols-[440px_1fr] gap-6 mt-4 items-center">
  <svg viewBox="0 0 440 116" width="440" height="116">
    <g v-for="(b, i) in [{ l: 'one-step', v: 63.6 }, { l: 'T = 1–10', v: 56.2 }, { l: 'T = 10–30', v: 48.3 }]" :key="i">
      <text x="86" :y="24 + i * 36" text-anchor="end" class="t19b">{{ b.l }}</text>
      <rect x="94" :y="10 + i * 36" :width="b.v * 4.6" height="20" fill="var(--c-learned)" rx="2" />
      <text :x="100 + b.v * 4.6" :y="25 + i * 36" class="t19b v">−{{ b.v }}%</text>
    </g>
  </svg>
  <div class="tx19b">Downstream, fine-tuned: average error <b>reduction</b> vs. the best of MPP-AViT-L, Poseidon-L and DPOT-H. <span class="muted">(paper's comparison, its data and protocol)</span></div>
</div>

<div v-if="$clicks >= 1" class="key k19 mt-2">Reading one result: with vs. without patch jittering, long-horizon rollout stability improved on <b>17 of 19</b> pretraining datasets → patch handling affects rollouts.</div>
<div v-if="$clicks >= 2" class="qframe mt-2">Whether the physics still holds in a laboratory needs a new test: in the next experiment, simulation and tank growth rates differ about threefold.</div>

<Src badge="paper figure values">McCabe et al. 2026 (Walrus), arXiv 2511.15684v2, §5.1, Fig. 4 (bar values) · patch-jittering ablation: model card / paper</Src>

<style>
.mcard19 { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 8px 12px; display: flex; flex-direction: column; gap: 4px; font-size: 14px; }
.mcard19 b { color: var(--blue); font-size: 16px; }
.t19b { font-size: 13px; fill: var(--fg-muted); }
.t19b.v { fill: var(--c-learned); font-weight: 700; }
.tx19b { font-size: 15px; line-height: 1.5; }
.k19 { font-size: 15.5px; }
</style>

<!--
같은 초기 장에서 출발한 참조 궤적과 모델 궤적을 비교할 때 세 가지를 구분합니다. 첫 예측의 오차, 자기 예측을 되먹인 뒤의 오차, 새 과제에 맞춰 미세조정한 결과입니다. 각각 어떤 비교에서 얻었는지 짚습니다. Walrus 논문은 사전학습 및 다운스트림 평가에서 비교한 기존 foundation model들(MPP-AViT-L, Poseidon-L, DPOT-H)에 대한 단기·장기 예측 향상을 보고합니다. 막대는 미세조정한 다운스트림 과제에서의 평균 오차 감소율입니다(한 스텝 −63.6%, T = 1–10 −56.2%, T = 10–30 −48.3%).

[click] 하나의 결과를 읽는 법: patch jittering을 켜고 끈 ablation에서는 사전학습 데이터셋 19개 중 17개에서 장기 예측 안정성이 개선됐습니다. 이 비교가 지지하는 주장은 패치 처리 방식이 rollout에 영향을 준다는 것입니다. (원고 메모: 16/19, MHD 포함 시 17/19로 셀 수 있어 질문이 나오면 집계 기준을 밝힙니다.)

[click] 실험실로 옮겨도 물리가 맞는지는 새 평가가 필요합니다.
전환: "다음 실험에서는 학습용 시뮬레이션과 실제 실험의 성장 속도가 세 배가량 다릅니다. 어느 쪽이 나오는지 보면 전이를 직접 시험할 수 있습니다."
-->

---
layout: section
heading: "VI. Evidence of Physics Learning"
band: brown
---

<div class="sec-subtitle">Can SciML Actually Learn Physics?</div>

<div class="sec-q">Accurate prediction is evidence of successful modeling.<br>Is it also evidence of <span class="c-focus">physical understanding</span>?</div>

<div class="three">
  <div><b>Behavior</b><span>Does it predict an unfamiliar tank?</span><em>Emergent Transfer · next</em></div>
  <div><b>Intervention</b><span>Can an internal direction create or remove vortices?</span><em>Physics Steering · then</em></div>
  <div><b>Representation</b><span>Does one feature keep its meaning?</span><em>Sparse Probes · then</em></div>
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

# Walrus · Transfer to a Rayleigh–Taylor Experiment

<p class="subtitle">Which Growth Rate Would You Bet On?</p>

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

# Walrus · Simulated and Experimental Growth Rates

<p class="subtitle">One Model, Two Initial Histories</p>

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
section: VI · Intervention
clicks: 2
---

# Physics Steering · Intervening on Walrus Activations

<p class="subtitle">What Would Count as Control?</p>

<div class="crumbs"><span>behavior</span><span class="on">intervention</span><span>representation</span></div>

<div class="grid grid-cols-[400px_1fr] gap-8 items-start">
<div>
  <div class="two22">
    <figure><img src="/figures/part-vi/steering_laminar.png" alt="laminar shear flow"><figcaption>laminar: parallel layers</figcaption></figure>
    <figure><img src="/figures/part-vi/steering_vortex.png" alt="shear flow with vortices"><figcaption>vortices roll up at the interface</figcaption></figure>
  </div>
  <div class="lbl mt-2">vorticity <Tex e="\boldsymbol\omega=\nabla\times\mathbf u" />: the local rotation of the velocity field</div>
</div>
<div class="r22">
  <div v-if="$clicks >= 1">
    <div class="hd">Intervention</div>
    <div class="lbl">Run vortex inputs and comparison inputs through Walrus; average the normalized activations of the last processor block in each group.</div>
    <div class="eq22"><Tex e="d=\bar a_{\rm vortex}-\bar a_{\rm comparison},\qquad a'=a+\alpha\,d" /></div>
    <div class="lbl muted">α: steering strength, applied during inference</div>
  </div>
  <div v-if="$clicks >= 2" class="qframe">Subtracting d removed the vortices. Did we find a "vortex direction"? Or did the predicted changes just shrink toward 0, so the initial parallel state lingers?</div>
</div>
</div>

<Src badge="paper figure">Physics Steering, arXiv 2511.20798v1, §2, Fig. 1, Eq. (5); thumbnails: true fields at α = 0 from Figs. 2–3</Src>

<style>
.two22 { display: flex; gap: 14px; }
.two22 figure { margin: 0; display: flex; flex-direction: column; gap: 4px; align-items: center; }
.two22 img { width: 190px; height: auto; border: 1px solid var(--rule); }
.two22 figcaption { font-size: 13px; color: var(--fg-muted); text-align: center; }
.r22 { display: flex; flex-direction: column; gap: 14px; font-size: 15px; }
.r22 .hd { font-size: 14px; font-weight: 700; color: var(--blue); margin-bottom: 4px; }
.r22 .lbl { font-size: 14.5px; line-height: 1.5; }
.eq22 { font-size: 20px; margin: 8px 0 4px; }
</style>

<!--
서로 다른 속도로 미끄러지는 두 유체층의 경계에서 흐름이 말려 들어갈 수 있습니다. 왼쪽은 평행하게 흐르는 층류, 오른쪽은 와류가 자란 전단류입니다. 와도(vorticity)는 속도장의 국소 회전을 측정하는 ω = ∇×u입니다.

[click] 개입: 와류가 있는 입력과 비교 입력을 Walrus에 통과시킨 뒤, 마지막 processor block에서 정규화한 activation을 각 집단 안에서 평균합니다. 평균의 차이를 d라 두고 추론 중 activation a를 a' = a + αd로 바꿉니다. 방향을 얻는 과정을 줄여 쓴 식입니다. (논문은 세기를 α로 씁니다.)

[click] 질문: 와류가 생기던 흐름에 d를 빼자 와류가 사라졌습니다. 이것만으로 와류 방향을 찾았다고 할 수 있을까요? 18장의 예측식을 되짚습니다. 여러 위치에서 예측 변화량이 일괄적으로 0에 가까워지기만 해도 초기의 평행한 상태가 오래 남습니다. 이 대안 설명을 가르기 위해, 반대 실험의 결과를 먼저 예상하게 합니다.
-->

---
section: VI · Intervention
clicks: 3
---

# Physics Steering · From Vortices to Chemical Spirals

<p class="subtitle">Suppress, Induce, Then Transfer</p>

<div class="crumbs"><span>behavior</span><span class="on">intervention</span><span>representation</span></div>

<div class="grid grid-cols-[1fr_210px] gap-6 items-start">
<div class="col23">
  <div :class="{ dim23: $clicks >= 2 }">
    <div class="hd">Fig. 2 · vortex regime, subtract d (α = 0 → −1.0)</div>
    <img src="/figures/part-vi/steering_fig2.png" alt="Physics Steering Fig. 2: negative injection suppresses vortices">
    <div class="lbl">stronger subtraction → weaker vortices, parallel layers</div>
  </div>
  <div class="layer" :class="{ dim23: $clicks >= 2 }" :style="{ opacity: $clicks >= 1 ? undefined : 0 }">
    <div class="hd">Fig. 3 · laminar regime, add d (α = 0 → 0.4)</div>
    <img src="/figures/part-vi/steering_fig3.png" alt="Physics Steering Fig. 3: positive injection induces vortices">
    <div class="lbl">adding the same direction <b>creates</b> vortices: "everything just slows down" cannot explain both</div>
  </div>
</div>
<div class="layer gs23" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
  <div class="hd">Fig. 6 · Gray–Scott, species B</div>
  <img src="/figures/part-vi/steering_fig6_grayscott.png" alt="Physics Steering Fig. 6 right: Gray–Scott with increased, unmodified, decreased vortex direction">
  <div class="lbl">top α = +0.1 · middle 0 · bottom −0.1</div>
</div>
</div>

<div v-if="$clicks === 2" class="qframe q23">The direction came from shear flow. In Gray–Scott, <b>what</b> is rotating? There is no velocity field here.</div>
<div v-if="$clicks >= 3" class="key q23">Removing and creating both work → a <b>causal effect on the model's output</b>. Whether the steered field obeys the equations, and whether "vortex" is the right name across systems, needs separate checks.</div>

<Src badge="paper figure">Physics Steering, arXiv 2511.20798v1, Figs. 2, 3 (rows: true · predicted · error; frame 64), Fig. 6 right (frame 48)</Src>

<style>
.col23 { display: flex; flex-direction: column; gap: 6px; }
.col23 img { width: 100%; max-width: 480px; display: block; }
.hd { font-size: 13.5px; font-weight: 700; color: var(--blue); }
.col23 .lbl, .gs23 .lbl { font-size: 13px; color: var(--fg-muted); }
.dim23 { opacity: 0.4; }
.gs23 { display: flex; flex-direction: column; gap: 4px; align-items: center; }
.gs23 img { height: 250px; width: auto; }
.q23 { margin-top: 6px; font-size: 15px; }
</style>

<!--
먼저 Fig. 2에서 같은 시점의 무개입과 개입 이미지를 번갈아 봅니다. 와류가 생기는 전단류에 음의 개입을 강하게 할수록 와류가 약해지고 층이 평행해집니다. 이 방향을 빼면 와류 형성을 억제할 수 있을까요? (각 그림은 위에서부터 참값·예측·오차입니다.)

[click] Fig. 3: 층류의 무개입 예측과 양의 개입. 이번에는 같은 방향을 더했을 때 층류에서 와류가 생깁니다. 단순히 모든 움직임을 약하게 만든다는 설명으로는 두 결과를 함께 설명할 수 없습니다.

[click] Fig. 6 오른쪽: Gray–Scott의 양·무·음의 개입. 전단류에서 얻은 방향을 적용하면 양의 개입에서 화학종 B의 농도 무늬가 나선으로 바뀝니다. 물리계가 바뀌어도 옮겨 가는 것이 무엇일까요? 질문: 이 패널에서 무엇이 회전하나요? 표시된 양은 두 화학종 중 하나의 농도입니다. 나선 모양은 보이지만, 유체 와도를 계산하는 데 필요한 속도장이 이 계의 상태변수에 없습니다.

[click] 제거와 생성이 모두 가능하다는 결과가 특정 내부 방향의 모델 출력에 대한 인과적 효과를 뒷받침합니다. 개입한 장이 원래 방정식을 얼마나 잘 따르는지는 별도로 검사해야 합니다. Gray–Scott 결과에는 계를 가로지르는 '회전 형태'라는 해석도 가능합니다. 물리 개념이라는 이름을 붙이려면 조건이 바뀌어도 그 이름이 유지되는지 살펴봐야 합니다.
-->

---
section: VI · Representation
clicks: 4
---

# Sparse Probes · Tracking a Walrus Feature

<p class="subtitle">Does Feature 8245 Keep Its Meaning?</p>

<div class="crumbs"><span>behavior</span><span>intervention</span><span class="on">representation</span></div>

<div v-if="$clicks <= 1" class="grid grid-cols-[1fr_1fr] gap-8">
  <div class="st24">
    <div class="qframe">One feature lights up when rotation is strong in one trajectory. Open the same feature number on another trajectory: where will it light up?</div>
    <ol>
      <li><b>Readout:</b> give Walrus the <b>true</b> past 6 frames, predict one step; refetch true history at every evaluation. Weights frozen.</li>
      <li><b>Decompose:</b> a sparse autoencoder (SAE) on a middle-layer activation, so only a few features fire at each location.</li>
    </ol>
  </div>
  <div class="st24 layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
    <div class="hd">find candidates</div>
    <div>enstrophy, total rotation strength: <Tex e="\mathcal E(t)=\int_\Omega|\boldsymbol\omega|^2\,dx" /></div>
    <div>sum one feature's activation over space at each time; rank-correlate that time series with <Tex e="\mathcal E(t)" /></div>
    <div class="muted">One number per time step hides <b>where</b> the feature fired, so go back to the maps.</div>
  </div>
</div>

<div v-else class="figs24">
  <div><div class="hd">Sim 50 · feature 8245</div>
    <FigFocus src="/figures/part-vi/sparse_fig3_sim50.png" alt="Sparse Probes Fig. 3: enstrophy vs feature 8245 activation and maps in Sim 50" :aspect="1880/930"
      :boxes="[{ x: 1, y: 39, w: 23.5, h: 49, at: [2, 4], label: 'step 15' }, { x: 25.5, y: 39, w: 73.5, h: 49, at: 3, label: 'steps 40–80' }]" /></div>
  <div><div class="hd">Sim 56 · same feature 8245</div>
    <FigFocus src="/figures/part-vi/sparse_fig4_sim56.png" alt="Sparse Probes Fig. 4: enstrophy vs feature 8245 activation and maps in Sim 56" :aspect="1880/920"
      :boxes="[{ x: 1, y: 39, w: 23.5, h: 49, at: [2, 4], label: 'step 15' }, { x: 25.5, y: 39, w: 73.5, h: 49, at: 3, label: 'steps 40–80' }]" /></div>
</div>

<div v-if="$clicks === 2" class="cap24">Step 15: in <b>both</b> trajectories feature 8245 (red) fires in the blue column regions.</div>
<div v-if="$clicks === 3" class="cap24">Later steps: the correspondence does not persist consistently across the two trajectories.</div>
<div v-if="$clicks >= 4" class="key cap24">Early shared response = evidence of a partly reused representation; too weak later to give this one feature a physical name valid in all conditions. True history every step, so no accumulated rollout error · one layer, one SAE.</div>

<Src badge="paper figure">Sparse Probes, arXiv 2606.11657v1, §§2–3, Figs. 3 (Sim 50) and 4 (Sim 56); top: 𝓔 and feature 8245 over time · middle: tracer · bottom: enstrophy (blue) and feature (red)</Src>

<style>
.st24 { display: flex; flex-direction: column; gap: 10px; font-size: 15px; line-height: 1.5; }
.st24 ol { margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 6px; }
.st24 .hd, .figs24 .hd { font-size: 14px; font-weight: 700; color: var(--blue); }
.figs24 { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.cap24 { font-size: 15px; margin-top: 10px; }
</style>

<!--
질문: 한 궤적에서 회전이 강한 때 함께 켜지는 특징을 찾았습니다. 다른 궤적에서 같은 번호의 특징을 열면 어디가 밝아질까요? 이 논문은 Walrus의 중간층을 관찰합니다. 방향을 주입한 앞 실험과는 독립적인 분석입니다.
읽어 낼 대상: 수치 시뮬레이션의 실제 과거 6장을 입력해 한 스텝을 예측합니다. 각 평가 시점마다 이력을 다시 실제 데이터에서 가져옵니다. 중간층 activation에 sparse autoencoder(SAE)를 학습해, 한 위치에서 소수의 특징만 켜지도록 분해합니다. Walrus 가중치는 고정합니다.

[click] 후보 찾기: enstrophy는 영역 전체 회전의 세기로, 이 논문은 𝓔(t) = ∫|ω|² dx를 씁니다. 각 시각에 한 특징의 활성도를 공간적으로 합산하고, 그 시계열이 𝓔(t)와 함께 오르내리는지 순위상관으로 봅니다. 한 숫자로 합치면 어디에서 켜졌는지는 사라집니다. 그 위치를 다시 지도에서 확인합니다.

[click] 같은 번호를 고정해 비교합니다. Fig. 3은 Sim 50, Fig. 4는 Sim 56입니다. 두 그림에서 feature 8245와 tracer 지도를 같은 시각끼리 짝지어 봅니다. 초반 step 15에는 두 궤적 모두 파란 기둥 영역에서 활성화됩니다.

[click] 뒤의 시각으로 옮기면 그 대응이 두 궤적에서 일관되게 지속되지 않습니다. (Fig. 2의 최대 상관 특징은 11253이고, 여기의 8245는 비교 예시입니다. 둘을 구분해서 설명합니다.)

[click] 판단 기준: 초기의 공통 반응은 부분적으로 재사용되는 표현의 증거입니다. 같은 특징 하나에 모든 조건에서 통하는 물리적 이름을 붙이기에는 이후 시점의 대응이 약합니다. 매번 실제 과거를 넣었으므로 이전 예측의 오차가 다음 입력에 쌓였다는 설명은 여기에는 적용되지 않습니다. 관찰 범위는 한 층과 한 SAE가 드러낸 특징들입니다.
질의응답 메모: 기준 궤적 Sim 50에서 최고 Spearman ρ는 0.85였습니다. 순열검정 기준 0.30을 넘은 특징이 약 10%여서 enstrophy만으로 고유한 특징을 고르기 어렵습니다. 이는 후보 선별 통계입니다.
-->

---
section: VI · From Walrus to grokking
clicks: 5
---

# Grokking

<p class="subtitle">Can a Model Learn a Rule We Never Gave It?</p>

<div v-if="$clicks === 0" class="recap">
  <div class="r"><span class="k">behavior</span>Tank's late-time growth reached from two observed frames</div>
  <div class="r"><span class="k">intervention</span>One internal direction suppressed or induced vortices in shear flow</div>
  <div class="r"><span class="k">representation</span>Feature 8245's early match did not persist across trajectories</div>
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
앞의 세 실험을 묶으면: Walrus는 낯선 수조의 후기 성장을 예측했고, 내부 방향 하나를 조작하자 출력의 와류가 달라졌습니다. 그러나 같은 특징에 '회전'이라는 이름을 붙여 다른 궤적까지 따라가기는 어려웠습니다. 그러면 사람이 이름 붙여 주지 않은 표현을 모델이 스스로 찾아 쓰는지 어떻게 알아볼까요?

[click] 별도 사례입니다. 작은 Transformer에 두 정수를 주고 (a+b) mod 113을 맞히게 합니다. 가능한 쌍의 30%만 학습에 씁니다. 훈련 쌍은 금방 거의 다 맞힙니다. 같은 예시로 계속 업데이트하면, 한참 뒤 약 1만 epoch에서야 보지 않은 쌍도 맞힙니다. 이 늦은 일반화를 grokking이라 부릅니다. (곡선 모양은 개략도이고, 구간 경계 1.4k/9.4k/14k는 Nanda §5.2 값입니다. 'grokking'이라는 이름은 Power et al. 2022 — 그들의 Fig. 1은 mod 97 나눗셈입니다.)

[click] 시계에서 10시에 4시간을 더하면 원을 따라 네 칸 돌아 2시가 됩니다. 비유입니다.

[click] Nanda 등의 모델은 수를 여러 주파수의 원 위의 각도로 표현합니다. 주파수 하나(k = 14)로 각 후보 c의 점수 cos(w(a+b−c))를 원 둘레에 그리면 정답 c = 22가 최고점이지만 거의 같은 높이의 후보가 있습니다.

[click] 다섯 개의 핵심 주파수를 더하면 정답에서만 보강 간섭이 일어나 봉우리가 하나만 남습니다. 이것은 이상화된 알고리즘의 계산이며, 학습된 네트워크의 logit 자체는 아닙니다.

[click] 연구진이 핵심 주파수 성분을 하나 지우면 loss가 크게 오르고, 다른 주파수를 지우면 영향이 없었습니다. 입출력 예시만으로 학습한 모델 안에서 표현과 그것을 쓰는 계산법을 함께 확인한 것입니다.
다리 질문: "여기서는 사람이 정답 규칙을 알고 있어서 검산할 수 있었습니다. 수조를 본 모델이 우리가 써 본 적 없는 상태변수를 골랐다면, 무엇으로 검산할까요?"
발표자 메모: '오래 학습'은 같은 구조에서 최적화 스텝을 더 밟았다는 뜻. 층수, 스텝 수, 데이터 양·다양성은 별개 변수. 정규화(weight decay) 없이는 grokking이 관찰되지 않았음(Nanda §5.3).
-->
