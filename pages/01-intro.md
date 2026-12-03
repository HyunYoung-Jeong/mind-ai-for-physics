---
layout: section
heading: "I. Introduction"
band: navy
---

<div class="sec-subtitle">Why AI for Physics?</div>

<div class="sec-q">Can AI go beyond solving physical equations<br>and actually learn the <span class="c-focus">principles</span> of physics?</div>

<div class="sec-sub">Part I &nbsp;·&nbsp; shared mathematics across physics and AI, the cost of simulating it, and what "Scientific ML" covers</div>

<style>
.sec-q { font-size: 26px; font-weight: 700; color: var(--navy); line-height: 1.4; margin: 40px 0 22px; }
.sec-sub { font-size: 15px; color: var(--fg-muted); }
</style>

<!--
발표 전체의 질문입니다. AI가 물리 방정식을 푸는 것을 넘어, 그 방정식이 표현하는 원리까지 배울 수 있을까요?
-->

---
section: Introduction
clicks: 2
---

# Shared Mathematics

<p class="subtitle">Different Physics, Shared Mathematics</p>

<div class="qframe mb-3">Injected holes, a drop of dye, a hot spot on a plate: which term do their equations share?</div>

<DiffusionScenes />

<div v-if="$clicks >= 2" class="common">
  <Tex e="\partial_t u=D\,\htmlClass{lap}{\nabla^2 u}" />
  <span>Around the hottest, densest, darkest spot, what does this term do?</span>
</div>

<Src :badge="['schematic scenes']">standard equations under the assumptions in the notes · noising: Fokker–Planck eq. of dz = f dt + g(t) dW</Src>

<style>
.common { display: flex; align-items: center; gap: 22px; margin-top: 12px; padding: 6px 14px; background: #fbe3d3; border-radius: 4px; font-size: 15px; }
.common :deep(.katex) { font-size: 1.35em; }
.common :deep(.lap) { color: var(--c-focus); background: #fff8; border-radius: 3px; padding: 0 2px; }
</style>

<!--
다양한 과목들을 듣다 보면, 각 과목에서 다루는 현상들이 공통된 수학적 구조를 가지거나, 같은 방정식에 조금씩의 항만 각 상황에 맞게 추가되는 경험을 해 보셨을 겁니다. 저는 이 경험을 diffusion equation으로 시각화해 봤습니다.
먼저 네 장면만 보여 드립니다. 금속판의 뜨거운 점, 반도체에 국소적으로 주입된 정공, 흐르는 물에 떨어진 염료, 그리고 점차 노이즈가 더해지는 이미지입니다.

[click] 각 그림 아래에 시간에 따라 변하는 양과 식을 엽니다. 금속판은 온도 T, n형 반도체는 평형 농도를 초과한 소수 정공 농도 Δp, 물속 염료는 농도 c, 생성형 AI의 forward noising에서는 데이터 공간에서 표본을 발견할 확률밀도 ρ입니다.
가정: 열은 일정한 열확산계수 α, 내부 발열 없음. 반도체는 균일한 준중성 영역의 저준위 주입, drift 생략, D_p와 수명 τ_p 일정, G는 초과 캐리어 생성률. 유체는 비압축성, 염료는 흐름을 바꾸지 않는 passive scalar, D_c 일정.
AI 패널: 한 표본은 경로 위의 점, ρ는 표본들의 분포입니다. 이 식은 forward SDE dz = f(z,t)dt + g(t)dW에서 등방적 잡음 세기 g(t)가 시간에만 의존할 때의 Fokker–Planck 방정식입니다. z의 축은 데이터 좌표입니다. 생성할 때에는 보통 이 분포의 score 등 reverse dynamics에 필요한 정보를 학습합니다.

[click] 네 식의 Laplacian 항만 같은 색으로 짚습니다. 공통 형태는 ∂_t u = D∇²u입니다. ∇²는 각 공간 방향의 이차미분을 더합니다. 봉우리 꼭대기처럼 주변보다 높고 아래로 굽은 곳에서는 순수 확산이 값을 낮춥니다. 질문: 뜨거운 곳, 정공이 많은 곳, 염료가 진한 곳 주변에서는 무엇이 달라질까요?
-->

---
section: Introduction
clicks: 2
---

# Diffusion

<p class="subtitle">Four systems starting from the same initial state</p>

<TermPanels :kinds="['diff', 'rea', 'adv', 'src']" :presets="[0, 0.3, 0.3]" controls :size="160"
  :mass="$clicks >= 2" :centers="$clicks >= 2" />

<div class="cap1b muted">same u₀ (center ✛), D, window and color range · <span class="c-field">teal = shared diffusion term</span> · <b class="c-focus">bold orange = added term</b></div>

<Src badge="computed">exact: B (variance σ₀² + 2Dt), e<sup>−λt</sup>B with λt* = ln 2, B(x − vt, t) · source: Duhamel sum, M = M(0) + qt · D = 0.02, v = 1.2, t* = 0.3</Src>

<style>
.cap1b { font-size: 13.5px; margin-top: 4px; }
</style>

<!--
네 칸 모두 지금은 똑같습니다. (질문은 말로만: 재생하면 어느 칸에서는 얼룩이 이동하고, 어느 칸에서는 물질의 양 자체가 줄어들까요?)
왼쪽 위의 순수 확산(국소적으로 데운 판)을 기준으로 놓고, 나머지 세 칸에는 같은 확산항에 한 항씩 더했습니다. 오른쪽 위는 주입을 멈춘 뒤 재결합하는 정공(−λu), 왼쪽 아래는 오른쪽으로 흐르는 물속 염료(−v·∇u), 오른쪽 아래는 정지한 물에 염료를 계속 공급하는 경우(+S(x))입니다. 네 칸 모두 같은 무차원 농도 또는 온도 분포 u₀를 씁니다. 1장에서 본 생성형 AI의 확률밀도는 데이터 공간의 사례로 두고, 여기서는 실제 공간에서 바뀌는 항의 효과를 비교합니다. 십자는 같은 초기 중심입니다. 공통 확산항은 한 색, 더한 항은 굵게 표시했습니다.

[click] 네 칸이 같은 시계로 움직이고 미리 표시한 시각 t*에서 함께 멈춥니다. 네 칸을 나란히 비교합니다. 봉우리가 낮아진 경우, 이동한 경우, 새 물질이 쌓이는 경우가 보입니다.

[click] 각 칸에 M(t)/M(0)와 현재 중심(주황 점선 원)을 표시합니다. 공급 칸의 작은 주황 실선 원은 공급점입니다. 순수 확산은 1: 중심은 그대로, 넓고 낮아졌을 뿐 전체 적분은 보존됩니다. 재결합은 1/2(λt* = ln 2가 되게 설정): 중심과 상대적인 폭은 같지만 초과 정공의 총량이 줄었습니다. 이류는 1: 봉우리가 처음 위치의 십자에서 화살표 v t*만큼 오른쪽으로 벗어났고 총량은 그대로입니다. 공급은 1.25: 공급점이 처음 중심(십자)에 고정되어 있어, 원래 얼룩이 퍼지는 동안 같은 자리에 새 염료가 계속 더해집니다. 그래서 중심은 그대로인데 가운데가 계속 진하게 유지되고 총량이 늘어납니다(M(t) = M(0) + qt).
그림: 무한 평면의 일부를 보여주는 창이고 M(t)는 평면 전체의 적분입니다. 순수 확산 해를 B(x,t)라 두면 각 축의 분산은 σ₀² + 2Dt, 재결합은 e^(−λt)B, 이류는 B(x − vt, t)입니다. 공급항은 초기 중심에 고정한 좁은 Gaussian으로 두고 면적분이 일정한 공급률 q가 되게 했으며, 매 순간 주입된 양을 남은 시간만큼 확산시켜 누적했습니다. 색 범위는 네 칸 공통입니다.
재생·정지·시간 슬라이더·Reset은 항상 네 칸에 함께 작용하고, 클릭하거나 재진입하면 프리셋으로 돌아갑니다. 4장의 양 끝 온도가 고정된 1차원 막대는 그 장의 경계조건에 맞는 해를 따로 씁니다.
-->

---
section: Introduction
clicks: 2
---

# Advection and Decay

<p class="subtitle">What Changes When We Add a Term?</p>

<div class="eq1c">Added to the left case: <Tex e="\htmlClass{add}{-\lambda u}" /></div>

<div class="grid grid-cols-[520px_1fr] gap-6 items-start">
<TermPanels :kinds="['adv', 'advrea']" :presets="[0.3, 0.3, 0.3]" :size="220" :hide="$clicks === 0 ? [1] : []" :mass="$clicks >= 1" :centers="$clicks >= 1" />
<div class="side1c">
  <div v-if="$clicks === 0" class="qframe">The cross marks where the dye started. Will the right blob travel <b>less far</b>, or go <b>just as far and fade</b>?</div>
  <div v-if="$clicks >= 1" class="key">Both centers sit at <Tex e="\mathbf x_0+\mathbf v t_*" />; the decaying one holds <b>half</b> the amount.</div>
  <div v-if="$clicks >= 2" class="cons">
    <div class="hd">Why the same term everywhere</div>
    <Tex e="\partial_t u+\nabla\!\cdot\mathbf J=S,\quad \mathbf J=-D\nabla u\ \text{(Fick)}" />
    <Tex e="\Rightarrow\ \partial_t u=\nabla\!\cdot(D\nabla u)+S" />
    <div class="lbl muted">S = 0 → pure diffusion · heat: Fourier's law gives the same form</div>
  </div>
</div>
</div>

<Src badge="computed">same t*, D, v, λ (λt* = ln 2) and color range as the previous slide · exact Gaussian shifted by vt, ×e<sup>−λt</sup></Src>

<style>
.eq1c { font-size: 22px; margin: 0 0 12px; }
.eq1c :deep(.dif) { color: var(--c-field); }
.eq1c :deep(.add) { color: var(--c-focus); font-weight: 700; }
.side1c { display: flex; flex-direction: column; gap: 10px; font-size: 14.5px; line-height: 1.5; }
.side1c .key { font-size: 15px; }
.cons { display: flex; flex-direction: column; gap: 4px; font-size: 14px; padding: 6px 10px; border: 1px solid var(--rule); border-radius: 4px; }
.cons .hd { font-size: 12.5px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
</style>

<!--
1b에서 멈춘 시각 t*의 '확산+이류' 패널을 왼쪽에 고정했습니다. 오른쪽은 같은 초기 얼룩과 같은 유속을 주되, 염료가 이동하면서 일정한 비율로 분해되는 경우입니다. 오른쪽 결과는 가려 두고, 식에서 마지막 항 −λu를 짚습니다.
질문: 왼쪽의 십자는 염료가 처음 있던 자리입니다. 오른쪽 얼룩은 왼쪽보다 덜 멀리 갈까요? 같은 거리까지 가서 더 옅어질까요?

[click] 같은 t*의 오른쪽 결과를 엽니다. 두 중심 표식(주황 점선 원)을 같은 좌표에서 비교합니다. 일정한 유속이므로 두 중심은 모두 x₀ + v t*이고, 일정한 감쇠가 있는 오른쪽만 총량이 절반입니다. 그림은 1b와 같은 색 범위에서 e^(−λt*)B(x − vt*, t*)로 그렸습니다. (이 장에 직접 진입해도 오른쪽 답이 가려진 상태로 시작합니다.)

[click] (확장판) 왜 분야마다 같은 항이 나올까요? 농도 수지 ∂_t u + ∇·J = S에 Fick의 법칙 J = −D∇u를 넣으면 ∂_t u = ∇·(D∇u) + S입니다. 상수 D에서는 이 식이 1b 오른쪽 아래의 공급 패널에 해당하고, S = 0이면 왼쪽 위의 순수 확산식이 됩니다. 열에서도 에너지 수지와 Fourier의 열전도 법칙으로 같은 형태를 얻습니다.
1d로 넘기는 말: "우리는 유속이 중심을 옮기고 감쇠가 총량을 줄인다는 걸 따로 보고 두 효과가 겹친 결과를 예상했습니다. 각각의 경우만 학습한 모델도 이 조합을 예측할 수 있을까요?"
-->

---
section: Introduction
clicks: 1
---

# Learning Across Systems

<p class="subtitle">Can One Model Reuse What It Learned?</p>

<ReuseRows />

<div v-if="$clicks >= 1" class="reuse-q">
  <div class="qframe">Same start, different futures: can what was learned on heat be reused for recombining holes?</div>
</div>

<Src badge="computed fields">right column: exact solution at the same t (λ = 0.8, v = 0.5), brighter color range · model boxes are a question, not trained models</Src>

<style>
.reuse-q { margin-top: 8px; }
.reuse-q .qframe { font-size: 15px; }
</style>

<!--
열·정공·염료의 세 줄마다 왼쪽에 초기 분포와 조건, 가운데에 따로 학습한 모델, 오른쪽에 같은 시각의 예측장을 놓았습니다(오른쪽은 각 조건의 정확해입니다).

[click] 세 모델 상자를 하나로 모읍니다. 각 줄의 유속·수명·경계조건 표시는 그대로 둡니다. 같은 얼룩에서 시작했는데 한 경우에는 오른쪽으로 움직이고 다른 경우에는 제자리에서 옅어졌죠. 첫 장만 본 모델은 어느 쪽을 예측해야 할까요? 방정식의 계수와 경계조건, 또는 움직임을 구별할 만큼의 관측 이력이 필요합니다. 그런 정보를 주면, 열에서 배운 확산을 재결합이 있는 반도체에서도 쓸 수 있을까요?
여기서 검증하고 싶은 것은 새 조건이나 새 물리항의 조합으로 옮겼을 때의 예측입니다. PDE에 항을 더해도 각 항을 따로 푼 해를 단순히 더할 수 있는 것은 아닙니다.
전환: "이 질문에 답하려면, 먼저 막대 하나의 미래를 어떻게 계산하는지부터 봅시다." 2장에서 같은 확산항을 이웃한 세 격자점의 값으로 계산합니다.
-->

---
section: Introduction
clicks: 4
---

# Simulation Cost

<p class="subtitle">Why Is Simulation Expensive?</p>

<div class="flow">
  <template v-for="(b, i) in ['Physical system', 'Governing equations', 'Discretization', 'Numerical solver', 'Physical fields', 'Design / optimization']" :key="b">
    <div class="fbox" :class="{ hot: $clicks >= 1 && i >= 2 }">{{ b }}</div>
    <span v-if="i < 5" class="farr">→</span>
  </template>
</div>
<div class="loop layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
  <svg viewBox="0 0 900 34" width="900" height="34"><path d="M845,2 L845,24 L330,24 L330,6" fill="none" stroke="var(--c-focus)" stroke-width="2.5" marker-end="url(#lp-a)" />
  <defs><marker id="lp-a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-focus)" /></marker></defs></svg>
  <span>change geometry or conditions → mesh and solve again</span>
</div>

<div class="gov layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
  <Tex e="\htmlClass{tc-physics}{\mathcal{N}}[\htmlClass{tc-field}{u};a]=0,\quad \htmlClass{tc-physics}{\mathcal{B}}[\htmlClass{tc-field}{u}]=b,\quad \htmlClass{tc-field}{u}(x,0)=u_0(x)" />
  <span class="roles"><span class="c-field">u</span> field · <span>a</span> coefficients, material · <span class="c-physics">𝒩</span> PDE operator · <span class="c-physics">ℬ</span> boundary operator</span>
</div>

<div class="solvers">
  <div class="sc layer" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
    <div class="hd">FDM: derivatives from neighbouring grid values</div>
    <SolverSketch kind="fdm" :w="230" />
    <div class="fm"><Tex e="u_{xx}(x_i)\approx\dfrac{u_{i+1}-2u_i+u_{i-1}}{\Delta x^2}" /></div>
    <div class="fm"><Tex e="u_i^{n+1}=u_i^n+r\,(u_{i+1}^n-2u_i^n+u_{i-1}^n)" /></div>
    <div class="fm"><Tex e="r=\dfrac{\kappa\,\Delta t}{\Delta x^2}\le\dfrac12" /></div>
  </div>
  <div class="sc layer" :style="{ opacity: $clicks >= 3 ? 1 : 0 }">
    <div class="hd">FEM: a mesh, local basis functions, one linear system</div>
    <SolverSketch kind="fem" :w="262" />
    <div class="fm"><Tex e="u_h(x)=\textstyle\sum_j U_j\,\phi_j(x)\ \Longrightarrow\ K\,U=F" /></div>
    <div class="fm sm muted">K: sparse, one row per node · fine meshes → millions of unknowns</div>
  </div>
</div>
<div v-if="$clicks >= 4" class="cost">Halve Δx: 2<sup>d</sup>× unknowns, and the explicit step needs Δt ≤ Δx²/(2dκ), so 4× more steps → <b>8× work in 1D, 32× in 3D</b>, for every new design.</div>

<Src :badge="$clicks >= 2 ? 'schematic sketches' : []">FDM: standard 3-point stencil, explicit (FTCS) stability r ≤ 1/2 · FEM: seeded mesh and closed-form field, not solver output</Src>

<style>
.flow { display: flex; align-items: center; gap: 6px; }
.fbox { flex: 1; min-height: 42px; display: grid; place-items: center; text-align: center; font-size: 13px; font-weight: 600; color: var(--navy); border: 1.5px solid var(--key-line); border-radius: 4px; padding: 3px; transition: background var(--t-fast); }
.fbox.hot { background: #fbe3d3; border-color: #f0a46e; }
.farr { color: var(--fg-muted); }
.loop { position: relative; height: 32px; margin-top: -2px; }
.loop span { position: absolute; left: 420px; top: 9px; font-size: 13px; color: var(--c-focus); background: #fff; padding: 0 6px; }
.gov { display: flex; align-items: baseline; gap: 14px; font-size: 16px; margin: 2px 0 8px; }
.roles { font-size: 12.5px; color: var(--fg-muted); }
.solvers { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }
.sc .hd { font-size: 13.5px; font-weight: 700; color: var(--blue); margin-bottom: 2px; }
.fm { font-size: 15px; margin-top: 2px; }
.fm.sm { font-size: 12.5px; }
.cost { font-size: 14px; margin-top: 6px; padding: 4px 10px; background: #fbe3d3; border-radius: 4px; }
</style>

<!--
기존 계산물리의 흐름입니다. 물리 시스템을 지배방정식으로 모델링하고, 초기·경계조건을 주고, 공간과 시간을 이산화해 수치해를 구합니다.

[click] 설계와 최적화에서는 조건을 바꿀 때마다 이 고리를 다시 돕니다. 형상이나 경계조건을 바꾸면 격자를 다시 만들고 solver를 다시 돌립니다. 식으로는 u가 미지의 물리장, a가 계수나 물성, 𝒩이 PDE 연산자, ℬ가 경계 연산자입니다. (선택: 온실 열교환기 CFD나 돈사 환기 해석 경험을 한 문장으로. 계산 시간은 실제 로그가 있을 때만 말합니다.)

[click] Solver 안에서는 무슨 일이 일어날까요? 유한차분법(FDM)은 미분을 이웃 격자값의 차이로 바꿉니다. 이계도함수는 (u_{i+1} − 2u_i + u_{i−1})/Δx², 가중치 1, −2, 1입니다. 열방정식을 시간에 대해 명시적으로 풀면 u_i^{n+1} = u_i^n + r(…), r = κΔt/Δx²인데, r ≤ 1/2이어야 안정합니다.

[click] 유한요소법(FEM)은 영역을 삼각형 같은 요소로 나누고, 각 노드에 하나씩 국소 기저함수 φ_j를 둡니다(남색 굵은 테두리가 φ_j가 0이 아닌 영역). 해를 Σ U_j φ_j로 근사하면 큰 희소 선형계 KU = F가 됩니다. 노드 하나당 한 행이라, 세밀한 격자에서는 미지수가 수백만 개가 됩니다.

[click] 비용이 왜 커지는지: Δx를 절반으로 줄이면 미지수가 2^d배, 명시적 시간 적분은 Δt ≤ Δx²/(2dκ) 때문에 스텝이 4배. 1차원에서 8배, 3차원에서 32배입니다. 암시적 방법은 이 스텝 제한을 피하지만 매 스텝 큰 선형계를 풀어야 합니다. 그리고 이 비용을 설계를 바꿀 때마다 다시 냅니다. (그림 두 개는 개략도입니다.)

전환: "그럼 surrogate를 쓰면 이 비용이 사라질까요?"
-->

---
section: Introduction
clicks: 1
---

# Surrogate Models

<p class="subtitle">When Does a Surrogate Pay Off?</p>

<div class="recap">Every design change → mesh and <b>solve again</b>. A surrogate moves that cost up front.</div>

<div class="amort2">
  <AmortizationChart :show="3" style="width: 470px" />
  <div class="amtx">
    <div><b>Classical</b>: every design change is a new full solve.</div>
    <div class="cf"><Tex e="C_{\rm classical}=N\,C_{\rm solve}" /></div>
    <div class="mt-3"><b class="c-learned">Surrogate</b>: pay for data (many solves) + training once, then cheap queries.</div>
    <div class="cf"><Tex e="C_{\rm surrogate}=C_{\rm data}+C_{\rm train}+N\,C_{\rm infer}" /></div>
    <div class="mt-4 cf be">break-even <Tex e="\htmlClass{c-focus}{N^*}=\dfrac{C_{\rm data}+C_{\rm train}}{C_{\rm solve}-C_{\rm infer}}" /></div>
  </div>
</div>

<div v-if="$clicks >= 1" class="takeaway">Surrogate model도 데이터 생성과 학습 비용이 든다. 반복해서 질의할 때만 그 비용이 상쇄된다.</div>

<Src badge="schematic">cost model from the seminar notes · unit costs are illustrative, not measured</Src>

<style>
.recap { font-size: 15px; color: var(--fg-muted); margin-bottom: 14px; }
.amort2 { display: grid; grid-template-columns: 470px 1fr; gap: 36px; align-items: center; }
.amort2 :deep(svg) { width: 100%; height: auto; }
.amort2 :deep(.fx) { display: none; }
.amtx { font-size: 16px; line-height: 1.5; }
.amtx .cf { font-size: 16px; margin-top: 4px; }
.amtx .be { font-size: 17px; }
</style>

<!--
그런데 SciML surrogate도 공짜가 아닙니다. 학습 데이터를 만들려면 solver를 여러 번 돌려야 하고, 학습 비용도 듭니다. 고전적 비용은 N번 풀면 N·C_solve, surrogate는 C_data + C_train + N·C_infer입니다. 그래프에서 surrogate 직선의 시작점이 초기 비용입니다. 그림의 숫자는 예시입니다. (슬라이더로 초기 비용을 바꿔 보일 수 있습니다.)
두 직선이 만나는 손익분기점 N* = (C_data + C_train)/(C_solve − C_infer)를 넘어야 이득입니다.

[click] 핵심은 한 번의 문제 풀이가 아니라, 반복 질의에서 비용을 상쇄하는 것입니다.
전환: "매번 처음부터 푸는 대신, 신경망은 무엇을 배울 수 있을까요?"
-->

---
section: Introduction
clicks: 3
---

# Scientific Machine Learning

<p class="subtitle">What Is Scientific Machine Learning?</p>

<div class="tasks">AI for Physics: <span>forward simulation</span><span>inverse problems</span><span>design optimization</span><span>experimental automation</span><span>scientific discovery</span></div>

<div class="key mt-4">SciML combines scientific data, domain knowledge, numerical methods and ML. A physics-informed loss is one option, not the definition.</div>

<div class="ways layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
  <div><b>Loss</b><span>PDE residual, boundary conditions, conservation penalties</span><em>e.g. PINN</em></div>
  <div><b>Architecture</b><span>symmetry, equivariance, locality, mesh connectivity</span><em>e.g. FNO, MeshGraphNet, Walrus</em></div>
  <div><b>Data</b><span>numerical simulations or real measurements</span><em>e.g. The Well, Walrus, the lab tank</em></div>
  <div><b>Hybrid</b><span>a learned component inside a classical solver</span><em>not covered in depth</em></div>
</div>

<div v-if="$clicks >= 2" class="scope sm">This talk: <b>forward simulation</b> → <b>many systems</b> → <b>physical understanding</b> <span class="muted">· inverse design: Part III</span></div>
<div v-if="$clicks >= 3" class="qframe mt-3">On the rod we know the temperature at only a few points. How could a network use the heat equation to fill in the rest?</div>

<style>
.tasks { font-size: 14px; color: var(--fg-muted); display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.tasks span { border: 1px solid var(--rule); border-radius: 12px; padding: 1px 10px; color: var(--fg); }
.ways { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-top: 22px; }
.ways > div { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 10px 12px; display: flex; flex-direction: column; gap: 6px; font-size: 14.5px; min-height: 150px; }
.ways b { color: var(--blue); font-size: 17px; }
.ways em { font-style: normal; font-size: 12px; color: var(--fg-muted); margin-top: auto; }
.scope { margin-top: 20px; font-size: 16px; padding: 8px 12px; background: #fbe3d3; border-radius: 4px; }
.scope.sm { margin-top: 8px; font-size: 13.5px; padding: 4px 12px; }
.ways > div { min-height: 128px !important; }
</style>

<!--
AI for Physics에는 forward simulation, inverse problem, 설계 최적화, 실험 자동화, 과학적 발견이 모두 들어갑니다.
SciML은 과학 데이터, 도메인 지식, 수치해석, 머신러닝을 결합하는 접근입니다. 반드시 physics-informed loss를 써야 하는 것은 아닙니다.

[click] 물리 지식이 모델에 들어가는 길은 네 가지입니다. 손실 함수에 방정식 잔차나 경계조건을 넣거나, 구조에 대칭성·국소성·격자 연결을 넣거나, 데이터로 시뮬레이션이나 실제 관측을 쓰거나, 학습된 부분을 고전 solver와 결합합니다. 카드 아래에 오늘 어느 슬라이드에서 다시 나오는지 적어 두었습니다.

[click] 이번 발표는 forward simulation에서 출발해, 여러 물리계에 걸친 dynamics 학습, 그리고 물리적 이해의 문제로 넓혀 갑니다. Inverse design은 소자 사례에서 짧게 다룹니다.

[click] 전환: "앞에서는 이웃 격자점의 온도로 다음 순간을 계산했습니다. 같은 막대에서 몇 곳의 온도만 알고 있을 때, 신경망이 그 사이를 채우도록 열방정식을 어떻게 쓸 수 있을까요?" 4장의 막대 위에 관측 위치를 찍습니다.
-->
