---
layout: section
heading: "IV. Towards Physics Foundation Models"
band: navy
---

<div class="sec-q">So far: one equation, one map. Next: one model, <span class="c-focus">many</span> physical systems?</div>

<div class="steps4">
  <div><b>ResNet ↔ Euler</b><span>a network as a dynamical system</span></div><i>→</i>
  <div><b>vector field vs. flow map</b><span>what exactly do we learn?</span></div><i>→</i>
  <div><b>autoregressive rollout</b><span>one step, applied many times</span></div><i>→</i>
  <div><b>foundation models</b><span>pretrain across systems</span></div>
</div>

<style>
.sec-q { font-size: 26px; font-weight: 700; color: var(--navy); margin: 40px 0 26px; }
.steps4 { display: flex; align-items: stretch; gap: 8px; }
.steps4 > div { flex: 1; border: 1.5px solid var(--key-line); border-radius: 4px; padding: 10px 12px; display: flex; flex-direction: column; gap: 4px; font-size: 13.5px; }
.steps4 b { color: var(--blue); font-size: 15px; }
.steps4 span { color: var(--fg-muted); }
.steps4 i { align-self: center; font-style: normal; color: var(--fg-muted); }
</style>

<!--
Part III까지는 한 방정식, 한 연산자를 배웠습니다. Part IV에서는 시간 발전을 무엇으로 배우는지 정리하고, 여러 물리계를 한 모델로 배우려는 foundation model로 넘어갑니다.
-->

---
section: IV · ResNet and Neural ODE
clicks: 3
---

# Neural ODEs

<p class="subtitle">From a residual update to continuous-time dynamics</p>

<div class="grid grid-cols-[280px_1fr_300px] gap-4 items-start">
<BlockDiagram kind="res" />
<div class="mid12">
  <div class="eqb"><div class="hd">one residual block</div><Tex e="h_{k+1}=h_k+\htmlClass{tc-learned}{f_{\theta_k}}(h_k)" /></div>
  <div class="eqb layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }"><div class="hd">one explicit Euler step</div><Tex e="u_{k+1}=u_k+\Delta t\,\htmlClass{tc-physics}{f}(u_k,t_k)" /></div>
  <div v-if="$clicks === 1" class="lbl muted">Same shape: state + increment. The identity shortcut is the "u<sub>k</sub> +"; F(x) plays Δt·f.</div>
  <div v-if="$clicks >= 2" class="eqb node"><div class="hd">step → 0: Neural ODE</div><Tex e="\dfrac{dh(t)}{dt}=\htmlClass{tc-learned}{f_\theta}\big(h(t),t\big)" /></div>
  <div v-if="$clicks >= 3" class="warn">Layer index k is generally <b>not physical time</b>: a Neural ODE may be just a continuous-depth architecture, or a model of a real vector field.</div>
</div>
<div class="layer" :style="{ opacity: $clicks >= 2 ? 1 : 0 }"><BlockDiagram kind="ode" /></div>
</div>

<div v-if="$clicks >= 3" class="qframe q12">Then what, concretely, does it mean to learn physical dynamics?</div>

<Src badge="schematic">blocks redrawn after He et al., CVPR 2016, Fig. 2 (residual building block) and Chen et al., NeurIPS 2018, §2 (ODE network)</Src>

<style>
.mid12 { display: flex; flex-direction: column; gap: 8px; font-size: 14px; padding-top: 6px; }
.eqb { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 4px 10px; font-size: 15px; }
.eqb.node { border-color: var(--c-learned); }
.hd { font-size: 12px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; margin-bottom: 2px; }
.mid12 .lbl { font-size: 13px; }
.warn { font-size: 13px; line-height: 1.45; padding: 6px 10px; border-left: 3px solid var(--c-focus); background: #fdf1e8; }
.q12 { margin-top: 10px; font-size: 15px; }
</style>

<!--
왼쪽은 ResNet 원 논문 Fig. 2의 residual building block을 다시 그린 것입니다. 입력 x가 weight layer–ReLU–weight layer를 지나 F(x)가 되고, 오른쪽의 identity shortcut으로 온 x와 더해집니다. 출력은 F(x) + x. 기호로 쓰면 h_{k+1} = h_k + f_θk(h_k)입니다.

[click] 옆에 explicit Euler 한 스텝을 둡니다. u_{k+1} = u_k + Δt f(u_k, t_k). 둘 다 현재 상태에 증분을 더하는 꼴입니다. shortcut이 "u_k +" 부분이고, F(x)가 Δt·f 역할을 합니다.

[click] 스텝을 0으로 보내면 연속적인 hidden-state 변환, Neural ODE dh/dt = f_θ(h(t), t)가 됩니다. 오른쪽 블록: h(t)를 신경망 f_θ(h, t)에 넣으면 출력이 순간 변화율 dh/dt입니다. ODE solver가 이를 적분해 h(t₁)을 내고, 필요한 시각마다 같은 f_θ를 다시 부릅니다. 층마다 다른 가중치 대신 하나의 θ, 깊이 대신 적분 시간입니다.

[click] 주의: ResNet의 layer index는 일반적으로 실제 물리 시간이 아닙니다. Neural ODE는 continuous-depth 구조로 쓰일 수도 있고, 실제 dynamical system의 vector field를 학습하는 데 쓰일 수도 있습니다. 둘을 구별해야 합니다.
발표 멘트: "수치해석의 관점에서 보면 neural network 자체를 dynamical system처럼 해석할 수도 있습니다. 그렇다면 물리적 dynamics를 학습한다는 것은 구체적으로 무엇일까요?"
(Adjoint, RK, UAT, Grönwall inequality는 설명하지 않습니다.)
-->

---
section: IV · Vector field vs. flow map
clicks: 4
---

# Vector Fields and Flow Maps

<p class="subtitle">Learning the rate of change or the state after a time step</p>

<div class="eqs13">
  <div><span class="hd">vector field learning</span> <Tex e="u(t+\Delta t)=u(t)+\int_t^{t+\Delta t}\htmlClass{tc-learned}{f_\theta}(u(s))\,ds" /></div>
  <div><span class="hd">flow map learning</span> <Tex e="\hat u(t+\Delta t)=\htmlClass{tc-learned}{\Phi_{\theta,\Delta t}}(u(t))\approx\Phi_{\Delta t}(u(t))" /></div>
</div>

<div class="mt-1" style="zoom: 0.94"><FlowMapDemo /></div>

<Src badge="computed">u̇ = −λu: f(u) = −λu, Φ<sub>Δt</sub>(u) = e<sup>−λΔt</sup>u, Δt = 0.5 · both learners assumed perfect (f<sub>θ</sub> = f, Φ<sub>θ</sub> = Φ) to isolate the integrator</Src>

<style>
.eqs13 { display: flex; gap: 26px; font-size: 14.5px; flex-wrap: wrap; }
.eqs13 .hd { font-size: 12px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; margin-right: 4px; }
</style>

<!--
물리 상태 u가 autonomous system u̇ = f(u)를 따른다고 가정합니다. Vector field learning은 순간 변화율 f_θ를 근사하고 solver로 적분합니다. Flow map learning은 주어진 시간 간격 이후의 상태를 직접 예측합니다.
예시 u̇ = −λu: vector field는 f(u) = −λu, 정확한 flow map은 Φ_Δt(u) = e^(−λΔt)u. 같은 dynamics라도 순간 변화율과 유한 시간 변환은 학습 대상이 다릅니다. 왼쪽 축 위의 화살표가 vector field, 점선이 정확해 e^(−λt)입니다.

[click] Vector field learning: f를 완벽하게 배웠다고 가정하고 가장 단순한 explicit Euler로 Δt = 0.5씩 걷습니다. λΔt = 0.5에서는 정답을 조금 아래로 따라갑니다.

[click] Flow map learning: Δt 뒤의 상태로 한 번에 점프합니다. 점이 정답 곡선 위에 정확히 떨어집니다.

[click] 질문: 시스템이 더 빨리 감쇠하면, 즉 λΔt가 커지면? 1.5에서 Euler 계수 1 − λΔt가 음수가 되어 부호가 번갈아 바뀝니다.

[click] 2.2에서는 |1 − λΔt| > 1이 되어 발산합니다. Flow map은 모든 Δt에서 정확합니다. 이것은 Euler 적분기의 한계이며, 적응형 solver를 쓰면 vector field도 정확히 적분됩니다.
PDE에서는 u(·,t)가 함수이므로 flow map은 function-to-function operator입니다. 따라서 FNO 같은 operator architecture로 시간 발전을 학습할 수 있습니다. Non-autonomous system은 시간 및 외부 forcing 등 조건도 입력에 포함해야 합니다.
-->

---
section: IV · Autoregressive rollout
clicks: 3
---

# Autoregressive Rollouts

<p class="subtitle">How one-step errors affect a predicted trajectory</p>

<div class="grid grid-cols-[330px_1fr] gap-6 items-start">
<div class="lc14">
  <Tex e="\hat u_{n+1}=\htmlClass{tc-learned}{\Phi_\theta}(\hat u_n),\quad \hat u_{n+2}=\htmlClass{tc-learned}{\Phi_\theta}(\hat u_{n+1}),\ \dots" />
  <div class="lbl muted mt-1">one learned operator, applied again and again: its own output is the next input</div>
  <div class="mt-2"><Tex e="\hat u_{n+1}=\mathcal G_\theta(\hat u_{n-k+1},\ldots,\hat u_n)" /></div>
  <div class="lbl muted">real models often read several past states</div>
  <div v-if="$clicks === 0" class="qframe mt-3">If the one-step error is tiny, will a long trajectory, say the thickness of a mixing layer, also be right?</div>
  <div v-if="$clicks === 1" class="note mt-3">Pointwise: no. Errors compound, and on a chaotic system any error grows; the rollout can also leave the states it was trained on.</div>
  <div v-if="$clicks >= 2" class="note mt-3">Statistically: it can still be right. For chaotic systems, evaluate <b>physically meaningful</b> quantities: energy spectra, mixing statistics, invariants.</div>
  <div v-if="$clicks >= 3" class="key mt-2">Accurate one-step prediction does not guarantee long-term stability, or the right statistics.</div>
</div>
<RolloutLorenz />
</div>

<Src badge="computed">Lorenz-63, RK4; "model" = exact flow map with ρ = 28.01 instead of 28, a stand-in for a learned map (nothing trained)</Src>

<style>
.lc14 { font-size: 15px; }
.lc14 .lbl { font-size: 12.5px; }
.note { font-size: 14px; line-height: 1.5; padding: 6px 12px; border-left: 3px solid var(--c-focus); background: #fdf1e8; }
.lc14 .key { font-size: 15px; }
</style>

<!--
한 번 학습한 operator를 반복 적용해 전체 trajectory를 얻습니다. 모델의 출력이 다음 입력이 됩니다. 실제 모델은 여러 과거 상태를 입력받을 수도 있습니다.
오른쪽 예시는 Lorenz-63입니다. 정답 flow map Φ와, 계수 ρ를 28 대신 28.01로 둔 "모델" Φ_θ를 비교합니다. 학습한 모델이 아니라, 한 스텝 오차가 아주 작은 학습 모델을 흉내 낸 것입니다. 참 상태에서 잰 한 스텝 상대 오차는 화면 위 숫자처럼 매우 작습니다.
청중 질문: 한 스텝 오차가 작으면 긴 궤적의 혼합층 두께도 정확할까요?

[click] 같은 초기 상태에서 두 모델을 600스텝 굴립니다. 처음에는 겹치다가 주황 선 근처에서 갈라집니다. 정확한 one-step prediction은 long-term stability를 보장하지 않습니다. 오차가 누적되거나 학습 때와 다른 state distribution에 도달할 수 있습니다. 혼돈계에서는 어떤 오차든 결국 커집니다.

[click] 그런데 긴 시간 동안 x가 어떤 값을 얼마나 자주 갖는지, 즉 분포를 비교하면 거의 같습니다. 그래서 chaotic system에서는 pointwise error뿐 아니라 energy spectrum, mixing statistics, invariant 같은 물리적으로 의미 있는 평가가 중요합니다.

[click] 정리: 한 스텝이 정확하다고 긴 rollout이 안정적이거나 통계가 맞는다는 보장은 없습니다. 무엇을 평가할지 먼저 정해야 합니다. (Part VI에서 RTI 혼합층 두께로 다시 이 질문을 합니다.)
-->

---
section: IV · Foundation models
clicks: 3
---

# Physics Foundation Models

<p class="subtitle">From task-specific models to foundation models</p>

<div class="grid grid-cols-[480px_1fr] gap-6 items-start">
<table class="gen"><tbody>
  <tr><th>generalize to a new…</th><th>example</th></tr>
  <tr><td>initial condition</td><td>new initial temperature or flow field</td></tr>
  <tr><td>parameter</td><td>new Reynolds number</td></tr>
  <tr><td>geometry</td><td>new obstacle or domain</td></tr>
  <tr><td>resolution</td><td>new spatial discretization</td></tr>
  <tr><td>physical regime</td><td>other stratification or flow regime</td></tr>
  <tr :class="{ hot: $clicks >= 1 }"><td>cross-system</td><td>transfer to another PDE family</td></tr>
  <tr :class="{ hot: $clicks >= 1 }"><td>sim-to-real</td><td>simulation data → experimental data</td></tr>
</tbody></table>
<div class="side15">
  <div>A typical surrogate is trained for one PDE, one geometry distribution, one parameter range: no guarantee it applies to a new system.</div>
  <div class="lbl muted">These are <b>separate evaluation settings</b>, not one ladder of difficulty.</div>
  <div v-if="$clicks >= 1" class="key">Foundation model: pretrain across many systems to improve <b>data efficiency</b> and <b>transfer</b> on new downstream problems.</div>
  <div v-if="$clicks >= 2" class="lbl">Always ask: is the test system <b>held out</b> from pretraining? Is it <b>zero-shot</b> or <b>fine-tuned</b>?</div>
  <div v-if="$clicks >= 3" class="llm">
    <div class="hd">unlike text for an LLM, physical fields come with</div>
    <span>units</span><span>scalar / vector / tensor</span><span>1D · 2D · 3D</span><span>resolutions</span><span>time scales</span><span>boundary conditions</span>
  </div>
</div>
</div>

<style>
.gen { width: 100%; border-collapse: collapse; font-size: 14px; }
.gen th { text-align: left; color: var(--blue); border-bottom: 2px solid var(--navy); padding: 4px 8px; }
.gen td { border-bottom: 1px solid var(--rule); padding: 5px 8px; }
.gen td:first-child { font-weight: 600; }
.gen tr.hot td { background: #fbe3d3; color: var(--c-focus); font-weight: 700; }
.gen tr.hot td:first-child { border-left: 4px solid var(--c-focus); }
.side15 { display: flex; flex-direction: column; gap: 12px; font-size: 14.5px; line-height: 1.5; }
.side15 .lbl { font-size: 14px; }
.side15 .key { font-size: 15px; }
.llm { display: flex; flex-wrap: wrap; gap: 6px; }
.llm .hd { width: 100%; font-size: 12.5px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.llm span { border: 1px solid var(--rule); border-radius: 12px; padding: 1px 10px; font-size: 13px; }
</style>

<!--
일반적인 surrogate는 특정 PDE, geometry distribution, parameter range에 맞추어 학습됩니다. 새로운 시스템에 같은 모델을 적용할 수 있다는 보장은 없습니다. 일반화에는 여러 종류가 있습니다: 초기조건, 파라미터, 형상, 해상도, 물리 영역, 다른 PDE family로의 전이, 시뮬레이션에서 실험으로의 전이. 이들은 단일 난이도 순서가 아니라 각각 독립적인 evaluation setting입니다.

[click] Foundation model은 다양한 시스템에 걸친 pretraining으로 새로운 downstream problem에 대한 data efficiency와 transferability를 개선하려는 접근입니다. 아래 두 줄, cross-system과 sim-to-real이 특히 이 접근이 노리는 곳입니다.

[click] 평가를 읽을 때는 pretraining system과 완전히 독립적인 held-out system인지, zero-shot인지 fine-tuning인지 구분해야 합니다.

[click] LLM의 text pretraining과 비교하면, physical field에는 다양한 단위, scalar/vector/tensor 변수, 공간 차원, 해상도, 시간 스케일, 경계조건이 있습니다. 한 모델이 이것들을 모두 받아들여야 합니다.
-->

---
section: IV · Poseidon & The Well
clicks: 1
---

# Poseidon and The Well

<p class="subtitle">A pretrained PDE model and a shared format for simulation data</p>

<div class="grid grid-cols-2 gap-6">
  <div class="card16">
    <div class="hd">Poseidon · model</div>
    <div>Pretrains one operator on many PDE <b>solution operators</b>, then adapts it to downstream tasks with few examples.</div>
  </div>
  <div class="card16">
    <div class="hd">The Well · data</div>
    <div>A collection of physics simulations (fields and trajectories) in one <b>common format</b>.</div>
    <div class="chips"><span>fluid dynamics</span><span>reaction–diffusion</span><span>astrophysics</span><span>acoustics</span><span>MHD</span></div>
    <div class="thumbs">
      <figure><img src="/figures/walrus-shear.png" alt="shear flow frame"><figcaption>shear flow</figcaption></figure>
      <figure><img src="/figures/walrus-mhd.png" alt="MHD turbulence frame"><figcaption>MHD</figcaption></figure>
      <figure><img src="/figures/walrus-grayscott.png" alt="Gray–Scott reaction–diffusion frame"><figcaption>Gray–Scott</figcaption></figure>
      <figure><img src="/figures/walrus-maze.png" alt="acoustics in a maze frame"><figcaption>maze acoustics</figcaption></figure>
    </div>
    <div class="tcap muted">frames from The Well datasets (via Walrus paper)</div>
  </div>
</div>
<div v-if="$clicks >= 1" class="key mt-4">The Well as a whole ≠ the corpus Walrus was actually pretrained on: Walrus uses 19 scenarios (18 from The Well + 1 FlowBench), with two Well sets held out.</div>

<Src>Herde et al., Poseidon, arXiv 2405.19101 · Ohana et al., The Well, NeurIPS 2024 Datasets (polymathic-ai.org/the_well) · McCabe et al. 2026 (Walrus), Tab. 6 (thumbnails: Walrus paper figures)</Src>

<style>
.card16 { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 12px 16px; display: flex; flex-direction: column; gap: 8px; font-size: 15px; line-height: 1.5; min-height: 190px; }
.card16 .hd { font-size: 13px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.chips { display: flex; flex-wrap: wrap; gap: 6px; }
.card16 .chips span { padding: 0 9px; }
.chips span { border: 1px solid var(--rule); border-radius: 12px; padding: 1px 10px; font-size: 13px; }
.thumbs { display: flex; gap: 10px; }
.thumbs figure { margin: 0; text-align: center; font-size: 12.5px; line-height: 1.3; white-space: nowrap; }
.thumbs img { height: 62px; width: auto; display: block; border-radius: 2px; }
.tcap { font-size: 11.5px; margin-top: -4px; }
</style>

<!--
Poseidon은 다양한 PDE solution operator에 대한 pretraining과 downstream adaptation을 보여주는 대표 사례입니다. 자세한 architecture는 생략합니다.
The Well은 여러 물리 시뮬레이션의 장과 궤적을 공통 형식으로 제공하는 데이터 모음입니다. 유체, 반응-확산, 천체물리, 음향, MHD 등을 담고 있습니다. 아래 네 장(shear flow, MHD, Gray–Scott, 미로 속 음향)은 Walrus 논문 그림에 실린 The Well 데이터셋의 한 프레임입니다.

[click] 주의: The Well 전체와 Walrus의 실제 pretraining corpus를 동일시하지 않습니다. Walrus는 19개 시나리오(The Well 18개 + FlowBench 1개)로 pretraining했고, The Well의 두 데이터셋은 downstream 평가용으로 남겨 두었습니다.
-->
