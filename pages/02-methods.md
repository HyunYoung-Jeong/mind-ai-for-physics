---
layout: section
heading: "II. Fundamental Methods of SciML"
band: green
---

<div class="sec-q">One rod, ends held at 0°. Move where we heat it.</div>

<div class="rodrow">
  <div class="m"><b>one initial condition → its solution</b><span>Continuous- and discrete-time PINN</span></div>
  <div class="m"><b>many initial conditions → an operator</b><span>DeepONet · FNO</span></div>
  <div class="m"><b>one step on a mesh</b><span>MeshGraphNet</span></div>
</div>

<div class="sec-sub mt-6">Part II &nbsp;·&nbsp; each method read through its original paper's figure</div>

<style>
.sec-q { font-size: 26px; font-weight: 700; color: var(--navy); margin: 40px 0 26px; }
.rodrow { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.rodrow .m { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px; font-size: 15px; }
.rodrow b { color: var(--blue); font-size: 16px; }
.sec-sub { font-size: 15px; color: var(--fg-muted); }
</style>

<!--
공통 예시는 양 끝을 0도로 유지하는 막대입니다. 처음 데운 위치를 바꾸면서 세 가지를 구별합니다. 한 초기조건의 해, 여러 초기조건을 해에 대응시키는 연산자, 메시 위의 한 스텝 변화. 각 방법은 원 논문의 그림으로 읽습니다. 수식 세부는 부록에 있습니다.
-->

---
section: II · Continuous-time PINN
clicks: 1
---

# Continuous-Time PINN

<p class="subtitle">What Problem Does a PINN Solve?</p>

<div class="grid grid-cols-[minmax(0,1fr)_400px] gap-6">
<div class="lcol">

<div class="setup">
  <div class="qframe">We only measured the rod's initial temperature. Many temperature fields match it. Which are possible?</div>
  <div class="hd">Problem setup: a parametrized, nonlinear PDE</div>

$$
\underbrace{\htmlClass{tc-field}{u}_t}_{\text{rate of change}}+\underbrace{\htmlClass{tc-physics}{\mathcal N[\,u\,;\lambda]}}_{\text{the known physics}}=0,
\qquad x\in\Omega\subset\mathbb R^D,\ t\in[0,T]
$$

  <ul class="defs">
    <li><Tex e="\htmlClass{tc-field}{u(t,x)}" />: the <b>latent (hidden) solution</b>, known only through sparse data</li>
    <li><Tex e="\htmlClass{tc-physics}{\mathcal N[\cdot\,;\lambda]}" />: a <b>nonlinear operator parametrized by λ</b> (spatial derivatives, nonlinear terms)</li>
    <li>rod: <Tex e="\mathcal N[u;\lambda]=-\lambda\,u_{xx},\ \lambda=\kappa" /> <span class="muted">(linear case)</span></li>
    <li>Burgers: <Tex e="\mathcal N[u;\lambda]=\lambda_1 u\,u_x-\lambda_2 u_{xx},\ \lambda=(\lambda_1,\lambda_2)" /></li>
  </ul>
</div>

<div v-if="$clicks >= 1" class="sd mt-2"><b>solution</b>: λ, IC/BC given → find u <span class="muted">(today)</span> · <b>discovery</b>: also fit λ</div>

</div>
<div><PinnDomain :step="0" /></div>
</div>

<Src :badge="['computed']">rod: exact sine-series initial condition, κ = 1, ends at 0 · Raissi, Perdikaris &amp; Karniadakis, arXiv 1711.10561 §1 (setup, Burgers 𝒩), Eq. (1); JCP 2019 §§2–3</Src>

<style>
.lcol .katex-display { margin: 8px 0 8px; text-align: left; }
.net { font-size: 15px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.mlp { border: 1.5px solid var(--c-learned); color: var(--c-learned); border-radius: 4px; padding: 0 8px; }
.pts { width: 100%; border-collapse: collapse; font-size: 13.5px; margin: 10px 0 10px; }
.pts td { border-bottom: 1px solid var(--rule); padding: 4px 6px; }
.pts td:first-child { color: var(--fg-muted); width: 52%; }
.lcol .key { font-size: 17px; }
.setup .qframe { font-size: 14.5px; padding: 4px 10px; }
.setup .hd { font-size: 13px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; margin-top: 12px; }
.setup .katex-display { margin: 6px 0 4px; font-size: 0.8em; text-align: left; }
.defs { font-size: 14px; line-height: 1.55; margin: 0; padding-left: 18px; }
.defs li { margin: 2px 0; }
.compact { font-size: 17px; margin-bottom: 10px; }
.loss-sm { font-size: 15px; margin-top: 6px; }
.sd { font-size: 15px; line-height: 1.6; padding: 6px 12px; border-left: 3px solid var(--blue); }
.defs { font-size: 14.5px !important; }
</style>

<!--
출발 질문: 양 끝을 0도로 유지한 막대에서 처음 온도만 측정했습니다. 이 측정값들과 맞는 온도장은 많습니다. 그중 어떤 것이 가능한 해일까요? 가능한 온도장은 막대 내부에서 u_t = κu_xx를 따라야 합니다. 관측이 드물어도 이미 아는 방정식으로 후보를 좁힐 수 있다는 것이 Raissi 등의 출발점입니다.
문제 설정: 논문은 매개변수화된 비선형 PDE u_t + 𝒩[u;λ] = 0 (x ∈ Ω ⊂ ℝ^D, t ∈ [0,T])을 다룹니다. u(t,x)는 잠재(숨은) 해로, 드문 관측으로만 알 수 있는 우리가 구하려는 장입니다. 𝒩[·;λ]는 λ로 매개변수화된 비선형 연산자로, 공간 미분과 비선형 항을 담습니다. 막대에서는 𝒩[u;λ] = −λu_xx이고 λ = κ입니다(이 경우는 선형). 논문의 동기 예인 Burgers에서는 𝒩[u;λ] = λ₁uu_x − λ₂u_xx, λ = (λ₁, λ₂)입니다. 이 틀은 보존 법칙, 확산, 이류-확산-반응계, kinetic 방정식을 포괄합니다. 잔차 f는 이 식의 좌변 그 자체로 정의됩니다.


[click] 이 발표에서 주로 다루는 data-driven solution은 λ와 초기·경계조건을 주고 u를 구합니다. 논문의 두 번째 문제인 data-driven discovery에서는 관측으로부터 가정한 방정식 안의 미지 계수 λ도 추정합니다.
전환: "그러면 신경망은 이 방정식을 어디에서 쓸까요?"
-->

---
section: II · Continuous-time PINN
clicks: 3
---

# Continuous-Time PINN

<p class="subtitle">Where Does the Physics Enter?</p>

<div class="grid grid-cols-[minmax(0,1fr)_400px] gap-6">
<div class="lcol">

<div class="compact"><Tex e="\htmlClass{tc-field}{u}_t+\htmlClass{tc-physics}{\mathcal N[u;\lambda]}=0" /> &nbsp;<span class="muted">rod:</span> <Tex e="u_t=\kappa\,u_{xx}" /></div>

<div>
  <div class="net"><span class="c-focus">(t, x)</span> → <span class="mlp">tanh MLP θ</span> → <span class="c-learned">u<sub>θ</sub>(t, x)</span> → AD in (t, x) →
    <Tex e="\htmlClass{tc-error}{f_\theta}=\partial_t\htmlClass{tc-learned}{u_\theta}-\kappa\,\partial_{xx}\htmlClass{tc-learned}{u_\theta}" /></div>
  <div class="lbl muted">f<sub>θ</sub> = 0 where the rate of change matches the local curvature</div>
</div>

<table class="pts layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }"><tbody>
  <tr><td>IC/BC points with known values</td><td><Tex e="u_\theta\ \text{vs. given}\ u^i" /> → <Tex e="\mathrm{MSE}_u" /></td></tr>
  <tr><td><span class="c-error">●</span> collocation points inside</td><td><Tex e="f_\theta\ \text{vs. } 0" /> → <Tex e="\mathrm{MSE}_f" /></td></tr>
</tbody></table>

<div class="layer" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
  <div class="key loss"><Tex e="\mathcal L=\mathrm{MSE}_u+\mathrm{MSE}_f" /></div>
  <div class="loss-sm"><Tex e="\mathrm{MSE}_u=\dfrac{1}{N_u}\sum_{i=1}^{N_u}\big|\htmlClass{tc-learned}{u_\theta}(t_u^i,x_u^i)-u^i\big|^2" /></div><div class="loss-sm"><Tex e="\mathrm{MSE}_f=\dfrac{1}{N_f}\sum_{i=1}^{N_f}\big|\htmlClass{tc-error}{f_\theta}(t_f^i,x_f^i)\big|^2" /></div>
  <div class="lbl muted">∂ in (t, x) → residual · ∂ in θ → update the MLP</div>
</div>


</div>
<div><PinnDomain :step="$clicks + 1" /></div>
</div>

<Src :badge="['computed', 'schematic points']">rod: exact sine-series solution of u<sub>t</sub> = κu<sub>xx</sub>, κ = 1, ends at 0 · Raissi, Perdikaris &amp; Karniadakis, arXiv 1711.10561 §2</Src>

<style>
.lcol .katex-display { margin: 8px 0 8px; text-align: left; }
.net { font-size: 15px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.mlp { border: 1.5px solid var(--c-learned); color: var(--c-learned); border-radius: 4px; padding: 0 8px; }
.pts { width: 100%; border-collapse: collapse; font-size: 14.5px; margin: 10px 0 10px; }
.pts td { border-bottom: 1px solid var(--rule); padding: 4px 6px; }
.pts td:first-child { color: var(--fg-muted); width: 52%; }
.lcol .key { font-size: 17px; }
.setup .qframe { font-size: 14.5px; padding: 4px 10px; }
.setup .hd { font-size: 13px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; margin-top: 12px; }
.setup .katex-display { margin: 6px 0 4px; font-size: 0.8em; text-align: left; }
.defs { font-size: 14px; line-height: 1.55; margin: 0; padding-left: 18px; }
.defs li { margin: 2px 0; }
.compact { font-size: 17px; margin-bottom: 10px; }
.loss-sm { font-size: 15px; margin-top: 6px; }
</style>

<!--
좌표 (t,x)를 tanh MLP에 넣어 온도 u_θ 하나를 얻습니다(오른쪽 주황 점). 같은 곡면을 입력 좌표에 대해 자동미분하면 기울기와 곡률이 나오고, 잔차 f = ∂_t u − κ∂_xx u를 만듭니다. 예측한 온도 변화율이 그곳의 곡률로 설명되면 f는 0입니다.

[click] 훈련할 때 두 종류의 점을 찍습니다. 초록 테두리는 초기·경계에서 값을 아는 곳이고, 빨간 점은 영역 안의 collocation point로 잔차와 0을 비교합니다. (점의 위치는 개략도입니다.)

[click] 손실은 두 평균제곱오차의 합입니다. MSE_u는 초기·경계의 N_u개 점에서 예측과 주어진 값의 차이, MSE_f는 N_f개 collocation point에서 잔차의 크기입니다. 이 합을 줄입니다. 좌표에 대한 미분으로 잔차를 만든 뒤, 손실을 가중치 θ에 대해 미분해 MLP를 갱신합니다.

[click] 학습이 끝나면 이런 온도장을 근사해야 합니다. 지금 보이는 것은 정확해이고, PINN 출력이 아닙니다.
-->

---
section: II · Continuous-time PINN · in the paper
clicks: 3
---

# Continuous-Time PINN

<p class="subtitle">What Did the Paper Actually Test?</p>

<div class="grid grid-cols-2 gap-6">
<div>
  <div class="figw"><FigFocus src="/figures/part-ii/pinn_burgers_continuous.png" alt="Raissi et al. Part I Fig. 1: Burgers solution, data points, three time slices" :aspect="1612/1180"
    :boxes="[
      { x: 14, y: 5, w: 77, h: 31, at: 0, label: '× = 100 IC/BC points', below: true },
      { x: 9, y: 47, w: 87, h: 52, at: 1, label: 'steep front, between measurements' },
    ]" /></div>
  <div class="ex"><b>Viscous Burgers</b> <Tex e="u_t+u\,u_x-\nu u_{xx}=0,\ \nu=0.01/\pi" /><br>
    <span class="muted">N<sub>u</sub> = 100, N<sub>f</sub> = 10,000 (not drawn) · rel. L² error 6.7·10⁻⁴</span></div>
</div>
<div class="layer" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
  <div class="figw"><FigFocus src="/figures/part-ii/pinn_schrodinger.png" alt="Raissi et al. Part I Fig. 2: nonlinear Schrödinger, |h(t,x)| with data and three time slices" :aspect="1605/1089"
    :boxes="[
      { x: 11, y: 7, w: 78, h: 28, at: 2, label: '150 points: 50 initial + 50 boundary times', below: true },
      { x: 0, y: 51, w: 100, h: 48, at: 3, label: '|h| matched at t = 0.59, 0.79, 0.98' },
    ]" /></div>
  <div class="ex"><b>Nonlinear Schrödinger</b> <Tex e="i h_t+0.5\,h_{xx}+|h|^2h=0" /><br>
    <span class="muted">complex h = u + iv → 2 outputs · periodic BC · N<sub>f</sub> = 20,000 · <span style="white-space:nowrap">rel. L² 1.97·10⁻³</span></span></div>
</div>
</div>

<div v-if="$clicks >= 3" class="takeaway">같은 계산 그래프에 PDE만 바꿔 넣는다: Burgers의 u u<sub>x</sub>, Schrödinger의 복소 파동함수.</div>

<Src badge="paper figure">Raissi, Perdikaris &amp; Karniadakis, arXiv 1711.10561 (Part I), §2.1 Figs. 1, Tabs. 1–2; §2.2 Eq. (5), Fig. 2 (= JCP 2019, App. A)</Src>

<style>
.ex { font-size: 13.5px; line-height: 1.45; margin-top: 4px; }
.figw { max-width: 420px; margin: 0 auto; }
.ex b { color: var(--blue); }
</style>

<!--
그러면 원 논문은 실제로 무엇을 풀었을까요? 막대 대신 두 가지 비선형 방정식입니다.

점성 Burgers 방정식에서는 𝒩[u] = u u_x − ν u_xx이므로 같은 계산 그래프에 u u_x가 들어갑니다. 검은 ×가 초기·경계값 100점입니다. 영역 내부에서는 별도로 10,000점에서 잔차를 평가했고, 이 점들은 그림에 생략되어 있습니다.

[click] 아래 세 시간 단면에서 중앙의 가파른 구배가 측정점 사이에서도 재현되는지 봅니다. 파란 실선이 기준해, 빨간 점선이 PINN 예측입니다. 상대 L² 오차는 6.7×10⁻⁴입니다(Table 1, N_u = 100, N_f = 10,000).

[click] 두 번째 예는 비선형 Schrödinger 방정식입니다. 지난 양자컴퓨팅 발표에서 본 것처럼 해가 복소수인 파동함수입니다. 그래서 네트워크가 실수부 u와 허수부 v 두 개를 출력합니다. 경계는 주기 조건이고, 초기 50점과 경계 50개 시각, 내부 collocation 20,000점을 썼습니다. 주의: 논문은 이 방정식을 양자역학계를 연구하는 데 쓰이는 고전적 장 방정식으로 소개합니다. 광섬유 속 비선형 파동, Bose–Einstein 응축체가 예입니다. 큐비트를 기술하는 선형 Schrödinger 방정식 그 자체는 아닙니다. (광섬유 예는 8주차 광컴퓨팅과도 연결됩니다.)

[click] 세 시각에서 |h|를 기준해와 비교합니다. 상대 L² 오차는 1.97×10⁻³입니다. 같은 계산 그래프에 PDE만 바꿔 넣었다는 점이 요점입니다.
-->

---
section: II · Continuous-time PINN · trained demo
clicks: 3
---

# Continuous-Time PINN

<p class="subtitle">What Does the Residual Add After the Initial Condition?</p>

<PinnBurgersDemo :step="$clicks" />

<div v-if="$clicks === 1" class="qframe pq">Only u(0, x) was given. Does the predicted front keep steepening?</div>

<Src :badge="['computed', 'trained here']">u<sub>t</sub> + u u<sub>x</sub> = 0.01 u<sub>xx</sub> · data = IC only (u₀ at 128 pts), periodic BC built in · same MLP and seed · 30k steps · experiments/pinn_burgers.py</Src>

<style>
.pq { position: absolute; left: 648px; top: 384px; width: 292px; font-size: 15px; text-align: left; }
</style>

<!--
직접 학습시킨 작은 실험입니다. 4b에서 본 원 논문과 같은 점성 Burgers 방정식이고, 뒤의 FNO 데모와 같은 설정(ν = 0.01, 주기 경계, T = 0.5)과 같은 초기장을 씁니다. 원 논문의 continuous-time 설정처럼 데이터는 초기·경계값뿐입니다. 초기장 128점을 주고, 주기 경계조건은 두 모델의 입력(sin 2πx, cos 2πx)에 내장했습니다. 두 모델은 같은 tanh MLP, 같은 초기 가중치를 씁니다. 차이는 손실 하나입니다. 회색은 초기조건 오차 MSE_u만, 자홍색 PINN은 여기에 영역 전체의 잔차 MSE_f(u_t + u u_x − ν u_xx)를 더했습니다. 지금은 t = 0이고, 두 모델 모두 초기장(청록 점)을 지납니다.

[click] t = 0.25. 질문: 주어진 것은 u(0, x)뿐입니다. 예측한 앞면이 계속 가파라질까요? 정답(초록 점선)에서 앞면의 최대 기울기는 처음 14에서 75로 커집니다. PINN도 75로 따라갑니다. 초기조건만 맞춘 모델은 14 그대로, 초기장을 거의 얼려 둡니다. t > 0에 대해서는 아무 정보도 없으니 당연합니다. 시간에 따른 변화는 전부 잔차에서 옵니다.

[click] t = T = 0.5, FNO 데모의 출력 시각입니다. 상대 L² 오차는 PINN 0.0009, 초기조건만 맞춘 모델은 1.7입니다(실제 장은 감쇠하는데 처음 진폭을 그대로 유지하므로 1을 넘습니다). 손실이 서로 다르므로 같은 척도, 즉 기준 solver와의 상대 L² 오차로 비교합니다. 이 초기장은 FNO 데모에서 다시 나옵니다. PINN은 이 한 초기장을 풀려고 3만 스텝을 학습했고, 초기장이 바뀌면 다시 학습해야 합니다.

[click] 학습 곡선. 가로축은 학습 스텝(옵티마이저 반복)이고 물리 시간이 아닙니다. 초기조건만 맞춘 모델은 초기 손실을 거의 0으로 줄여도 기준해와의 오차는 0.76에 머뭅니다.
(슬라이더와 ▶는 즉석 보조 기능이며, 클릭하면 위의 프리셋으로 돌아갑니다.)

한계와 다음 장으로의 다리: 저자들은 연속시간 모델이 영역 전체에 collocation point를 많이 깔아야 하고, 고차원에서는 그 수가 급격히 늘어 병목이 될 수 있다고 씁니다. 그래서 다음 장의 이산시간 모델을 제안합니다.
-->

---
section: II · Discrete-time PINN
clicks: 5
---

# Discrete-Time PINN

<p class="subtitle">How Can One Snapshot Supervise a Step?</p>

<div class="grid grid-cols-[430px_1fr] gap-6">
<div>
  <IrkStages />
  <div class="layer map" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">one MLP: <Tex e="x\longmapsto\big(\htmlClass{tc-learned}{U_1(x),\ldots,U_q(x),\,U_{+}(x)}\big)" /><br><Tex e="U_j\approx u(t^n+c_j\Delta t,\cdot),\ \ U_+\approx u(t^{n+1},\cdot)" /></div>
  <div v-if="$clicks === 2" class="qframe">No answer at any intermediate time. How do we tie these curves together?</div>
  <div v-if="$clicks >= 3 && $clicks < 5" class="eq3">
    <div class="lbl muted">q = 1: U<sub>m</sub> = U<sub>1</sub>, c = ½ · <b>implicit midpoint</b> · PDE rate <Tex e="K_m=-\htmlClass{tc-physics}{\mathcal N[U_m]}" /></div>
    <Tex e="\htmlClass{tc-learned}{U_m}-\tfrac{\Delta t}{2}K_m=\htmlClass{tc-field}{u^n},\qquad \htmlClass{tc-learned}{U_+}-\Delta t\,K_m=\htmlClass{tc-field}{u^n}" />
    <div class="lbl muted">U<sub>m</sub> also inside K<sub>m</sub> → implicit · loss: (left side − uⁿ)² + boundary loss</div>
  </div>
  <div v-if="$clicks >= 5" class="qframe mt-2">Moving the thermometer vs. moving where we heat the rod: how are they different?</div>
</div>
<div>
  <FigFocus src="/figures/part-ii/pinn_burgers_discrete.png" alt="Raissi et al. Fig. 3: discrete-time Burgers, data at t=0.1 and prediction at t=0.9" :aspect="1596/1348"
    :boxes="[
      { x: 18.6, y: 6, w: 2.6, h: 34.5, at: [0, 1, 2, 3] },
      { x: 78, y: 6, w: 2.6, h: 34.5, at: [0, 1, 2, 3] },
      { x: 11, y: 50, w: 34, h: 36, at: 4, label: 't = 0.1 · 250 data points' },
      { x: 30, y: 93, w: 58, h: 7, at: 4 },
      { x: 58, y: 50, w: 34, h: 36, at: 4, label: 't = 0.9 · one step, q = 500' },
    ]" />
</div>
</div>

<Src :badge="['paper figure', 'schematic (left)']">Raissi et al., JCP 2019, §2.2, Eqs. (A.6)–(A.9), Fig. A.7 (= arXiv 1711.10561 Part I, Fig. 3) · left: 5 of q stages, illustrative</Src>

<style>
.map { font-size: 14.5px; margin: 0 0 6px; }
.eq3 { font-size: 16px; margin-top: 4px; display: flex; flex-direction: column; gap: 4px; }
.eq3 .lbl { font-size: 12.5px; }
</style>

<!--
시간축부터 그립니다. t⁰ < t¹ < … < t^N을 표시하고, 이웃한 두 눈금 [tⁿ, tⁿ⁺¹] 하나를 확대합니다. 양 끝의 간격이 한 스텝 Δt입니다. 그 안에 놓은 작은 점들은 변화율을 평가할 stage 시각 tⁿ + c_j Δt입니다. 원 논문의 Burgers 그림에서는 양 끝을 0.1과 0.9로 표시합니다(오른쪽 그림의 두 흰 선). 이 한 구간의 시작 관측과 양 끝의 공간 경계조건을 줍니다.

[click] 입력은 위치 x 하나입니다. 출력 q+1개 중 앞의 q개는 구간 내부의 정해진 시각 tⁿ + c_j Δt에서의 값이고, 마지막 하나는 목표 시각의 값입니다. x를 움직이면 각 출력이 하나의 공간 곡선을 그립니다. (왼쪽 그림은 개략도이고 stage는 5개만 그렸습니다.)

[click] 질문: 중간 시각에 정답이 없는데 이 점들을 어떻게 묶을까요?

[click] 한 stage로 줄여 가운데 곡선을 U_m, 끝 곡선을 U₊라 부릅니다. PDE가 주는 중간 변화율은 K_m = −𝒩[U_m]입니다. Implicit midpoint에서는 U_m − (Δt/2)K_m = uⁿ, U₊ − Δt K_m = uⁿ 두 식이 동시에 성립해야 합니다. 중간점과 끝점의 화살표를 같은 시작 관측으로 되짚습니다. 첫 식의 미지수 U_m이 변화율 K_m 안에도 들어가므로 implicit입니다. 신경망이 두 곡선을 함께 내고, 각 좌변과 시작 관측 사이의 제곱 오차에 경계 손실을 더해 학습합니다.

[click] q개 stage에서는 각 변화율의 가중합으로 같은 제약을 만듭니다(부록 C). 구간을 이어 풀 때는 앞 구간의 끝값 오차도 다음 시작값으로 전달될 수 있습니다. IRK를 쓰는 이유는 한 구간 안의 시간 변화를 수치적분식으로 제약할 수 있기 때문입니다.
원 논문의 그림: 왼쪽에 t = 0.1의 관측 250점, 오른쪽에 t = 0.9의 예측과 기준해를 겹칩니다. 아래 왼쪽의 ×는 학습에 사용한 값이고 오른쪽 파란 실선은 마지막 시각의 예측을 검증하는 기준해입니다. 저자들은 q = 500인 한 번의 시간 스텝을 사용했습니다. 마지막 출력이 오른쪽 곡선입니다.

[click] 전환 질문: 막대에서 온도계를 옮기는 것과 처음 데운 위치를 옮기는 것은 어떻게 다를까요? 앞의 단일 문제 PINN에서 좌표를 바꾸면 같은 실험의 다른 지점을 읽습니다. 처음 데운 위치를 바꾸면 초기 온도 분포 자체가 달라지고, 우리가 구해야 할 해도 달라집니다.
-->

---
section: II · Parametric PDEs
clicks: 4
---

# Solution Operator

<p class="subtitle">From an Initial Temperature Profile to a Final Temperature Profile</p>

<div class="grid grid-cols-[590px_1fr] gap-6">
<div>
  <OperatorRows :rows="$clicks >= 1 ? [0, 1] : [0]" :probe-x="$clicks === 0 ? 0 : -1" :right="$clicks >= 2"
    :arrow="$clicks >= 2 ? '\\mathcal G^\\dagger' : ''" :thermo="$clicks >= 3" :symbols="$clicks >= 2" />
  <div v-if="$clicks >= 3" class="opeq">

$$
\underbrace{\mathcal G_T(g)}_{\text{final curve }h_g}=u_g(T,\cdot),
\qquad
\underbrace{\mathcal G_T(g)(y)}_{\text{temperature at }y}=u_g(T,y)
$$

  </div>
  <div v-if="$clicks >= 4" class="qframe mt-1">Move the thermometer → another value on the same curve. Move the heat → another curve.</div>
</div>
<div class="side">
  <div v-if="$clicks === 0" class="nb">A thermometer reads <b>one number</b> g(x). The whole curve g is <b>one function</b>.</div>
  <div v-if="$clicks >= 1" class="nb">Same rod <Tex e="D=[0,L]" />, same κ, ends at 0°, same T. Only <Tex e="u_g(0,x)=g(x)" /> changes → a different solution <Tex e="u_g(t,x)" />: a <b>parametric PDE</b>.</div>
  <ul v-if="$clicks >= 2" class="sym">
    <li><Tex e="\mathcal G^\dagger:\mathcal A\to\mathcal U" /> the <b>solution operator</b> fixed by the PDE + conditions</li>
    <li>on the rod we write it <Tex e="\mathcal G_T" /> (T = observation time)</li>
  </ul>
</div>
</div>

<Src badge="computed">all curves: exact heat-equation solutions, κ = 1, L = 1, T = 0.012 · notation after Li et al., ICLR 2021, §2</Src>

<style>
.side { display: flex; flex-direction: column; gap: 10px; font-size: 14px; padding-top: 22px; }
.side .nb { line-height: 1.5; }
.sym { margin: 0; padding-left: 16px; font-size: 13.5px; line-height: 1.6; }
.opeq { font-size: 14px; margin-top: 0; }
.qframe { font-size: 14.5px; padding: 4px 10px; }
.opeq .katex-display { margin: 4px 0; }
</style>

<!--
4장의 막대에서 왼쪽에는 초기 온도, 오른쪽에는 T초 뒤의 온도를 띄웁니다. 막대의 구간을 D = [0, L]이라 쓰고 한 위치 x에 온도계를 놓습니다. 온도계가 읽는 g(x)는 숫자 하나입니다. 막대 전체를 훑어 그린 g는 함수 하나입니다.

[click] 가운데를 데운 g₁ 아래에 왼쪽을 데운 g₂를 놓습니다. 길이 L, 열확산계수 κ, 양 끝의 온도 0, 관찰 시각 T는 두 줄에서 같습니다. 초기조건 u_g(0,x) = g(x)를 바꿀 때마다 같은 열방정식에서 다른 해 u_g(t,x)를 얻습니다. 이처럼 입력 함수에 따라 달라지는 문제들을 묶어 parametric PDE라고 부릅니다.

[click] 왼쪽과 오른쪽 열의 제목을 먼저 봅시다(오른쪽 곡선은 세로 2배로 확대해 그렸습니다). 왼쪽 곡선 한 줄이 a ∈ 𝒜, 허용하는 입력 함수들의 공간입니다. 이 예의 입력 a = g는 양 끝이 0인 초기 온도 곡선 하나입니다. 오른쪽에서 짝이 되는 곡선이 u ∈ 𝒰, 출력 함수공간이고, 이 예에서는 h_g = u_g(T,·)입니다. 점(·)은 공간 좌표를 열어 두었다는 뜻입니다. 왼쪽 곡선에서 오른쪽 곡선으로 가는 화살표가 주어진 PDE와 조건이 정하는 solution operator 𝒢†입니다. 막대에서는 관찰 시각을 드러내려고 𝒢_T라고도 씁니다.

[click] 𝒢_T(g)는 최종 온도 곡선 전체, 𝒢_T(g)(y)는 그 곡선 위 위치 y의 온도 하나입니다(오른쪽 온도계).

[click] 온도계를 옮기면 오른쪽 곡선 위에서 읽는 값이 바뀝니다. 처음 데운 곳을 옮기면 어느 곡선을 읽어야 하는지부터 바뀝니다. 여러 가열 조건에서 목표 온도를 만족하는 경우를 찾으려면 이 화살표를 반복해서 계산해야 합니다.
-->

---
section: II · Operator notation
clicks: 5
---

# Notation

<p class="subtitle">What Exactly Are 𝒜, 𝒰 and 𝒢†?</p>

<div class="grid grid-cols-[500px_1fr] gap-6">
<div>
  <FigFocus src="/figures/part-ii/pino_fig3_operator.png" alt="PINO Fig. 3: solving one instance u(x) on a spatial domain vs learning the operator between function spaces" :aspect="1751/697"
    :boxes="[
      { x: 4, y: 6, w: 19, h: 75, at: 0, label: 'one instance', below: true },
      { x: 41, y: 7, w: 23, h: 80, at: 1, label: 'input functions', below: true },
      { x: 74, y: 5, w: 23, h: 79, at: 2, label: 'output functions', below: true },
      { x: 41, y: 5, w: 57, h: 93, at: 3 },
      { x: 83.5, y: 47, w: 11, h: 13, at: 4, label: 'learn 𝒢(a) = the model 𝒢θ' },
    ]" />
  <div class="inst">
    <div><b>rod</b> (our example): <Tex e="D=[0,L],\ d=1;\ a=g,\ u=h_g=u_g(T,\cdot)" /></div>
    <div><b>Darcy</b> (figure): <Tex e="D=[0,1]^2;\ a=" /> permeability, <Tex e="u=" /> pressure, <Tex e="-\nabla\!\cdot(a\nabla u)=f" /></div>
  </div>
</div>
<div class="defs">
  <div :class="{ dim: $clicks !== 0 }"><b>1</b> <template v-if="$clicks === 0"><Tex e="x\in D\subset\mathbb R^d" /> a point of the bounded spatial domain. A solver or a PINN computes <b>one</b> solution <Tex e="u(x)" /> for one fixed setup.</template><template v-else><Tex e="x\in D" /> · a point of the domain</template></div>
  <div v-if="$clicks >= 1" :class="{ dim: $clicks !== 1 }"><b>2</b> <template v-if="$clicks === 1"><Tex e="a:D\to\mathbb R^{d_a},\ \ a\in\mathcal A" /> an input <b>function</b> (coefficient, initial condition, forcing). <Tex e="\mathcal A" /> is a Banach space of such functions, e.g. <Tex e="L^\infty(D;\mathbb R_+)" /> for permeability.</template><template v-else><Tex e="a\in\mathcal A" /> · input function</template></div>
  <div v-if="$clicks >= 2" :class="{ dim: $clicks !== 2 }"><b>3</b> <template v-if="$clicks === 2"><Tex e="u:D'\to\mathbb R^{d_u},\ \ u\in\mathcal U" /> the output <b>function</b> (solution field), e.g. <Tex e="H^1_0(D)" />. <span class="c-error">Here u names the output function, not the PINN's u(t, x).</span></template><template v-else><Tex e="u\in\mathcal U" /> · output function</template></div>
  <div v-if="$clicks >= 3" :class="{ dim: $clicks !== 3 }"><b>4</b> <template v-if="$clicks === 3"><Tex e="\mathcal G^\dagger:\mathcal A\to\mathcal U,\ \ u=\mathcal G^\dagger(a)" /> the true, typically <b>nonlinear</b> solution operator; <Tex e="\mathcal G^\dagger(a)(x)=u(x)" />. Darcy: <Tex e="\mathcal G^\dagger=\mathcal L_a^{-1}f" />.</template><template v-else><Tex e="\mathcal G^\dagger:\mathcal A\to\mathcal U" /> · true solution operator</template></div>
  <div v-if="$clicks >= 4" :class="{ dim: $clicks !== 4 }"><b>5</b> <template v-if="$clicks === 4">data <Tex e="a_j\sim\mu" /> i.i.d., <Tex e="u_j=\mathcal G^\dagger(a_j)" /> (possibly noisy); model <Tex e="\mathcal G_\theta:\mathcal A\to\mathcal U,\ \theta\in\mathbb R^p" />: "learn 𝒢(a)".</template><template v-else>data <Tex e="(a_j,u_j)" /> · model <Tex e="\mathcal G_\theta" /></template></div>
  <div v-if="$clicks >= 5"><b>6</b> in practice: each <Tex e="a_j" /> is sampled at L grid points → a vector in <Tex e="\mathbb R^L" />. The target is still a map between <b>functions</b>, so a good 𝒢<sub>θ</sub> should not depend on the grid (discretization invariance).</div>
</div>
</div>

<Src badge="paper figure">Li et al., PINO (arXiv 2111.03794), Fig. 3 · definitions: Kovachki et al., JMLR 2023 (arXiv 2108.08481), §2.1–2.3, Eqs. (1)–(3)</Src>

<style>
.defs { display: flex; flex-direction: column; gap: 8px; font-size: 15px; line-height: 1.45; }
.defs > div { transition: opacity var(--t-fast); }
.defs .dim { opacity: 0.45; }
.defs b:first-child { display: inline-grid; place-items: center; width: 18px; height: 18px; border-radius: 50%; background: var(--navy); color: #fff; font-size: 11px; margin-right: 4px; }
.inst { font-size: 13px; margin-top: 10px; display: flex; flex-direction: column; gap: 4px; padding: 6px 10px; border: 1px solid var(--rule); border-radius: 4px; }
</style>

<!--
막대 예를 일반화해 봅시다. PINO 논문의 그림입니다. 왼쪽은 공간 영역 D 위의 점 x입니다. D는 ℝ^d의 유계 영역입니다. 수치 solver나 PINN은 정해진 문제 하나에 대해 해 u(x) 하나를 구합니다.

[click] 가운데 타원은 입력 함수공간 𝒜입니다. 점 하나가 함수 하나 a: D → ℝ^{d_a}입니다. 계수, 초기조건, 외력 같은 것입니다. 그림의 작은 사진들은 Darcy 유동의 투수계수 지도입니다. 𝒜는 이런 함수들을 모은 Banach 공간으로, 투수계수라면 L^∞(D;ℝ₊)입니다. 막대에서는 a = g, d_a = 1입니다.

[click] 오른쪽은 출력 함수공간 𝒰입니다. u: D′ → ℝ^{d_u}는 해 장(field) 전체이고, Darcy에서는 압력장, 공간은 H¹₀입니다. 막대에서는 u = h_g = u_g(T,·)입니다. 주의: 여기서 u는 출력 함수의 이름입니다. PINN 장에서 쓴 u(t,x)와 기호가 겹칩니다.

[click] 점선이 solution operator 𝒢†: 𝒜 → 𝒰입니다. 입력 함수 하나를 출력 함수 하나로 보내고, 일반적으로 비선형입니다. 𝒢†(a)는 함수 전체, 𝒢†(a)(x) = u(x)는 그 함수를 한 점에서 읽은 값입니다. Darcy에서는 𝓛_a u = −∇·(a∇u) = f를 푸는 것이므로 𝒢† = 𝓛_a^{-1} f입니다.

[click] 학습 설정: 입력 함수들을 어떤 분포 μ에서 독립적으로 뽑고(a_j ∼ μ), 정답 u_j = 𝒢†(a_j)를 수치해 등으로 얻습니다(잡음이 있을 수 있음). 우리가 만드는 모델은 θ ∈ ℝ^p로 매개변수화된 𝒢_θ: 𝒜 → 𝒰입니다. 그림의 "learn 𝒢(a)"가 이것입니다.

[click] 실제로는 함수를 L개의 격자점에서만 관찰하므로 a_j는 ℝ^L 벡터로 들어옵니다. 하지만 배우려는 대상은 여전히 함수 사이의 사상이므로, 좋은 모델은 격자를 바꿔도 같은 사상을 근사해야 합니다. Kovachki 등은 이를 discretization invariance라고 정의합니다.
-->

---
section: II · Operator learning
clicks: 1
---

# Neural Operators

<p class="subtitle">Operator Learning · Can We Learn the Map from Pairs of Curves?</p>

<div class="grid grid-cols-[590px_1fr] gap-6">
<div>
  <OperatorRows :rows="[0, 1]" indexed right dots :arrow="'\\mathcal G^\\dagger'" fresh="none" />
</div>
<div class="side">
  <div><b>Operator learning</b>: one row = one training example
    <div class="fm"><Tex e="\{(g_j,\,h_j)\}_{j=1}^{N},\ \ h_j=u_{g_j}(T,\cdot)" /></div>
  </div>
  <div class="muted">Goal: learn the shared correspondence from N examples, then predict the final curve for an initial condition never seen.</div>
  <div v-if="$clicks >= 1">
    <div class="fm"><Tex e="\min_{\theta}\ \dfrac1N\sum_{j=1}^{N} C\big(\mathcal G_\theta(g_j),\,h_j\big)" /></div>
    <div>C: error between the predicted and the reference curve (e.g. mean squared difference on the rod); the outer sum averages over initial conditions.</div>
  </div>
</div>
</div>

<Src badge="computed">curves: exact heat-equation solutions (no trained model shown) · Kovachki et al. 2023, Eqs. (3)–(4)</Src>

<style>
.side { display: flex; flex-direction: column; gap: 12px; font-size: 15px; padding-top: 22px; line-height: 1.5; }
.side .fm { font-size: 15px; margin: 4px 0 2px; }
.side .qframe { font-size: 15px; padding: 4px 10px; }
</style>

<!--
Operator learning, 곡선 쌍에서 화살표 배우기. 같은 막대 그림의 각 줄에 번호 j를 붙입니다. 왼쪽의 g_j는 j번째 초기조건, 오른쪽의 h_j = u_{g_j}(T,·)는 그 조건에서 구한 기준 곡선입니다. 한 줄 전체가 훈련 예시 하나입니다. 목표는 N개 예시에서 공통된 대응을 배워, 처음 보는 초기조건에도 최종 곡선을 예측하는 것입니다.

[click] 한 줄에서 C는 예측 곡선과 기준 곡선 사이의 오차를 잽니다. 예를 들어 막대의 같은 위치들에서 두 온도의 차이를 제곱해 평균합니다. 바깥의 합은 이 오차를 서로 다른 초기조건들에 걸쳐 평균합니다.
전환: "이 화살표 𝒢_θ를 신경망으로 만들면, 처음 보는 곡선에도 쓸 수 있을까요?"
-->

---
section: II · Neural operator
clicks: 3
---

# Neural Operators

<p class="subtitle">Can One Network Predict a Curve It Never Saw?</p>

<div class="grid grid-cols-[590px_1fr] gap-6">
<div>
  <OperatorRows :rows="[0, 1]" indexed right dots :arrow="'\\mathcal G^\\dagger'" :fresh-arrow="'\\mathcal G_\\theta'"
    :fresh="$clicks >= 2 ? 'shown' : $clicks === 1 ? 'blank' : 'none'" :sensors="$clicks >= 3" />
</div>
<div class="side">
  <div><b>Neural operator</b> <Tex e="\mathcal G_\theta\approx\mathcal G^\dagger" />: one set of weights θ shared by every row, trained with the loss of the last slide</div>
  <div v-if="$clicks === 1" class="qframe">θ frozen. New <Tex e="g_*" />: where is the rod warmest after T?</div>
  <div v-if="$clicks === 2">The model's job: <Tex e="\hat h_*=\mathcal G_\theta(g_*)" />, judged against the reference curve.</div>
  <div v-if="$clicks >= 3"><span class="c-learned">m sensor values</span> = the curve written as numbers. More sensors, same physical map <Tex e="g\mapsto h_g" />. How does a network read the sensors and return the temperature at a chosen y?</div>
</div>
</div>

<Src badge="computed">curves: exact heat-equation solutions (no trained model shown) · Li et al., ICLR 2021, §§2–4</Src>

<style>
.side { display: flex; flex-direction: column; gap: 12px; font-size: 15px; padding-top: 22px; line-height: 1.5; }
.side .fm { font-size: 15px; margin: 4px 0 2px; }
.side .qframe { font-size: 15px; padding: 4px 10px; }
</style>

<!--
Neural operator, 화살표를 신경망으로 표현하기. 목표 연산자 𝒢† 옆에 학습 모델 𝒢_θ를 적습니다. θ는 모든 줄에 공통으로 쓰는 신경망 가중치입니다.

[click] 학습 뒤에는 θ를 고정하고 세 번째 줄에 새 곡선 g_*만 띄웁니다. 훈련 줄의 화살표는 정답 연산자 𝒢†이고, 새 줄의 화살표만 학습 모델 𝒢_θ입니다. 질문: 이 초기조건에서는 T초 뒤 어디가 가장 따뜻할까요?

[click] 청중의 예상 뒤에 기준 곡선을 공개합니다. 주황 점이 가장 따뜻한 곳으로, 오른쪽 봉우리가 조금 더 높습니다(오른쪽 열은 세로 2배 확대). 모델이 예측할 대상은 ĥ_* = 𝒢_θ(g_*)입니다. (화면의 곡선은 정확해이며, 학습된 모델의 예측이 아닙니다.)

[click] 다음 그림으로. 왼쪽 곡선에 센서점을 찍고 오른쪽에는 온도계를 남깁니다. 화면에 찍힌 m개의 센서값은 곡선을 수로 기록한 것입니다. 센서점을 늘려도 우리가 알고 싶은 물리적 대응 g ↦ h_g는 같습니다. 그렇다면 신경망은 왼쪽 센서값을 읽고, 오른쪽에서 우리가 고른 위치의 온도를 어떻게 계산할까요?
(부록 C: 기대 손실 min_θ E_{a∼μ}[C(𝒢_θ(a), 𝒢†(a))]와 격자에서 계산하는 손실, μ는 가열 위치·폭을 무작위로 고르는 절차의 예.)
-->

---
section: II · Neural operators
clicks: 5
---

# Neural Operators

<p class="subtitle">One Architecture, Many Kernels</p>

<div class="grid grid-cols-[360px_1fr] gap-6">
<FigFocus src="/figures/part-ii/kovachki_fig2_neural_operator.png" alt="Kovachki et al. Fig. 2: neural operator architecture and GNO, LNO, FNO layer instantiations" :aspect="1430/1417"
  :boxes="[
    { x: 13, y: 1, w: 86, h: 9, at: 0, label: 'a → P → layers → (Q) → u', below: true },
    { x: 22, y: 14, w: 77, h: 18, at: 1, label: 'one layer' },
    { x: 22, y: 44, w: 77, h: 18, at: 2, label: 'GNO: ball average' },
    { x: 22, y: 63, w: 77, h: 18, at: 3, label: 'LNO: low-rank ⟨ψ, v⟩ φ' },
    { x: 22, y: 82, w: 77, h: 17.5, at: 4, label: 'FNO: 𝓕⁻¹(R · 𝓕v)' },
  ]" />
<div class="kx">
  <div v-if="$clicks === 0">
    <Tex e="\mathcal G_\theta=\mathcal Q\circ\sigma_L(W_{L-1}+\mathcal K_{L-1}+b_{L-1})\circ\cdots\circ\sigma_1(W_0+\mathcal K_0+b_0)\circ\mathcal P" />
    <div class="lbl mt-2"><b>P</b> lifts each point's input to <Tex e="d_v" /> channels; <b>Q</b> projects back to <Tex e="d_u" />. Both act pointwise. (Q is named in the caption but not drawn.) L = number of layers (depth), not time.</div>
  </div>
  <div v-if="$clicks >= 1" class="layer-eq">
    <Tex e="v_{\ell+1}(x)=\sigma\Big(\underbrace{W_\ell v_\ell(x)}_{\text{local}}+\underbrace{\int_D\kappa_\ell(x,y)\,v_\ell(y)\,d\nu(y)}_{\text{global: kernel integral}}+b_\ell(x)\Big)" />
    <div class="lbl muted">ℓ = layer index (depth), not time</div>
    <div v-if="$clicks === 1" class="lbl mt-2">Every point sees the whole field through the kernel κ. Computed directly on J grid points, the integral costs O(J²). <b>Models differ only in how κ is parameterized and computed.</b></div>
  </div>
  <div v-if="$clicks === 2" class="kc"><b>GNO</b> average over a ball <Tex e="B(x,r)" />: <Tex e="\textstyle\frac{1}{|B(x,r)|}\sum_{y\in B(x,r)}\kappa(x,y)\,v(y)" />. Message passing on a neighbourhood graph, O(J J′). <span class="muted">Cf. MeshGraphNet.</span></div>
  <div v-if="$clicks === 3" class="kc"><b>LNO</b> low-rank kernel <Tex e="\kappa(x,y)=\textstyle\sum_{j=1}^{r}\varphi^{(j)}(x)\psi^{(j)}(y)" /> → <Tex e="\textstyle\sum_j\langle\psi^{(j)},v\rangle\,\varphi^{(j)}(x)" />, O(J). <span class="muted">Similar to DeepONet (⟨ψ, v⟩ ~ branch, φ(x) ~ trunk), but consistent in function space.</span></div>
  <div v-if="$clicks === 4" class="kc"><b>FNO</b> translation-invariant kernel <Tex e="\kappa(x-y)" /> = a convolution → multiply in Fourier space: <Tex e="\mathcal F^{-1}\big(R_\phi\cdot\mathcal F(v)\big)(x)" />, O(J log J) with FFT on a uniform grid. <span class="muted">Next-but-one slide.</span></div>
  <table v-if="$clicks >= 5" class="ktab"><tbody>
    <tr><th>kernel</th><th>how the integral is computed</th><th>cost</th></tr>
    <tr><td>direct</td><td>quadrature over all points</td><td>O(J²)</td></tr>
    <tr><td>GNO</td><td>ball neighbourhood, J′ subsampled points</td><td>O(J J′)</td></tr>
    <tr><td>LNO</td><td>rank-r tensor product</td><td>O(J)</td></tr>
    <tr><td>MGNO</td><td>multi-scale <Tex e="K=K_1+\dots+K_M" /> (not drawn)</td><td>O(J)</td></tr>
    <tr><td>FNO</td><td>Fourier multiplier, FFT</td><td>O(J log J)</td></tr>
  </tbody></table>
  <div v-if="$clicks >= 5" class="lbl muted mt-1">On fixed grids, neural operators subsume DeepONet (§5.1). Neural operators are universal approximators of continuous operators on compact sets.</div>
</div>
</div>

<Src badge="paper figure">Kovachki et al., JMLR 2023 (arXiv 2108.08481 v6), Fig. 2, Eqs. (6), (10), (28)–(31), §5.1</Src>

<style>
.kx { display: flex; flex-direction: column; gap: 10px; font-size: 14px; line-height: 1.5; padding-top: 6px; }
.kx .layer-eq { font-size: 14.5px; }
.kc { padding: 8px 12px; border-left: 3px solid var(--c-focus); background: #fdf1e8; }
.kc b { color: var(--blue); }
.ktab { width: 100%; border-collapse: collapse; font-size: 13px; }
.ktab th { text-align: left; color: var(--blue); border-bottom: 2px solid var(--navy); padding: 3px 6px; }
.ktab td { border-bottom: 1px solid var(--rule); padding: 3px 6px; }
</style>

<!--
5d에서 𝒢_θ를 "신경망으로 표현한 연산자"라고만 했습니다. 그 신경망은 어떻게 생겼을까요? Kovachki 등의 neural operator 논문 Fig. 2입니다.

맨 위 줄: 입력 함수 a를 각 점에서 lifting P로 여러 채널로 펼치고, 층을 L번 지난 뒤 projection Q로 출력 함수 u를 읽습니다. P와 Q는 점별(pointwise) 연산입니다. 그림에는 Q가 따로 그려져 있지 않지만 캡션에 나옵니다. 전체는 Eq. (6)처럼 층들의 합성입니다.

[click] 한 층을 확대하면 경로가 둘입니다. 아래첨자 ℓ은 층 번호(깊이)이고 물리 시간이 아닙니다. 아래쪽 W는 각 점에서의 선형변환(국소), 위쪽은 kernel 적분 ∫κ(x,y)v(y)dν(y)(전역)입니다. 각 점이 kernel을 통해 장 전체를 봅니다. 두 결과와 bias를 더해 σ를 통과시킵니다. 이 적분을 J개 격자점에서 그대로 계산하면 O(J²)입니다. 그래서 neural operator들의 차이는 거의 전부 "κ를 어떻게 매개변수화하고 이 적분을 어떻게 싸게 계산하느냐"에 있습니다.

[click] GNO: 점 x 주변 반경 r의 공 안에서만 평균합니다. 이웃 그래프 위의 message passing이고, J′개 점을 부분추출하면 O(J J′)입니다. 8장의 MeshGraphNet과 같은 계열의 생각입니다.

[click] LNO: kernel을 rank r의 곱 형태 Σ φ_j(x)ψ_j(y)로 둡니다. 그러면 적분이 Σ⟨ψ_j, v⟩φ_j(x)가 되어 O(J)입니다. ⟨ψ_j, v⟩는 입력 함수 전체를 요약한 계수(DeepONet의 branch와 비슷), φ_j(x)는 질의 위치의 기저함수(trunk와 비슷)입니다. 논문은 DeepONet과 비슷하지만 함수공간에서 일관되게 매개변수화했다고 씁니다.

[click] FNO: kernel이 x−y에만 의존하면 적분은 합성곱이고, 합성곱은 Fourier 공간에서 곱셈입니다. 그래서 FFT → 모드별 가중치 R → 역 FFT가 되고, 균일 격자에서 O(J log J)입니다. 7장에서 자세히 봅니다.

[click] 정리하면 같은 틀에서 kernel만 바꿔 여러 neural operator가 나옵니다(그림에 없는 MGNO는 다중 스케일 분해로 O(J)). 논문은 고정 격자에서는 neural operator가 DeepONet을 포함한다고 보이고, neural operator가 compact 집합 위의 연속 연산자에 대한 universal approximator임을 증명합니다.
-->

---
section: II · DeepONet
clicks: 4
---

# DeepONet

<p class="subtitle">What Changes When We Heat a Different Spot?</p>

<div class="grid grid-cols-[470px_1fr] gap-5">
<div>
  <FigFocus src="/figures/part-ii/deeponet_fig1.png" alt="Lu, Jin & Karniadakis Fig. 1: DeepONet inputs, training data, stacked and unstacked architectures" :aspect="1908/1240"
    :boxes="[
      { x: 0, y: 1, w: 49, h: 35, at: 0, label: 'A: a function in, a value out', below: true },
      { x: 48.5, y: 40, w: 51, h: 58, at: 1, label: 'D: branch · trunk · ×' },
      { x: 52, y: 45, w: 32, h: 25, at: 2, label: 'branch → b₁ … bₚ' },
      { x: 56, y: 72, w: 28, h: 25, at: 3, label: 'trunk → tₖ = τₖ(y)', below: true },
    ]" />
  <div class="mt-3 don-eq"><Tex e="\mathcal G_T(g)(y)\approx\textstyle\sum_{k=1}^{p}\htmlClass{tc-learned}{b_k(g)}\,\htmlClass{tc-learned}{\tau_k(y)}+b_0" /></div>
</div>
<div class="layer" :class="{ 'is-context': $clicks === 0 }">
  <DeepONetRod :heat="$clicks >= 2 ? 1 : 0" :probe="$clicks >= 3 ? 1 : 0" :hot="$clicks === 2 ? 'branch' : $clicks === 3 ? 'trunk' : null" />
  <div class="cap">
    <span v-if="$clicks <= 1">From the last slide: the sensors on <Tex e="g_*" /> feed the <b>branch</b>, the thermometer position y feeds the <b>trunk</b>; together they give <Tex e="\mathcal G_\theta(g_*)(y)\approx\mathcal G_T(g_*)(y)" />.</span>
    <span v-else-if="$clicks === 2"><b class="c-focus">Heat a different spot:</b> new g at the same sensors → the branch recomputes b<sub>k</sub>.</span>
    <span v-else-if="$clicks === 3"><b class="c-focus">Move the thermometer:</b> only the trunk recomputes τ<sub>k</sub>(y).</span>
    <span v-else>Paper: forced pendulum. Branch = forcing at fixed times, trunk = query time. Inputs that differ only <i>between</i> sensors look identical (Fig. 6 varies the sensor count).</span>
  </div>
</div>
</div>

<Src :badge="['paper figure', 'computed (right)']">Lu, Jin &amp; Karniadakis, arXiv 1910.03193v3, Fig. 1, §4.2 · τ<sub>k</sub> = figure's t<sub>k</sub> · right: exact solutions</Src>

<style>
.cap { font-size: 14px; margin-top: 6px; min-height: 40px; }
.don-eq { font-size: 20px; text-align: center; }
</style>

<!--
5d의 센서와 온도계를 원 논문 Fig. 1 위에 대응시킵니다. (앞 장의 LNO가 DeepONet과 닮은 구조였습니다.) 새 초기 온도 g_*를 센서에서 읽는 쪽이 branch, 온도계 위치 y를 받는 쪽이 trunk입니다. 두 출력을 합쳐 목표값 𝒢_T(g_*)(y)의 근사값 𝒢_θ(g_*)(y)를 계산합니다.
원 논문 Fig. 1을 A에서 D로 읽습니다. A의 위쪽 입력 u(x₁)…u(x_m)은 여기서 초기 온도 g의 센서값입니다.

[click] D를 확대합니다. 위쪽 branch가 b_k, 아래쪽 trunk가 t_k(여기서는 시간과 헷갈리지 않게 τ_k로 씁니다)를 냅니다. 두 화살표가 만나는 ×에서 내적을 취해 질의 위치의 값 하나를 얻습니다.

[click] 가열 위치를 바꾸면? 같은 센서(자주색 점)에서 새 g를 읽어 branch 출력이 바뀝니다.

[click] 온도계를 옮기면? branch 출력은 그대로 두고 trunk만 다시 계산합니다. 학습할 때는 이렇게 예측한 값을 여러 (g, y)의 기준해와 비교합니다. (오른쪽 곡선은 정확해이며 학습된 네트워크 출력이 아닙니다.)

[click] 원 논문의 강제진자: 외력 파형이 달라지면 같은 진자도 다른 궤적을 그립니다. branch에는 고정 시각들에서 읽은 외력이, trunk에는 응답을 알고 싶은 시각이 들어갑니다. 센서 사이에서 외력이 빠르게 변하면 branch가 두 파형을 구별하기 어렵습니다. Fig. 6은 센서 수를 바꿔 이 문제를 시험합니다.
-->

---
section: II · Fourier Neural Operator
---

# FNO

<p class="subtitle">What Does an FNO Map, End to End?</p>

<div class="fnofigA"><FigFocus src="/figures/part-ii/fno_fig2.png" alt="Li et al. Fig. 2: FNO architecture and the inside of one Fourier layer" :aspect="1620/616" :step="0"
  :boxes="[{ x: 0, y: 14, w: 100, h: 22, at: 0, label: '(a) lift P → Fourier layers → project Q', below: true }]" /></div>

<div class="fnodemoA"><FnoLayerDemo :step="0" /></div>

<div class="fcapA">Same <Tex e="\mathcal G_T" />, now on a regular grid: the whole initial field in, the whole field at time T out. P lifts each grid point to feature channels; L Fourier layers; Q reads the output. <span class="muted">(figure's ‘layer T’ = last layer, not time)</span></div>

<Src :badge="['paper figure', 'computed (below), illustrative weights']">Li et al., ICLR 2021, Fig. 2, §§3–4 · below: real DFT, 64 points, illustrative channel curves</Src>

<style>
.fnofigA { width: 620px; margin: -6px auto 0; }
.fnodemoA { zoom: 1.2; margin-top: 4px; }
.fcapA { font-size: 14.5px; margin-top: 6px; line-height: 1.45; }
</style>

<!--
같은 𝒢_T를 이번에는 규칙 격자에서 계산합니다. 입력은 격자 위의 초기 온도장, 출력은 시간 T의 온도장 전체입니다. 먼저 각 격자점의 입력을 여러 특징 채널로 펼칩니다(lifting, P).

(아래 그림: 막대 온도 같은 1차원 장을 격자에 놓고 P로 여러 채널로 펼친 뒤, 층을 지나 Q로 u를 읽는 흐름.)
전환: "그 Fourier layer 하나 안에서는 무슨 일이 일어날까요?"
-->

---
section: II · Fourier Neural Operator
clicks: 3
---

# FNO

<p class="subtitle">How Does One Layer Mix Information Across a Field?</p>

<div class="fnofig"><FigFocus src="/figures/part-ii/fno_fig2.png" alt="Li et al. Fig. 2: FNO architecture and the inside of one Fourier layer" :aspect="1620/616" :step="$clicks + 1"
  :boxes="[
    { x: 9, y: 50, w: 82, h: 49.5, at: 1, label: '(b) one Fourier layer' },
    { x: 11, y: 51, w: 58, h: 26, at: 2, label: 'Fourier path' },
    { x: 11, y: 70, w: 60, h: 29.5, at: 3, label: 'pointwise path' },
    { x: 70, y: 66, w: 20, h: 21, at: 4, label: 'add, then σ' },
  ]" /></div>

<div class="fnodemo"><FnoLayerDemo :step="$clicks + 1" /></div>

<div class="fcap">
  <span v-if="$clicks === 0">One layer: the feature field v(x) takes two paths. Below: one channel with a broad and a narrow hot spot.</span>
  <span v-else-if="$clicks === 1"><b>Fourier path:</b> FFT → for each kept low mode, a learned matrix <Tex e="R_k" /> mixes channels → other modes set to 0 → inverse FFT. A mode's coefficient comes from the whole grid, so distant points meet in one layer.</span>
  <span v-else-if="$clicks === 2"><b>Pointwise path:</b> the same linear map <Tex e="W" /> at every location carries local features forward.</span>
  <span v-else>Add, apply σ, repeat; Q reads the output channels. FFTs are fixed; P, Q, W, R<sub>k</sub> are trained on input/output field pairs. Paper: Darcy flow, permeability <Tex e="a(x)\mapsto" /> pressure <Tex e="u(x)" />.</span>
</div>

<Src :badge="['paper figure', 'computed (below), illustrative weights']">Li et al., ICLR 2021, Fig. 2, §§3–4 · below: real DFT, 64 points, R<sub>k</sub> = e<sup>−k/5</sup>, W = 0.5 (not trained)</Src>

<style>
.fnofig { width: 420px; margin: -10px auto 0; }
.fnodemo { zoom: 1.12; margin-top: 2px; }
.fcap { font-size: 14px; margin-top: 4px; min-height: 40px; line-height: 1.45; }
</style>

<!--
(a)의 Fourier layer 하나를 (b)로 확대합니다. 특징장 v가 두 경로를 지납니다. 아래에 채널 하나의 v(x)를 그렸습니다. 넓은 열점 하나와 좁고 날카로운 열점 하나가 있는 장입니다.

[click] 위쪽 경로: FFT를 하면 모드별 진폭 막대가 됩니다. k_max = 8까지만 남기고 R_k를 곱한 뒤 역변환하면 K v가 나옵니다. 넓은 열점은 거의 그대로인데, 좁은 열점은 낮고 넓게 뭉개집니다. 좁은 열점을 만드는 고주파 모드가 잘렸기 때문입니다. 화면의 R_k와 W는 설명용 고정값이고 학습된 값이 아닙니다. 실제 FNO는 선택한 저주파 모드마다 학습 행렬 R_k로 채널을 섞고, 나머지 모드는 0으로 두고 inverse FFT. 한 모드의 계수는 격자 전체에서 계산되므로 떨어진 위치의 정보가 같은 층에서 만납니다.

[click] 아래쪽 경로: 모든 위치에 같은 선형변환 W(아래 그림의 W v는 좁은 열점의 날카로운 모양을 그대로 지닙니다). 각 위치의 특징을 그 위치에서 섞어 전달합니다.

[click] 두 결과를 +에서 더하고 σ(여기서는 GELU)를 거칩니다. 국소 경로가 고주파 정보를 다음 층으로 넘겨 준다는 점이 Fourier 경로의 절단을 보완합니다. 층을 반복한 뒤 Q로 출력 채널을 읽습니다. FFT와 inverse FFT는 고정 연산이고, 학습하는 것은 P, Q, W, R_k입니다.
원 논문의 Darcy 유동: 정사각형 영역에서 유체가 어디를 쉽게 통과하는지 나타낸 투수계수 지도 a(x)를 바꾸면 압력장 전체가 달라집니다. 논문이 학습한 사상은 a ↦ u이고, 층을 통과하는 일은 정상 압력장을 계산하는 중간 연산입니다. 층 번호는 물리 시간과 무관합니다.
(부록 C: v_{ℓ+1} = σ(W_ℓ v_ℓ + 𝓕⁻¹[R_ℓ 𝓕(v_ℓ)]). 같은 모드의 가중치를 더 촘촘한 격자에서 다시 쓸 수 있지만, 새 격자에서의 정확도는 별도로 평가합니다.)
-->

---
section: II · Fourier Neural Operator · trained demo
clicks: 3
---

# FNO

<p class="subtitle">Can One Trained Network Answer a New Initial Condition?</p>

<FnoBurgersDemo :step="$clicks" />

<Src :badge="['computed', 'trained here']">u<sub>t</sub> + u u<sub>x</sub> = 0.01 u<sub>xx</sub>, periodic · u₀ ↦ u(t, ·) at t = 0.01 … 0.5 (50 output channels, one pass) · 1000 train / 200 test · FNO 146k vs CNN 107k params, same loss · experiments/fno_burgers.py</Src>

<!--
직접 학습시킨 FNO입니다. 점성 Burgers 방정식, 주기 경계, ν = 0.01. 학습한 연산자는 초기장 u₀에서 t = 0.01, 0.02, …, 0.5의 장 50개로 가는 사상이고, 순전파 한 번에 50개 시각이 모두 나옵니다(출력 채널 50개). 그래서 시간 슬라이더는 모델이 실제로 예측한 시각만 지나갑니다. 사이를 보간하지 않습니다. 기준해는 스펙트럴 solver로 구했고, 훈련 쌍 1000개, 시험 쌍 200개입니다. 비교 대상은 비슷한 크기의 평범한 CNN입니다(입력·출력·데이터·손실이 같고, 각 층이 가까운 격자점만 섞는다는 점만 다릅니다).
지금 보이는 입력은 훈련에 쓰지 않은 시험 장이고, PINN 데모와 같은 초기장입니다. 초록 점선이 solver, 자홍이 FNO, 회색이 CNN, 지금은 t = T = 0.5입니다. 가중치는 고정이고 순전파 한 번으로 50개 장이 나옵니다. 이 장은 시험 집합에서 FNO 오차가 큰 편(상위 7%)인데도 T에서 0.008입니다. 같은 장에서 PINN은 0.0009로 더 정확했지만, 그 한 장을 위해 3만 스텝을 학습했고 초기장이 바뀌면 다시 학습해야 합니다. FNO는 다시 학습하지 않고 답합니다.
(▶를 누르면 50개 예측을 영상처럼 재생합니다. 처음에는 CNN도 거의 맞다가 시간이 지날수록 벌어지는 것이 보입니다. t = 0.01에서는 두 모델 모두 오차 약 0.006이고, T에서는 CNN이 0.11입니다. 짧은 시간에는 이웃 격자점만 보면 되지만, 시간이 길어질수록 멀리서 오는 정보가 필요하기 때문입니다.)

[click] 다른 시험 장입니다. FNO 0.011, CNN 0.27.

[click] 훈련 분포 밖의 모양, 순수한 sine 파형입니다. 훈련에서 본 적 없는 종류의 입력인데도 FNO 오차는 T에서 0.002입니다. (오른쪽 칩으로 다른 입력도 바로 바꿔 볼 수 있습니다. 점선 칩이 분포 밖 모양입니다.)

[click] 학습 곡선. 가로축은 학습 스텝이고 물리 시간이 아닙니다. 같은 손실, 같은 스텝 수에서 시험 오차(50개 시각 평균)는 FNO 0.005, CNN 0.06이고, T에서는 0.006 대 0.15입니다. CNN은 훈련 데이터에서도 0.058이라 외우기 문제가 아니라, 국소 층만으로는 이 크기에서 연산자를 표현하기 어렵다는 쪽입니다. "연산자를 배운다"는 것은 새 초기조건마다 다시 학습하지 않고 같은 가중치로 답한다는 뜻입니다.
-->

---
section: II · MeshGraphNet
clicks: 5
---

# MeshGraphNet

<p class="subtitle">What Can One Mesh Node Learn from Its Neighbors?</p>

<div class="grid grid-cols-[470px_1fr] gap-5 items-start">
<FigFocus src="/figures/part-ii/meshgraphnets_fig1.png" alt="Pfaff et al. Fig. 1: graph encoding, message passing, decoding and rollout on SphereDynamic" :aspect="1620/816"
  :boxes="[
    { x: 1, y: 50, w: 20, h: 46, at: 0, label: 'black = mesh edges · red = world (contact) edges' },
    { x: 66, y: 58, w: 31, h: 14, at: 0 },
    { x: 1, y: 50, w: 20, h: 46, at: 1, label: 'encoder' },
    { x: 23, y: 50, w: 19.5, h: 46, at: [2, 3], label: 'processor × L' },
    { x: 45, y: 50, w: 20, h: 46, at: 4, label: 'decoder' },
    { x: 34, y: 2, w: 66, h: 40, at: 4, label: 'update, then rollout', below: true },
  ]" />
<div>
  <MeshMessage :step="Math.min($clicks, 4)" style="width: 100%; height: auto" />
  <div class="lbl muted">CylinderFlow-like: one node beside the cylinder</div>
</div>
</div>

<div v-if="$clicks < 5" class="mcards">
  <div :class="{ on: $clicks === 1 }"><b>Encode</b> node MLP: momentum, node type (fluid, wall, inlet/outlet) · edge MLP: relative position, distance</div>
  <div :class="{ on: $clicks === 2 || $clicks === 3 }"><b>Process × L</b> edges update from both end nodes; nodes sum incoming messages. Same physical time</div>
  <div :class="{ on: $clicks === 4 }"><b>Decode + integrate</b> Δmomentum added to the state, pressure read out. Only now does time advance one step</div>
</div>

<div v-else class="qframe mt-3">Reheat only the left end of the rod. Where does the new information go: the PINN's IC loss, the operator's input, or the mesh's starting node values?</div>

<Src :badge="['paper figure', 'schematic (right)']">Pfaff et al., ICLR 2021 (arXiv 2010.03409v4), Fig. 1, §§3.1, 3.3, 4, Eq. (1) · right: seeded mesh, not simulation data</Src>

<style>
.mcards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-top: 10px; font-size: 13px; }
.mcards > div { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 6px 10px; transition: background var(--t-fast), border-color var(--t-fast); }
.mcards > div.on { background: #fdf1e8; border-color: var(--c-focus); }
.mcards b { display: block; color: var(--blue); font-size: 14px; }
</style>

<!--
열방정식에서 원기둥으로. 같은 막대를 간격이 다른 구간들로 나눠 봅시다. 이웃 온도가 같아도 두 점 사이 거리가 바뀌면 온도 기울기가 달라집니다. 노드에 현재 온도를, 간선에 상대 위치와 거리를 넣으면, 이웃과의 관계로 한 스텝의 온도 변화를 배우는 모델을 만들 수 있습니다. 원 논문은 이 방식을 복잡한 형상 위의 동역학에 적용했습니다.
Fig. 1은 천과 구가 접촉하는 SphereDynamic입니다. 검은 간선은 원래 메시의 연결, 빨간 간선은 공간상 가까워 접촉할 수 있는 점들의 연결입니다. 오른쪽은 같은 구조를 유체에 적용한 CylinderFlow를 개략적으로 그린 것입니다. 원기둥 옆 노드 하나를 확대합니다.

[click] Encode: 노드 MLP는 현재 운동량과 노드 유형(유체·벽·입출구)을, 간선 MLP는 연결된 두 점의 상대 위치와 거리를 특징 벡터로 바꿉니다.

[click] Process: 각 간선이 양 끝 노드와 간선 특징으로 메시지를 갱신하고, 각 노드는 들어온 메시지의 합으로 자신의 특징을 갱신합니다.

[click] 이 블록을 L번 반복하면 여러 간선 너머의 상태도 영향을 줍니다. 중요한 점: 메시지 전달을 여러 번 해도 같은 물리 시각의 숨은 특징만 바뀝니다.

[click] Decode and integrate: 노드별 운동량 변화량을 현재 운동량에 더해 다음 상태를 만들고, 압력은 별도 출력에서 직접 읽습니다. 이때 비로소 물리 시간이 한 스텝 진행합니다. 훈련에서는 시뮬레이터의 한 스텝 정답과 비교하고, 추론에서는 갱신한 상태를 다음 입력으로 돌려주어 여러 스텝 추적합니다(위쪽 점선 화살표, iterative rollout).

[click] 세 방법을 묶는 질문: 막대의 왼쪽만 다시 데우면 어디에 새 정보를 넣을까요? 단일 문제 PINN에서는 초기조건 손실에 새 측정값이 들어갑니다. DeepONet과 FNO에서는 새 초기 온도장이 학습된 연산자의 입력입니다. 메시 모델에서는 노드 온도를 새 값으로 시작해 한 스텝씩 갱신합니다. 이 차이가 Part III에서 여러 소자 설계를 같은 모델로 평가할 수 있는지 묻는 출발점입니다.
전환: "초기 온도를 바꿀 때마다 같은 연산자를 다시 쓸 수 있었습니다. 광소자의 구조를 바꿀 때마다 전기장을 구하는 일에도 이 아이디어를 쓸 수 있을까요?"
-->

---
section: II · MeshGraphNet · trained demo
clicks: 3
---

# MeshGraphNet

<p class="subtitle">How Do Local Updates Become a Trajectory?</p>

<MgnWaveDemo :step="$clicks" />

<Src :badge="['computed', 'trained here']">u<sub>tt</sub> = ∇²u · 847-node mesh · P1 FEM reference · 48 train trajectories · 12k steps · experiments/mgn_wave.py</Src>

<!--
직접 학습시킨 작은 MeshGraphNet입니다. CylinderFlow 대신 같은 모양의 더 작은 계를 골랐습니다. 원기둥(고정된 기둥)이 박힌 막 위의 파동 u_tt = ∇²u이고, 847개 노드의 비정형 삼각형 메시 위에서 유한요소 solver로 기준해를 만들었습니다. 모델은 앞 장의 encode → process ×6 → decode 구조로, 노드마다 한 스텝 Δt = 0.02 동안의 가속도를 예측하고 이를 더해 다음 상태를 만듭니다. 한 모델 스텝은 solver의 4개 소스텝이라 바로 옆 이웃만으로는 답이 나오지 않습니다. 비교 모델은 한 문장으로: "같은 MLP에서 메시지 전달만 뺀 것", 즉 각 노드가 자기 상태만 보고 예측합니다. 두 모델은 같은 데이터와 같은 한 스텝 손실로 학습했습니다.
지금은 rollout step n = 1, 참 상태에서 한 스텝만 예측한 결과입니다. 세 그림이 거의 같아 보입니다. 오차는 MeshGraphNet 3.7×10⁻⁴, 메시지 없는 모델 2.7×10⁻³으로 10배 차이지만 눈으로는 구별이 안 됩니다.

[click] n = 25. 이제 모델은 자기 예측을 25번 다시 입력으로 받았습니다. MeshGraphNet은 펄스가 퍼지고 원기둥에 부딪히는 모습을 따라갑니다. 메시지가 없는 모델은 이웃의 값을 모르니 파동을 옆으로 전달하지 못하고, 처음 자리에서 고리 모양으로 남아 있습니다.

[click] n = 100, 물리 시간 t = 2.1. 벽과 원기둥에서 여러 번 반사된 무늬를 MeshGraphNet은 대체로 따라가고(RMSE 0.024, 파동 자체의 RMS는 0.062), 메시지 없는 모델의 오차는 파동 자체의 크기와 같아집니다(0.066). 아래 그래프의 가로축은 rollout step, 즉 물리 시간입니다. 국소 갱신이 궤적이 되려면 이웃에게서 정보를 받아야 하고, 작은 한 스텝 오차도 쌓여 가므로 MeshGraphNet의 오차도 처음 25스텝 동안 커집니다.

[click] 학습 곡선. 가로축은 학습 스텝입니다. 같은 손실에서 메시지 없는 모델은 4×10⁻³에서 멈추고, MeshGraphNet은 4×10⁻⁴까지 내려갑니다.
(슬라이더와 ▶로 rollout을 직접 돌려 볼 수 있습니다. 학습 때 입력에 작은 잡음을 넣어 rollout을 안정시키는 원 논문의 방법을 따랐습니다.)
-->

---
section: II · Try it yourself
---

# NVIDIA PhysicsNeMo

<p class="subtitle">Ready-to-Run SciML Examples</p>

<div class="pn-sub">An open-source PyTorch framework from NVIDIA with model implementations and training examples.</div>

<table class="pn-tab"><tbody>
  <tr><th>method from Part II</th><th>official example to run</th></tr>
  <tr><td><b>PINN</b></td><td>flow in a square cavity whose top wall moves (lid-driven cavity)</td></tr>
  <tr><td><b>DeepONet · FNO</b></td><td>Darcy flow: permeability map → pressure field</td></tr>
  <tr><td><b>MeshGraphNet</b></td><td>vortices shedding periodically behind a cylinder</td></tr>
</tbody></table>

<Src>github.com/NVIDIA/physicsnemo · PhysicsNeMo docs (26.11): examples index; DeepONet and FNO Darcy examples</Src>

<style>
.pn-sub { font-size: 17px; color: var(--fg-muted); margin: 6px 0 28px; }
.pn-tab { width: 100%; border-collapse: collapse; font-size: 18px; }
.pn-tab th { text-align: left; color: var(--blue); border-bottom: 2px solid var(--navy); padding: 6px 12px; font-size: 15px; }
.pn-tab td { border-bottom: 1px solid var(--rule); padding: 14px 12px; }
.pn-tab td:first-child { width: 260px; color: var(--navy); }
</style>

<!--
앞에서 본 모델을 직접 써보고 싶다면 NVIDIA의 PhysicsNeMo에서 시작할 수 있습니다. 모델 구현과 학습 예제를 제공하는 오픈소스 PyTorch 프레임워크입니다. PINN은 윗벽이 움직이는 사각 공동 안의 유동, DeepONet과 FNO는 투수계수 지도에서 압력장을 예측하는 Darcy 유동, MeshGraphNet은 원기둥 뒤에서 주기적으로 떨어져 나오는 와류 예제가 있습니다. 방금 본 원기둥 뒤 와류도 MeshGraphNet 학습 예제로 공개돼 있습니다.
전환: "이제 연산자를 실제 광소자 설계에 쓰는 사례를 보겠습니다."
-->
