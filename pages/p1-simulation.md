---
section: Part 1 · Towards Faster Simulation
---

# We Already Know the Laws of Physics

<div class="laws">
  <div class="col">
    <div class="nm">Fluid Dynamics</div>
    <LawFigures kind="flow" />
    <Tex display e="\rho\dfrac{D\mathbf u}{Dt}=-\nabla p+\mu\nabla^2\mathbf u" />
  </div>
  <div class="col">
    <div class="nm">Electromagnetics</div>
    <LawFigures kind="em" />
    <Tex display e="\nabla\times\mathbf H=\mathbf J+\dfrac{\partial\mathbf D}{\partial t}" />
  </div>
  <div class="col">
    <div class="nm">Heat Transfer</div>
    <LawFigures kind="heat" />
    <Tex display e="\dfrac{\partial T}{\partial t}=\alpha\nabla^2 T" />
  </div>
</div>

<style>
.laws { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 34px; }
.laws .col { display: flex; flex-direction: column; align-items: center; gap: 14px; }
.laws .nm { font-size: 21px; font-weight: 700; color: var(--navy); }
.laws .katex-display { margin: 8px 0 0; font-size: 1.12em; min-height: 58px; display: flex; align-items: center; }
</style>

<!--
왼쪽은 원기둥을 지난 유체 뒤에 와류가 번갈아 생기는 모습이고, 가운데는 전기장 E와 자기장 B가 서로 수직으로 진동하며 전자기파가 전파되는 모습입니다. 오른쪽은 한쪽 끝을 가열한 막대로, 뜨거운 쪽에서 차가운 쪽으로 온도가 낮아집니다.

그림 아래에는 각각 Navier–Stokes 운동량 방정식, Maxwell 방정식 중 하나인 Maxwell–Ampère 법칙, 그리고 열방정식이 있습니다.

세 경우 모두 출발할 식을 알고 있습니다. 그런데 막대의 한쪽을 가열했을 때 10초 뒤 어디가 몇 도인지까지 알려면, 구체적인 조건을 넣고 식을 풀어야 합니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 4
---

# Simulation Workflow

<p class="subtitle">Where Does the Computation Repeat?</p>

<SimWorkflow :step="$clicks" />

<div class="key sw-key fade" :class="{ off: $clicks < 4 }">Simulation is an iterative process at multiple levels.</div>

<style>
.sw-key { position: absolute; left: 40px; bottom: 26px; font-size: 18px; }
</style>

<!--
실제 시스템에서 출발해 지배방정식을 세우고, 컴퓨터가 다룰 수 있게 이산화한 다음, 수치적으로 풀어서 얻은 물리장을 설계와 최적화에 사용합니다. 이 흐름을 위에서 아래로 한 번 따라가면 계산이 끝날까요?

[click]
가장 작은 고리는 **solver 안**에 있습니다. 반복 해법을 쓰면 수렴 기준을 만족할 때까지 값을 계속 갱신합니다.

[click]
결과를 봤더니 공간 해상도가 부족하면, 물리장에서 이산화 단계로 돌아가 메시를 더 촘촘하게 만듭니다.

[click]
물리적 가정을 재검토해야 한다면 지배방정식까지 거슬러 올라갑니다.

[click]
마지막 점선이 여러 갈래인 데 주목해 주세요. 설계 조건 하나를 바꾸면 지배방정식, 이산화, solver 중 여러 단계를 다시 거칠 수 있고, 그 안에서 작은 반복들이 또 돌아갑니다. 아래 문장처럼 시뮬레이션은 여러 수준에서 반복되는 과정입니다.
-->

---
section: Part 1 · Towards Faster Simulation
---

# Numerical Methods

<p class="subtitle">Finite Differences and Finite Elements</p>

<div class="nm2">
  <div class="half">
    <div class="hd">Finite Difference Method (FDM)</div>
    <FdmStencil />
    <div class="eqs">
      <Tex display e="u_{xx}(x_i,t_n)\approx\frac{\htmlClass{tc-field}{u_{i-1}^{n}}\htmlClass{tc-focus}{\,-\,2u_i^{n}}+\htmlClass{tc-field}{u_{i+1}^{n}}}{\Delta x^2}" />
      <Tex display e="u_i^{n+1}=u_i^n+r\big(\htmlClass{tc-field}{u_{i-1}^n}\htmlClass{tc-focus}{\,-\,2u_i^n}+\htmlClass{tc-field}{u_{i+1}^n}\big)" />
      <div class="note"><Tex e="r=\alpha\Delta t/\Delta x^2" /></div>
    </div>
  </div>
  <div class="half">
    <div class="hd">Finite Element Method (FEM)</div>
    <div class="fem"><MeshMessage state="fem" :width="400" /></div>
    <div class="eqs">
      <Tex display e="u_h(x,t)=\sum_j U_j(t)\,\htmlClass{tc-learned}{\phi_j(x)}" />
      <Tex display e="M\dot U+KU=F" />
      <div class="note"><Tex e="M" /> mass matrix · <Tex e="K" /> stiffness matrix · <Tex e="F" /> load vector</div>
    </div>
  </div>
</div>

<style>
.nm2 { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }
.nm2 .half { display: flex; flex-direction: column; align-items: center; }
.nm2 .hd { font-size: 17px; font-weight: 700; color: var(--blue); margin-bottom: 4px; }
.nm2 .fem { height: 210px; display: flex; align-items: center; }
.nm2 .eqs { font-size: 0.86em; display: flex; flex-direction: column; align-items: center; }
.nm2 .eqs .katex-display { margin: 3px 0; }
.nm2 .note { font-size: 13px; color: var(--fg-muted); }
</style>

<!--
이산화가 실제로 어떻게 생겼는지 보겠습니다. 왼쪽은 데워진 막대이고, 그중 일부를 확대해 격자점 i−1, i, i+1 세 개를 찍었습니다. 가운데 점의 다음 온도는 양옆 점과의 관계로 정해집니다. 양옆이 더 뜨겁다면 잠시 뒤 가운데 온도는 올라가겠죠.

**유한차분법**에서는 그림 아래 가중치 1, −2, 1처럼 양옆을 더하고 가운데 값을 두 번 뺍니다. 이 차이로 온도 분포의 굽은 정도를 근사해서, 아래 식처럼 다음 시각의 온도를 구합니다.

오른쪽 **유한요소법**에서는 판을 삼각형으로 나눕니다. 표시한 꼭짓점 j의 값을 바꾸면, 그 점을 공유하는 삼각형들 위에서 온도 분포가 함께 바뀝니다. 이 영역이 기저함수 φ_j가 0이 아닌 곳입니다.

이런 기저함수들을 더해 전체 장을 표현하고, 요소별 기여를 모으면 아래 행렬식 M U̇ + K U = F가 나옵니다. 두 방법 모두 공간을 더 잘게 나누면 구해야 할 값이 늘어납니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 1
---

# Computational Cost

<p class="subtitle">What Happens When We Halve the Grid Spacing?</p>

<div class="cc-tag">Explicit diffusion · Uniform grid · Fixed domain and time interval</div>

<div class="eqc cc-eq">

$$
\Delta t\leq\frac{\Delta x^2}{2d\alpha}=\Delta t_{\max}
\qquad
\Delta x\to\frac{\Delta x}{2}
\quad\Rightarrow\quad
\Delta t_{\max}\to\frac{\Delta t_{\max}}{4}
$$

</div>

<table class="ptab cc-tab">
  <thead><tr><th>Domain</th><th class="r">Grid points</th><th class="r">Time steps</th><th class="r">Total work</th></tr></thead>
  <tbody>
    <tr><td>1D rod</td><td class="r"><Tex e="\times 2" /></td><td class="r"><Tex e="\times 4" /></td><td class="r fade" :class="{ off: $clicks < 1 }"><b><Tex e="\approx 8\times" /></b></td></tr>
    <tr><td>3D solid</td><td class="r"><Tex e="\times 8" /></td><td class="r"><Tex e="\times 4" /></td><td class="r fade" :class="{ off: $clicks < 1 }"><b class="c-focus"><Tex e="\approx 32\times" /></b></td></tr>
  </tbody>
</table>

<style>
.cc-tag { display: inline-block; font-size: 14px; color: var(--fg-muted); border: 1px solid var(--rule); border-radius: 3px; padding: 2px 10px; margin-top: 6px; }
.cc-eq { font-size: 1.15em; margin: 14px 0 22px; }
.cc-tab { width: 640px; margin: 0 auto; font-size: 20px; }
.cc-tab td { padding: 12px 14px; }
</style>

<!--
왼쪽에서 쓴 명시적 열확산 계산을 계속 보죠. 위 태그처럼 균일 격자에서, 같은 공간을 같은 시간 동안 계산하되 격자 간격을 절반으로 줄여 보겠습니다.

1차원에선 점이 약 두 배가 됩니다. 그런데 위 식처럼 안정성 조건에 격자 간격의 **제곱**이 들어가서, 허용되는 최대 시간 간격 Δt_max는 4분의 1로 줄어듭니다. 안정성 한계에 맞춰 계산하면 시간 스텝도 네 배가 필요하죠.

[click]
그래서 전체 연산량은 1차원에선 약 여덟 배, 3차원에선 격자점 여덟 배에 시간 스텝 네 배를 곱해 **약 32배**가 듭니다.

이건 지금 본 균일 격자와 명시적 방법에서의 추산입니다. 이 계산을 설계 조건마다 반복한다면, 한 번 푼 경험을 다음 계산에 쓸 수 없을까요?
-->

---
section: Part 1 · Towards Faster Simulation
---

# Scientific Machine Learning

<p class="subtitle">Where Does Physics Enter?</p>

<div class="key sci-def">Scientific machine learning (SciML) combines machine learning with scientific data, domain knowledge, and numerical methods.</div>

<table class="ptab sci-tab">
  <thead><tr><th>Approach</th><th>How physics enters</th><th>Example methodology</th></tr></thead>
  <tbody>
    <tr><td><b>Loss</b></td><td>PDE residuals and boundary conditions</td><td>Physics-Informed Neural Network (PINN)</td></tr>
    <tr><td><b>Architecture</b></td><td>Symmetry, locality, mesh connectivity</td><td>MeshGraphNets</td></tr>
    <tr><td><b>Data</b></td><td>Simulation results or experimental observations</td><td>Fourier Neural Operator (FNO)</td></tr>
    <tr><td><b>Hybrid algorithm</b></td><td>Learned component + numerical solver</td><td></td></tr>
  </tbody>
</table>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a> · <a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a> · <a href="https://openreview.net/forum?id=c8P9NQVtmnO" target="_blank">Li et al., ICLR 2021</a></Src>

<style>
.sci-def { font-size: 19px; margin: 18px 0 26px; font-weight: 600; }
.sci-tab { font-size: 18px; }
.sci-tab td { padding: 13px 12px; }
.sci-tab td:first-child { color: var(--navy); width: 190px; }
</style>

<!--
이런 문제에 머신러닝을 과학 데이터, 물리 지식, 수치해법과 함께 쓰는 분야를 **Scientific Machine Learning**, 줄여서 SciML이라고 합니다.

이 표는 물리 지식이 어디에 들어가는지를 기준으로 읽어 주세요. 첫 줄 Physics-Informed Neural Network, 줄여서 **PINN**은 방정식의 잔차와 경계조건을 손실함수에 넣고, 둘째 줄 MeshGraphNets는 메시의 연결 관계를 모델 구조에 반영합니다.

셋째 줄 FNO는 여기서 시뮬레이션이나 실험으로 얻은 입출력 쌍을 학습합니다. 마지막 줄처럼 수치해법을 유지하면서 그중 일부 계산을 학습 모델에 맡기는 방식도 있습니다.

한 방법이 여러 행에 걸칠 수도 있습니다. 먼저 정답을 모르는 곳에서도 방정식을 활용하는 PINN부터 보겠습니다.
-->
