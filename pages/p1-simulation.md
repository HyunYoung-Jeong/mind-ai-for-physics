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

<Src badge="illustration">Incompressible Navier–Stokes (momentum) · Maxwell–Ampère law · heat equation</Src>

<style>
.laws { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 34px; }
.laws .col { display: flex; flex-direction: column; align-items: center; gap: 14px; }
.laws .nm { font-size: 21px; font-weight: 700; color: var(--navy); }
.laws .katex-display { margin: 8px 0 0; font-size: 1.12em; min-height: 58px; display: flex; align-items: center; }
</style>

---
section: Part 1 · Towards Faster Simulation
---

# Computational Fluid Dynamics

<p class="subtitle">My Experience with CFD</p>

<div class="cfd-ph">Presenter's CFD work · figures to be added</div>

<style>
.cfd-ph { margin: 24px auto 0; height: 360px; border: 2px dashed var(--key-line); border-radius: 6px; display: flex; align-items: center; justify-content: center; font-size: 18px; color: var(--fg-muted); }
</style>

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

<Src badge="schematic">FDM: explicit scheme for the heat equation u<sub>t</sub> = αu<sub>xx</sub> · FEM: plate with a hole; shaded = support of the linear basis function φ<sub>j</sub></Src>

<style>
.nm2 { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; }
.nm2 .half { display: flex; flex-direction: column; align-items: center; }
.nm2 .hd { font-size: 17px; font-weight: 700; color: var(--blue); margin-bottom: 4px; }
.nm2 .fem { height: 210px; display: flex; align-items: center; }
.nm2 .eqs { font-size: 0.86em; display: flex; flex-direction: column; align-items: center; }
.nm2 .eqs .katex-display { margin: 3px 0; }
.nm2 .note { font-size: 13px; color: var(--fg-muted); }
</style>

---
section: Part 1 · Towards Faster Simulation
clicks: 1
---

# Computational Cost

<p class="subtitle">What Happens When We Halve the Grid Spacing?</p>

<div class="cc-tag">Explicit diffusion · Uniform grid · Fixed domain and time interval</div>

<div class="eqc cc-eq">

$$
\Delta t\leq\underbrace{\frac{\Delta x^2}{2d\alpha}}_{\Delta t_{\max}}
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

<Src>Stability limit of the explicit (FTCS) scheme in d dimensions; both resolutions run at their stability limit; equal cost per grid point per step</Src>

<style>
.cc-tag { display: inline-block; font-size: 14px; color: var(--fg-muted); border: 1px solid var(--rule); border-radius: 3px; padding: 2px 10px; margin-top: 6px; }
.cc-eq { font-size: 1.15em; margin: 14px 0 22px; }
.cc-tab { width: 640px; margin: 0 auto; font-size: 20px; }
.cc-tab td { padding: 12px 14px; }
</style>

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

<Src>Raissi et al., arXiv 1711.10561 (PINN) · Pfaff et al., arXiv 2010.03409 (MeshGraphNets) · Li et al., arXiv 2010.08895 (FNO)</Src>

<style>
.sci-def { font-size: 19px; margin: 18px 0 26px; font-weight: 600; }
.sci-tab { font-size: 18px; }
.sci-tab td { padding: 13px 12px; }
.sci-tab td:first-child { color: var(--navy); width: 190px; }
</style>
