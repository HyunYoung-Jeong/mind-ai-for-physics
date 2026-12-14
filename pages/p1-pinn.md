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

<style>
.quotes { display: flex; flex-direction: column; gap: 26px; margin-top: 30px; }
.quotes blockquote { margin: 0; border-left: 4px solid var(--key-line); padding: 6px 0 6px 22px; font-size: 22px; line-height: 1.5; color: var(--fg); background: none; font-style: normal; }
.qh { color: var(--c-focus); font-weight: 700; }
.qsrc { position: absolute; left: 62px; bottom: 54px; font-size: 15px; color: var(--fg-muted); }
</style>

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

<Src>Raissi, Perdikaris &amp; Karniadakis, arXiv 1711.10561 (Part I), §2</Src>

<style>
.ps-eq { font-size: 1.45em; margin: 22px 0 10px; }
.ps-defs { display: flex; justify-content: center; gap: 40px; font-size: 18px; margin-bottom: 34px; }
.ps-tab { font-size: 18px; }
.ps-tab td { padding: 12px; }
.ps-tab td:first-child { width: 280px; color: var(--navy); font-weight: 600; }
</style>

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

<Src>Raissi et al., arXiv 1711.10561 (Part I), §2.1 · arXiv 1711.10566 (Part II), Eqs. (3)–(4)</Src>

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

<Src>Raissi, Perdikaris &amp; Karniadakis, arXiv 1711.10561 (Part I), §§2–2.1, pp. 4–5</Src>

<style>
.nn-map { font-size: 1.3em; margin: 30px 0 30px; }
.res-box { min-height: 220px; border-top: 1px dashed var(--rule); padding-top: 24px; }
.res-box .eqc { font-size: 1.45em; }
.step-lbl { font-size: 14px; font-weight: 700; color: var(--blue); text-align: center; text-transform: uppercase; letter-spacing: .03em; }
.ad { font-size: 14px; text-align: center; color: var(--c-focus); font-weight: 600; }
</style>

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

<Src :badge="$clicks >= 4 ? 'paper figure' : 'schematic points'">Raissi et al., arXiv 1711.10561 (Part I), Fig. 1 (top), p. 7 · interior points drawn schematically</Src>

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

<Src badge="paper figure">Raissi, Perdikaris &amp; Karniadakis, arXiv 1711.10561 (Part I), Fig. 1 (p. 8) and Fig. 2 (p. 12)</Src>

<style>
.rs { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; align-items: start; }
.rs .col { display: flex; flex-direction: column; gap: 6px; align-items: center; }
.rs .paper-fig { width: 400px; height: 300px; display: flex; align-items: flex-start; }
.rs .paper-fig img { width: 100%; height: 100%; object-fit: contain; object-position: top; }
.rs .err { font-size: 17px; }
</style>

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

<Src badge="paper figure">Krishnapriyan et al., NeurIPS 2021 (arXiv 2109.01050), Fig. 1(b–c) (p. 5) and Fig. 3(a, b, d) (p. 7) · periodic BC</Src>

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

<Src badge="paper figure">Wang, Wang &amp; Perdikaris, CMAME 2021 (arXiv 2012.10047), §2, Eq. (2.6); Fig. 1 left and middle panels (p. 4) · plain PINN</Src>

<style>
.sb-eq { display: flex; justify-content: center; align-items: flex-start; gap: 40px; font-size: 19px; margin: 4px 0 6px; }
.sb-eq :deep(.lo) { color: #1971c2; } .sb-eq :deep(.hi) { color: #b8860b; }
.sb-eq :deep(.katex) { white-space: nowrap; } .sb-eq .eqlab { flex-wrap: nowrap; white-space: nowrap; }
.sb-row { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; }
.sb-row .col { display: flex; flex-direction: column; align-items: center; }
.sb-row img { height: 248px; }
.sb-key { position: absolute; left: 40px; bottom: 40px; font-size: 18px; }
</style>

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

<Src :badge="['computed', 'trained here']">α = 1, T = 0.2 · one PINN per a<sub>k</sub>, MSE<sub>u</sub> + MSE<sub>f</sub>, 8k steps · rel. L² at T: 1.7·10⁻⁴, 6.9·10⁻⁴ vs. exact (faint) · experiments/pinn_heat.py</Src>

<style>
.si-eq { font-size: 1.1em; margin: 0 0 4px; }
.si-rows { display: flex; justify-content: center; }
.si-map { display: flex; justify-content: center; align-items: baseline; gap: 10px; font-size: 18px; margin-top: 10px; }
.si-map .muted { font-size: 15px; }
.si-key { position: absolute; left: 40px; bottom: 50px; font-size: 18px; }
</style>
