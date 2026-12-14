---
section: Part 1 · Towards Faster Simulation
---

# Physics-Informed Neural Network

<p class="subtitle">Motivation</p>

<div class="quotes">
  <blockquote>“… for many cases pertaining to the modeling of physical and biological systems, there [exists] <span class="qh">a vast amount of prior knowledge that is currently not being utilized</span> in modern machine learning practice.”</blockquote>
  <blockquote>“… this prior information can act as <span class="qh">a regularization agent that constrains the space of admissible solutions</span> to a manageable size …”</blockquote>
</div>

<div class="qsrc">— Raissi, Perdikaris &amp; Karniadakis (2017), <i>Physics Informed Deep Learning (Part I)</i>, §1, p. 2</div>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a></Src>

<style>
.quotes { display: flex; flex-direction: column; gap: 26px; margin-top: 30px; }
.quotes blockquote { margin: 0; border-left: 4px solid var(--key-line); padding: 6px 0 6px 22px; font-size: 22px; line-height: 1.5; color: var(--fg); background: none; font-style: normal; }
.qh { color: var(--c-focus); font-weight: 700; }
.qsrc { position: absolute; left: 62px; bottom: 54px; font-size: 15px; color: var(--fg-muted); }
</style>

<!--
Raissi, Perdikaris, Karniadakis의 PINN 논문에서 두 문장을 가져왔습니다.

첫 번째 인용문에서 저자들이 아깝다고 본 건 이미 알고 있는 지식입니다. 물리나 생물 시스템을 모델링할 때 쓸 수 있는 사전 지식이 많은데, 학습 과정에서 상당 부분이 빠져 있다는 거죠.

관측점 몇 개를 정확히 지나는 곡선은 아주 많습니다. 여기에 그 사이에서도 지배방정식을 만족해야 한다는 조건을 걸면, 후보가 훨씬 줄어듭니다.

두 번째 문장의 **regularization**이 바로 그 역할입니다. 가능한 해의 공간을 다룰 만한 크기로 줄여 주는 거죠. 그럼 방정식을 신경망이 학습할 수 있는 조건으로 어떻게 바꿀까요?
-->

---
section: Part 1 · Towards Faster Simulation
---

# Physics-Informed Neural Network

<p class="subtitle">Problem Setup</p>

<div class="eqc ps-eq">

$$
\htmlClass{tc-field}{u}_t+\htmlClass{tc-physics}{\mathcal N[u;\lambda]}=0,\qquad x\in\Omega,\quad t\in[0,T]
$$

</div>

<div class="ps-defs">
  <div><Tex e="\htmlClass{tc-field}{u(t,x)}" /> — solution field</div>
  <div><Tex e="\htmlClass{tc-physics}{\mathcal N}" /> — spatial differential operator</div>
  <div><Tex e="\lambda" /> — physical parameters</div>
</div>

<table class="ptab ps-tab">
  <thead><tr><th>Prior knowledge</th><th>Role in a PINN</th></tr></thead>
  <tbody>
    <tr><td>Universal approximation</td><td>Approximate the solution with a neural network <Tex e="\htmlClass{tc-learned}{u_\theta(t,x)}" />.</td></tr>
    <tr><td>Automatic differentiation</td><td>Compute <Tex e="\partial_t u_\theta,\ \partial_x u_\theta,\ \partial_{xx}u_\theta" /> from the network.</td></tr>
  </tbody>
</table>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a></Src>

<style>
.ps-eq { font-size: 1.45em; margin: 22px 0 10px; }
.ps-defs { display: flex; justify-content: center; gap: 40px; font-size: 18px; margin-bottom: 34px; }
.ps-tab { font-size: 18px; }
.ps-tab td { padding: 12px; }
.ps-tab td:first-child { width: 280px; color: var(--navy); font-weight: 600; }
</style>

<!--
구하려는 건 시각 t와 위치 x에서의 물리량 u입니다. 위 식에서 𝒩은 공간 미분 등이 들어가는 연산자이고, λ는 물리 계수입니다.

아래 표의 두 줄이 PINN이 기대는 두 가지 도구입니다. 먼저 universal approximation, 좌표 두 개를 넣으면 그 점의 값을 돌려주는 신경망 u_θ로 해를 근사해 보겠습니다.

다음은 automatic differentiation입니다. 이 출력을 시간이나 위치에 대해 자동미분하면, 방정식에 필요한 시간 변화율과 공간 미분값, 즉 ∂_t u_θ, ∂_x u_θ, ∂_xx u_θ까지 얻을 수 있습니다. 여기서 미분하는 대상은 **입력 좌표**입니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 1
---

# Physics-Informed Neural Network

<p class="subtitle">Data-driven Solution and Data-driven Discovery</p>

<div class="eqc dd-eq">

$$
u_t+\lambda_1u\,u_x-\lambda_2u_{xx}=0
$$

</div>

<table class="ptab dd-tab" :class="{ sol: $clicks >= 1 }">
  <thead><tr><th></th><th class="s">Data-driven Solution</th><th class="d">Data-driven Discovery</th></tr></thead>
  <tbody>
    <tr><td>Given</td><td class="s">PDE and coefficients, initial and boundary data</td><td class="d">PDE terms, observations of <Tex e="u(t,x)" /></td></tr>
    <tr><td>Coefficients</td><td class="s"><Tex e="\lambda_1=1,\quad\lambda_2=0.01/\pi" /></td><td class="d">Unknown <Tex e="\htmlClass{tc-learned}{\lambda_1,\lambda_2}" /></td></tr>
    <tr><td>Learn</td><td class="s"><Tex e="\htmlClass{tc-learned}{u_\theta(t,x)}" /></td><td class="d"><Tex e="\htmlClass{tc-learned}{u_\theta(t,x)}" /> and <Tex e="\htmlClass{tc-learned}{\lambda_1,\lambda_2}" /></td></tr>
  </tbody>
</table>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a></Src>

<style>
.dd-eq { font-size: 1.4em; margin: 20px 0 26px; }
.dd-tab { font-size: 18px; }
.dd-tab td { padding: 14px 12px; }
.dd-tab td:first-child { width: 150px; color: var(--navy); font-weight: 600; }
.dd-tab th.s, .dd-tab th.d { font-size: 17px; width: 37%; }
.dd-tab .s, .dd-tab .d { transition: background var(--t-fast), opacity var(--t-fast); }
.dd-tab.sol .s { background: color-mix(in srgb, var(--c-focus) 9%, white); }
.dd-tab.sol th.s { color: var(--c-focus); }
.dd-tab.sol .d { opacity: var(--op-context); }
</style>

<!--
Burgers 방정식에서 가운데 항은 값이 이동하는 효과, 마지막 항은 급한 공간 변화를 완화하는 확산 효과를 나타냅니다. 같은 식으로 서로 다른 두 문제를 풀 수 있습니다.

왼쪽 **Solution**에서는 두 항의 계수를 알고 있습니다. λ₁ = 1, λ₂ = 0.01/π로 두고, 초기값과 경계값까지 주고 이후의 해를 구합니다.

오른쪽 **Discovery**에서는 관측한 해를 가지고 두 계수가 얼마인지도 함께 추정합니다. 이 예에서는 어떤 항이 식에 들어갈지까지 사람이 정해 줬다는 점을 기억해 주세요.

[click]
지금부터는 계수가 주어진 왼쪽 Solution 문제를 풀어 보겠습니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 2
---

# Continuous-Time PINN

<p class="subtitle">Neural Network Approximation and PDE Residual</p>

<div class="eqc nn-map">

$$
\htmlClass{tc-focus}{(t,x)}\xrightarrow{\;\mathrm{Neural\ Network}\;\htmlClass{tc-learned}{\theta}\;}\htmlClass{tc-learned}{u_\theta(t,x)}\approx u(t,x)
$$

</div>

<div class="res-box">
  <div v-if="$clicks === 0" class="eqc">

$$
u_t+\mathcal N[u;\lambda]=0
$$

  </div>
  <div v-else-if="$clicks === 1" class="eqc">
    <div class="step-lbl">PDE Residual</div>

$$
\htmlClass{tc-error}{f_\theta(t,x)}:=\partial_t \htmlClass{tc-learned}{u_\theta}(t,x)+\mathcal N[\htmlClass{tc-learned}{u_\theta};\lambda]
$$

  </div>
  <div v-else class="eqc">
    <div class="step-lbl">Viscous Burgers Equation</div>

$$
\htmlClass{tc-error}{f_\theta(t,x)}=
\htmlClass{tc-focus}{\frac{\partial u_\theta}{\partial t}}
+u_\theta\htmlClass{tc-focus}{\frac{\partial u_\theta}{\partial x}}
-\frac{0.01}{\pi}\htmlClass{tc-focus}{\frac{\partial^2 u_\theta}{\partial x^2}}
$$

  <div class="ad">automatic differentiation of the same network</div>
  </div>
</div>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a></Src>

<style>
.nn-map { font-size: 1.3em; margin: 30px 0 30px; }
.res-box { min-height: 220px; border-top: 1px dashed var(--rule); padding-top: 24px; }
.res-box .eqc { font-size: 1.45em; }
.step-lbl { font-size: 14px; font-weight: 700; color: var(--blue); text-align: center; text-transform: uppercase; letter-spacing: .03em; }
.ad { font-size: 14px; text-align: center; color: var(--c-focus); font-weight: 600; }
</style>

<!--
Continuous-time PINN에서는 시간도 입력입니다. 위처럼 관심 있는 시각과 위치 (t, x)를 지정하면 신경망이 그 점에서 해가 얼마인지 바로 돌려줍니다. 아래는 원래 방정식입니다.

[click]
이 예측을 원래 방정식에 대입해 볼게요. 정확한 해라면 좌변은 0입니다. 실제로 얼마가 남는지를 나타내는 f_θ가 **PDE residual**, 즉 잔차입니다.

[click]
Burgers 식에 넣으면 이렇게 됩니다. 색이 들어간 세 미분항은 모두 같은 신경망을 자동미분해 얻습니다. 그래서 정답을 몰라도 해당 지점에서 예측이 방정식과 얼마나 어긋나는지 계산할 수 있습니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 4
---

# Continuous-Time PINN

<p class="subtitle">Physics-Informed Loss Function</p>

<div class="pl">
  <div class="pl-l">
    <div class="fade" :class="{ off: $clicks < 1 }">
      <div class="lh">Data Loss</div>
      <Tex display e="\mathrm{MSE}_u=\frac{1}{N_u}\sum_{i=1}^{N_u}\left|\htmlClass{tc-learned}{u_\theta}(t_u^i,x_u^i)-u^i\right|^2" />
    </div>
    <div class="fade" :class="{ off: $clicks < 2 }">
      <div class="lh c-error">Physics Loss</div>
      <Tex display e="\mathrm{MSE}_f=\frac{1}{N_f}\sum_{i=1}^{N_f}\left|\htmlClass{tc-error}{f_\theta}(t_f^i,x_f^i)\right|^2" />
    </div>
    <div class="fade" :class="{ off: $clicks < 3 }">
      <div class="lh">Total Loss</div>
      <Tex display e="\boxed{\mathcal L(\theta)=\mathrm{MSE}_u+\mathrm{MSE}_f}" />
      <div class="dd">
        <div>Differentiate with respect to <Tex e="\htmlClass{tc-focus}{(t,x)}" /> → Evaluate the PDE residual</div>
        <div>Differentiate with respect to <Tex e="\htmlClass{tc-learned}{\theta}" /> → Train the network</div>
      </div>
    </div>
  </div>
  <div class="pl-r">
    <div class="icbc"><Tex e="\htmlClass{tc-physics}{u(0,x)=-\sin(\pi x),\qquad u(t,-1)=u(t,1)=0}" /></div>
    <PinnDomain :step="$clicks" />
    <div class="plab fade" :class="{ off: $clicks < 4 }">PINN prediction</div>
  </div>
</div>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a></Src>

<style>
.pl { display: grid; grid-template-columns: 55% 45%; gap: 0; margin-top: 4px; }
.pl-l { font-size: 0.86em; padding-right: 14px; }
.pl-l .katex-display { margin: 2px 0 8px; }
.lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.dd { font-size: 15px; line-height: 1.6; margin-top: 2px; }
.pl-r { display: flex; flex-direction: column; gap: 8px; padding-top: 30px; }
.icbc { font-size: 15px; text-align: center; }
.plab { text-align: center; font-size: 16px; font-weight: 700; color: var(--c-learned); }
</style>

<!--
오른쪽 그림은 가로가 시간, 세로가 위치입니다. 왼쪽 변은 시작 시각 t = 0의 초기조건이고, 위아래 변은 공간의 양 끝 x = 1, x = −1의 경계입니다. 위에 적힌 대로 초기값은 −sin(πx), 경계값은 0입니다.

[click]
먼저 × 표시가 있는 곳, 100개 점에서는 초기값이나 경계값을 압니다. 예측과 알려진 값의 차이를 제곱해 평균한 게 첫 번째 손실, data loss입니다.

[click]
안쪽에 찍히는 빨간 점에서는 무엇과 비교할까요? 여기선 u의 정답이 없어도 됩니다. 방금 계산한 **방정식의 잔차**를 0과 비교하는 physics loss입니다. 논문에서는 이런 점을 만 개 썼고, 그림에는 일부만 그렸습니다.

[click]
두 손실을 더해 학습합니다. 잔차를 구할 때는 좌표 (t, x)에 대해 미분했고, 이제 가중치를 고칠 때는 전체 손실을 θ에 대해 미분합니다.

[click]
마지막으로 같은 좌표에 학습한 모델의 출력, PINN prediction을 색으로 채웠습니다. 안쪽 점들에서는 이 색에 해당하는 정답을 주지 않고 방정식만 검사했죠.
-->

---
section: Part 1 · Towards Faster Simulation
---

# Continuous-Time PINN

<p class="subtitle">Results</p>

<div class="rs">
  <div class="col">
    <div class="figlbl">Viscous Burgers Equation</div>
    <div class="paper-fig"><img src="/figures/part-i/pinn_burgers_continuous.png" alt="Raissi et al. Fig. 1: Burgers PINN prediction and three time slices"></div>
    <div class="err">Relative <Tex e="L^2" /> error &nbsp;<b class="num"><Tex e="6.7\times10^{-4}" /></b></div>
  </div>
  <div class="col">
    <div class="figlbl">Nonlinear Schrödinger Equation</div>
    <div class="paper-fig"><img src="/figures/part-i/pinn_schrodinger.png" alt="Raissi et al. Fig. 2: Schrödinger |h(t,x)| prediction and three time slices"></div>
    <div class="err">Relative <Tex e="L^2" /> error &nbsp;<b class="num"><Tex e="1.97\times10^{-3}" /></b></div>
  </div>
</div>

<Src><a href="https://doi.org/10.1016/j.jcp.2018.10.045" target="_blank">Raissi et al., J. Comput. Phys. 2019</a></Src>

<style>
.rs { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; align-items: start; }
.rs .col { display: flex; flex-direction: column; gap: 6px; align-items: center; }
.rs .paper-fig { width: 400px; height: 300px; display: flex; align-items: flex-start; }
.rs .paper-fig img { width: 100%; height: 100%; object-fit: contain; object-position: top; }
.rs .err { font-size: 17px; }
</style>

<!--
왼쪽은 방금 본 Burgers 결과입니다. 아래 세 그래프는 위의 색 그림을 t = 0.25, 0.50, 0.75 세 시각에서 세로로 잘라 본 겁니다. 가운데 경사가 가팔라지는 곳에서도 빨간 예측선과 파란 기준선이 거의 겹칩니다.

오른쪽은 비선형 Schrödinger 방정식에서 복소수 해의 크기를 본 결과입니다. 가운데 시각에 높고 좁아진 봉우리까지 잘 따라갑니다.

상대 L² 오차는 왼쪽이 6.7×10⁻⁴, 약 0.067%이고, 오른쪽이 1.97×10⁻³, 약 0.197%입니다. 이 두 사례에선 잘 풀렸는데, 해의 모양이 더 단순하면 학습도 더 쉬울까요?
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 1
---

# PINN Limitations

<p class="subtitle">Optimization Difficulty</p>

<div class="ad-eq">
  <Tex e="u_t+\beta u_x=0,\qquad u(0,x)=\sin x,\qquad x\in[0,2\pi)" />
  <Tex e="u(t,x)=\htmlClass{tc-physics}{\sin(x-\beta t)}" />
</div>

<div v-if="$clicks === 0" class="ad-row two">
  <div class="col"><div class="figlbl c-physics">Exact Solution · <Tex e="\beta=30" /></div><img src="/figures/part-i/krish_fig1b_exact.png" alt="Krishnapriyan et al. Fig. 1(b): exact solution for beta = 30"></div>
  <div class="col"><div class="figlbl c-learned">PINN Prediction · <Tex e="\beta=30" /></div><img src="/figures/part-i/krish_fig1c_pinn.png" alt="Krishnapriyan et al. Fig. 1(c): PINN solution for beta = 30"></div>
</div>
<div v-else class="ad-row three">
  <div class="col"><div class="figlbl"><Tex e="\beta=1" /></div><img src="/figures/part-i/krish_fig3a_beta1.png" alt="Loss landscape, beta = 1"></div>
  <div class="col"><div class="figlbl"><Tex e="\beta=10" /></div><img src="/figures/part-i/krish_fig3b_beta10.png" alt="Loss landscape, beta = 10"></div>
  <div class="col hl"><div class="figlbl c-focus"><Tex e="\beta=30" /></div><img src="/figures/part-i/krish_fig3d_beta30.png" alt="Loss landscape, beta = 30"></div>
  <div class="ll-note">Loss landscape around the trained solution: larger advection speed → rougher landscape, harder optimization</div>
</div>

<Src><a href="https://proceedings.neurips.cc/paper/2021/hash/df438e5206f31600e6ae4af72f2725f1-Abstract.html" target="_blank">Krishnapriyan et al., NeurIPS 2021</a></Src>

<style>
.ad-eq { display: flex; justify-content: center; gap: 60px; font-size: 20px; margin: 8px 0 14px; }
.ad-row { display: grid; gap: 18px; align-items: start; }
.ad-row.two { grid-template-columns: 1fr 1fr; }
.ad-row.three { grid-template-columns: repeat(3, 1fr); }
.ad-row .col { display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 4px; border-radius: 4px; }
.ad-row.two img { width: 390px; }
.ad-row.three img { height: 236px; }
.ad-row .col.hl { outline: 2.5px solid var(--c-focus); }
.ll-note { grid-column: 1 / -1; text-align: center; font-size: 15px; color: var(--fg-muted); margin-top: -6px; }
</style>

<!--
이번에는 선형 이류 방정식입니다. 사인파가 모양을 유지한 채 옆으로 움직입니다. 해는 시작할 때의 사인파를 βt만큼 옮긴 sin(x − βt)입니다.

왼쪽 기준해에서 사선 하나를 따라가면 파동의 같은 부분이 이동하는 걸 볼 수 있습니다. 같은 속도 β = 30으로 둔 오른쪽 PINN 예측에선 이 패턴을 제대로 따라가지 못합니다.

[click]
이번엔 속도를 1, 10, 30으로 바꾼 실험에서 학습된 해 주변의 손실 지형입니다. 이 설정에서는 속도가 커질수록 지형이 거칠어지고 최적화가 까다로워졌습니다. 해를 한 줄로 쓸 수 있어도 그 해에 맞는 가중치를 찾기는 어려울 수 있습니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 1
---

# PINN Limitations

<p class="subtitle">Spectral Bias</p>

<div class="sb-eq">
  <Tex e="u_{xx}=f(x),\qquad x\in(0,1),\qquad u(0)=u(1)=0" />
  <div>
    <Tex e="u(x)=\htmlClass{lo}{\sin(2\pi x)}+\htmlClass{hi}{0.1\sin(50\pi x)}" />
    <div class="eqlab"><span><Tex e="\htmlClass{lo}{\sin(2\pi x)}" /> Low frequency</span><span class="sep">·</span><span><Tex e="\htmlClass{hi}{0.1\sin(50\pi x)}" /> High frequency</span></div>
  </div>
</div>

<div class="sb-row fade" :class="{ off: $clicks < 1 }">
  <div class="col"><div class="figlbl">Exact vs. Predicted</div><img src="/figures/part-i/wang_fig1_left.png" alt="Wang et al. Fig. 1 left: exact vs predicted solution"></div>
  <div class="col"><div class="figlbl">Point-wise Error</div><img src="/figures/part-i/wang_fig1_mid.png" alt="Wang et al. Fig. 1 middle: point-wise error"></div>
</div>

<div class="key sb-key fade" :class="{ off: $clicks < 1 }">Neural networks tend to learn low-frequency components first.</div>

<Src><a href="https://doi.org/10.1016/j.cma.2021.113938" target="_blank">Wang et al., CMAME 2021</a></Src>

<style>
.sb-eq { display: flex; justify-content: center; align-items: flex-start; gap: 40px; font-size: 19px; margin: 4px 0 6px; }
.sb-eq :deep(.lo) { color: #1971c2; } .sb-eq :deep(.hi) { color: #b8860b; }
.sb-eq :deep(.katex) { white-space: nowrap; } .sb-eq .eqlab { flex-wrap: nowrap; white-space: nowrap; }
.sb-row { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
.sb-row .col { display: flex; flex-direction: column; align-items: center; }
.sb-row img { height: 248px; }
.sb-key { position: absolute; left: 40px; bottom: 40px; font-size: 18px; }
</style>

<!--
이번 Poisson 방정식의 해에는 파란색 큰 물결 한 번과 그 위에 얹힌 노란색 작은 물결 스물다섯 번이 함께 들어 있습니다. 작은 물결의 진폭은 큰 물결의 10분의 1입니다.

[click]
왼쪽에선 정답과 예측의 전체 윤곽을 보고, 오른쪽에선 위치별 오차를 봐 주세요. 큰 흐름을 따라가는 것과 잔진동까지 복원하는 건 서로 다른 요구입니다.

아래 문장처럼 신경망이 낮은 주파수 성분부터 배우는 경향을 **spectral bias**라고 합니다. 여기 보이는 건 학습 후 남은 오차입니다. 실제로 어느 성분을 먼저 배웠는지는 학습 도중의 예측을 따로 봐야 합니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 2
---

# PINN Limitations

<p class="subtitle">Single-Instance Learning</p>

<div class="eqc si-eq">

$$
u_t=\alpha u_{xx},\qquad u(0,x)=\htmlClass{tc-field}{a(x)},\qquad
x\in[0,2\pi),\quad u(t,x+2\pi)=u(t,x)
$$

</div>

<div class="si-rows"><OperatorRows :second="$clicks === 0 ? 'none' : $clicks === 1 ? 'question' : 'shown'" :theta="$clicks >= 2" /></div>

<div v-if="$clicks === 1" class="si-map">
  <Tex e="\mathrm{NN}_{\theta_1}:\htmlClass{tc-focus}{(t,x)}\longmapsto u_{\theta_1}(t,x)" />
  <span class="muted">— <Tex e="a_1" /> entered only through the loss; there is no input for <Tex e="a_2" /></span>
</div>
<div v-if="$clicks >= 2" class="key si-key">Different initial conditions typically require retraining.</div>

<style>
.si-eq { font-size: 1.1em; margin: 0 0 4px; }
.si-rows { display: flex; justify-content: center; }
.si-map { display: flex; justify-content: center; align-items: baseline; gap: 10px; font-size: 18px; margin-top: 10px; }
.si-map .muted { font-size: 15px; }
.si-key { position: absolute; left: 40px; bottom: 50px; font-size: 18px; }
</style>

<!--
이제 길이가 일정한 고리에서 열이 퍼지는 문제를 생각해 보겠습니다. 위 식처럼 x는 0에서 2π까지이고 양 끝이 이어져 있습니다. 이 그래프들은 저희가 직접 PINN을 학습해서 얻은 결과입니다. 열확산계수는 1, 관측 시각 T는 0.2로 정해 두고, 왼쪽의 첫 번째 온도 분포 a₁으로 PINN을 학습했습니다.

가운데는 실제 학습 손실 곡선이고, 오른쪽은 시각 T에서의 예측입니다. 점선 예측이 연하게 깔린 정확한 해와 거의 겹칩니다.

[click]
초기 온도만 두 번째 모양 a₂로 바꿔 볼게요. 첫 모델에 새 초기조건을 어디로 넣으면 될까요?

아래 적은 것처럼 이 신경망의 입력은 t와 x 두 개뿐입니다. 처음 온도 분포 a₁은 모델을 훈련할 때 손실함수에 들어가서 이미 가중치 θ₁에 반영돼 있습니다. a₂를 넣을 입력이 없으니 오른쪽은 물음표입니다.

[click]
그래서 이 구성에서는 보통 다시 학습해야 합니다. a₂에 대해 새 가중치 θ₂를 처음부터 다시 학습해야 비로소 예측이 나옵니다. 그렇다면 처음부터 **초기 온도 분포 전체를 입력으로 받는 모델**을 만들면 어떨까요?
-->
