---
layout: part
---

<div class="pt-title"><span class="pt-no">Part 2.</span> Towards a Foundation Model</div>
<div class="pt-q">Can a single model predict the dynamics of different physical systems?</div>
<div class="pt-flow"><span>Learning Dynamics</span><span class="ar">→</span><span>Physics Foundation Models</span><span class="ar">→</span><span>Walrus</span></div>

---
section: Part 2 · Towards a Foundation Model
clicks: 3
---

# ResNet

<p class="subtitle">Residual Learning</p>

<div class="rn">
  <div class="rn-l">
    <BlockDiagram kind="res" :width="330"
      :hl="[['res'], ['id', 'sum'], ['sum', 'relu'], ['res', 'id', 'sum']][$clicks]" :simplified="$clicks >= 3" />
  </div>
  <div class="rn-r">
    <template v-if="$clicks === 0">
      <div class="lh">Residual Function</div>
      <Tex display e="\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" />
      <div class="ph">Learn a residual function.</div>
    </template>
    <template v-else-if="$clicks <= 2">
      <div class="lh">Identity Shortcut</div>
      <Tex display e="y=\htmlClass{tc-field}{h_k}+\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" />
      <div class="fade" :class="{ off: $clicks < 2 }"><Tex display e="h_{k+1}=\htmlClass{tc-focus}{\mathrm{ReLU}}(y)" /></div>
    </template>
    <template v-else>
      <div class="lh">Simplified Residual Update</div>
      <Tex display e="\boxed{h_{k+1}=\htmlClass{tc-field}{h_k}+\htmlClass{tc-learned}{F_{\theta_k}(h_k)}}" />
      <div class="eqlab"><span><Tex e="\htmlClass{tc-field}{h_k}" /> Current state</span><span class="sep">·</span><span><Tex e="\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" /> Learned increment</span></div>
    </template>
  </div>
</div>

<Src badge="schematic">He et al., CVPR 2016 (arXiv 1512.03385), Fig. 2, residual building block redrawn · the original block applies ReLU after the addition; it is omitted from the simplified update</Src>

<style>
.rn { display: grid; grid-template-columns: 370px 1fr; gap: 20px; align-items: center; margin-top: 16px; }
.rn-l { display: flex; justify-content: center; }
.rn-r { display: flex; flex-direction: column; gap: 6px; font-size: 1.25em; min-height: 220px; justify-content: center; }
.rn-r .katex-display { margin: 6px 0; }
.rn .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.rn .ph { font-size: 16px; color: var(--fg-muted); font-style: italic; }
.rn .eqlab { font-size: 15px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 3
---

# ResNet and Euler Integration

<p class="subtitle">Discrete State Updates</p>

<div class="eu">
  <template v-if="$clicks <= 1">
    <div class="eu-top"><span class="tg">ResNet (simplified)</span><Tex e="h_{k+1}=\htmlClass{tc-field}{h_k}+\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" /></div>
    <div class="lh">Ordinary Differential Equation</div>
    <Tex display e="\frac{du}{dt}=f(u,t)" />
    <div class="fade" :class="{ off: $clicks < 1 }">
      <div class="lh">Explicit Euler Method</div>
      <Tex display e="\frac{u_{n+1}-u_n}{\Delta t}\approx f(u_n,t_n)" />
      <Tex display e="u_{n+1}=u_n+\Delta t\,f(u_n,t_n)" />
    </div>
  </template>
  <template v-else>
    <div class="lh">{{ $clicks === 2 ? 'Comparison with ResNet' : 'Increment vs. Rate' }}</div>
    <div class="cmp" :class="{ rhs: $clicks === 3 }">
      <span class="nm">ResNet (simplified)</span>
      <span class="lhs"><Tex e="h_{k+1}=" /></span>
      <span class="st"><Tex e="\htmlClass{tc-field}{h_k}" /></span>
      <span class="pls"><Tex e="+" /></span>
      <span class="inc"><Tex e="\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" /></span>
      <span></span><span></span><span class="lb st">Current state</span><span></span><span class="lb inc">Learned increment</span>
      <span class="nm">Explicit Euler</span>
      <span class="lhs"><Tex e="u_{n+1}=" /></span>
      <span class="st"><Tex e="\htmlClass{tc-field}{u_n}" /></span>
      <span class="pls"><Tex e="+" /></span>
      <span class="inc"><Tex e="\htmlClass{tc-learned}{\Delta t\,f(u_n,t_n)}" /></span>
      <span></span><span></span><span class="lb st">Current state</span><span></span><span class="lb inc">Estimated increment</span>
    </div>
    <div class="fade ir" :class="{ off: $clicks < 3 }">
      <Tex display e="\htmlClass{tc-learned}{F_{\theta_k}(h_k)}\quad\longleftrightarrow\quad\htmlClass{tc-focus}{\Delta t}\,f(u_n,t_n)" />
      <div class="eqlab"><span><Tex e="\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" /> Increment</span><span class="sep">·</span><span><Tex e="\htmlClass{tc-focus}{\Delta t}" /> Step size</span><span class="sep">·</span><span><Tex e="f(u_n,t_n)" /> Rate of change</span></div>
    </div>
  </template>
</div>

<Src :badge="[]">Chen et al., NeurIPS 2018 (arXiv 1806.07366), Eq. (1) · k = layer index, n = time-step index; ResNet may use a different θ<sub>k</sub> in every layer</Src>

<style>
.eu { display: flex; flex-direction: column; align-items: center; margin-top: 8px; font-size: 1.2em; }
.eu .katex-display { margin: 4px 0; }
.eu .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; margin-top: 10px; text-align: center; }
.eu-top { display: flex; align-items: baseline; gap: 16px; border: 1.5px solid var(--key-line); border-radius: 4px; padding: 4px 16px; font-size: 1.05em; }
.eu .tg, .cmp .nm { font-size: 14px; font-weight: 700; color: var(--navy); }
.cmp { display: grid; grid-template-columns: 170px auto auto auto auto; column-gap: 10px; row-gap: 0; align-items: baseline; margin-top: 18px; font-size: 1.2em; }
.cmp .lhs { text-align: right; } .cmp .st, .cmp .inc { text-align: center; }
.cmp .lb { font-size: 13.5px; color: var(--fg-muted); margin-bottom: 22px; }
.cmp > span { transition: opacity var(--t-fast); }
.cmp.rhs .lhs, .cmp.rhs .st, .cmp.rhs .pls { opacity: 0.22; }
.ir { margin-top: 14px; font-size: 1.05em; }
.ir .eqlab { font-size: 14.5px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 6
---

# Neural ODE

<p class="subtitle">Continuous-Depth Networks</p>

<div class="no">
  <template v-if="$clicks <= 2">
    <div class="lh">From Discrete to Continuous</div>
    <div :class="{ dimmed: $clicks >= 1 }"><Tex display e="h_{k+1}=h_k+F_{\theta_k}(h_k)" /></div>
    <div class="fade" :class="{ off: $clicks < 1, dimmed: $clicks >= 2 }">
      <Tex display e="h_{k+1}=h_k+\htmlClass{tc-focus}{\Delta t}\,f_{\htmlClass{tc-learned}{\theta}}(h_k,t_k)\qquad\Longleftrightarrow\qquad\frac{h_{k+1}-h_k}{\Delta t}=f_\theta(h_k,t_k)" />
      <div class="eqlab"><span><Tex e="\htmlClass{tc-focus}{\Delta t}" /> Step size</span><span class="sep">·</span><span><Tex e="\htmlClass{tc-learned}{\theta}" /> Shared across steps</span></div>
    </div>
    <div class="fade" :class="{ off: $clicks < 2 }"><Tex display e="\boxed{\frac{dh(t)}{dt}=f_\theta(h(t),t)}" /></div>
  </template>
  <template v-else>
    <div class="lh">{{ $clicks === 3 ? 'Continuous Dynamics' : 'ODE Solver' }}</div>
    <Tex display :e="`\\boxed{\\frac{dh(t)}{dt}=${$clicks === 4 ? '\\htmlClass{tc-focus}{f_\\theta}' : 'f_\\theta'}(h(t),t)}`" />
    <Tex display :e="`${$clicks === 6 ? '\\htmlClass{tc-focus}{h(t_1)}' : 'h(t_1)'}=h(t_0)+${$clicks === 5 ? '\\htmlClass{tc-focus}{\\int_{t_0}^{t_1}}' : '\\int_{t_0}^{t_1}'}${$clicks === 4 ? '\\htmlClass{tc-focus}{f_\\theta}' : 'f_\\theta'}(h(t),t)\\,dt`" />
    <div class="eqlab no-cap">
      <span v-if="$clicks === 4">Learned rate of change</span>
      <span v-else-if="$clicks === 5">Integrated numerically by an ODE solver</span>
      <span v-else-if="$clicks === 6">State at the target time</span>
      <span v-else>&nbsp;</span>
    </div>
    <div class="key no-key fade" :class="{ off: $clicks < 6 }">One neural network, evaluated repeatedly by an ODE solver.</div>
  </template>
</div>

<Src :badge="[]">Chen et al., NeurIPS 2018 (arXiv 1806.07366), Eqs. (1)–(2)</Src>

<style>
.no { display: flex; flex-direction: column; align-items: center; margin-top: 4px; font-size: 1.12em; }
.no .katex-display { margin: 1px 0; }
.no .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; margin-bottom: 4px; }
.no .dimmed { transition: opacity var(--t-fast); }
.no .eqlab { font-size: 14.5px; }
.no-cap { min-height: 24px; margin-top: 6px; color: var(--c-focus); font-weight: 600; }
.no-key { margin-top: 26px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 5
---

# Layer Depth and Physical Time

<p class="subtitle">The Meaning of a Single Step</p>

<div class="ld">
  <template v-if="$clicks <= 4">
    <table class="ptab ld-tab">
      <thead><tr><th></th><th>State update</th><th>Meaning of progression</th></tr></thead>
      <tbody>
        <tr class="fade" :class="{ hl: $clicks === 0 }"><td>ResNet</td><td><Tex e="h_{\htmlClass{tc-focus}{k}}\rightarrow h_{\htmlClass{tc-focus}{k+1}}" /></td><td>Layer depth</td></tr>
        <tr class="fade" :class="{ off: $clicks < 1, hl: $clicks === 1 }"><td>Neural ODE</td><td><Tex e="h(\htmlClass{tc-focus}{t_0})\rightarrow h(\htmlClass{tc-focus}{t_1})" /></td><td>Continuous depth or physical time</td></tr>
        <tr class="fade" :class="{ off: $clicks < 2, hl: $clicks === 2 }"><td>Physical simulation</td><td><Tex e="u(t_n)\rightarrow u(t_{n+1})" /></td><td>Physical time advances by <Tex e="\htmlClass{tc-focus}{\Delta t}" /></td></tr>
      </tbody>
    </table>
    <div class="ld-mg fade" :class="{ off: $clicks < 3 }">
      <div class="lh">MeshGraphNets</div>
      <Tex display e="G^{(0)}\rightarrow G^{(1)}\rightarrow\cdots\rightarrow G^{(L)}" />
      <div class="eqlab"><span>Message passing at physical time <Tex e="t_n" /></span></div>
      <div class="fade" :class="{ off: $clicks < 4 }">
        <Tex display e="M^{t_n}\longrightarrow M^{t_{n+1}}" />
        <div class="eqlab"><span>One physical time step</span></div>
      </div>
    </div>
  </template>
  <template v-else>
    <div class="ld-end">
      <Tex display e="h_{k+1}=h_k+\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" />
      <div class="qframe ld-q">Does learning a residual update mean learning a physical time derivative?</div>
    </div>
  </template>
</div>

<Src :badge="[]">Chen et al., NeurIPS 2018 (arXiv 1806.07366) · Pfaff et al., ICLR 2021 (arXiv 2010.03409), §§3–4 · the integration variable of a Neural ODE can be continuous depth or observation time, depending on the model</Src>

<style>
.ld { margin-top: 8px; }
.ld-tab { font-size: 17px; }
.ld-tab td { padding: 4px 10px; }
.ld-tab td:first-child { color: var(--navy); font-weight: 600; width: 190px; }
.ld-tab td:nth-child(2) { width: 230px; }
.ld-tab tr { transition: opacity var(--t-fast); }
.ld-mg { display: flex; flex-direction: column; align-items: center; margin-top: 6px; font-size: 1.1em; }
.ld-mg .katex-display { margin: 0; }
.ld .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.ld .eqlab { font-size: 14.5px; }
.ld-end { display: flex; flex-direction: column; align-items: center; gap: 24px; margin-top: 70px; font-size: 1.4em; }
.ld-q { font-size: 19px; padding: 10px 22px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 2
---

# Vector Field vs. Flow Map

<p class="subtitle">Instantaneous Rate and Future State</p>

<div class="vf">
  <div class="vf-l">
    <div class="vf-law"><Tex e="\frac{du}{dt}=-\gamma u,\qquad \gamma=(\ln 2)\,\mathrm{min}^{-1}" /></div>
    <CoolingCurve :width="510" :height="310" :x-max="3"
      :points="$clicks === 0 ? [{ t: 0, kind: 'now' }] : [{ t: 0, kind: 'now' }, { t: 1, kind: 'future' }]"
      :tangent-at="0" tangent-label="−13.9 K/min" :tangent-dim="$clicks >= 1"
      :drop="$clicks >= 1 ? { t0: 0, t1: 1, label: '−10 K' } : null"
      :drop-color="$clicks >= 2 ? 'var(--c-learned)' : 'var(--fg)'" />
  </div>
  <div class="vf-r">
    <template v-if="$clicks <= 1">
      <div class="blk">
        <div class="bh">Vector Field</div>
        <div class="ph">How fast is it cooling now?</div>
        <Tex display e="f(u)=-\gamma u" />
        <Tex display e="u_t \xrightarrow{\text{ODE solver using } f_\theta} \hat u_{t+\Delta t}" />
      </div>
      <div class="blk fade" :class="{ off: $clicks < 1 }">
        <div class="bh">Flow Map</div>
        <div class="ph">What will the temperature difference be in one minute?</div>
        <Tex display e="\Phi_{\Delta t}(u)=e^{-\gamma\Delta t}u" />
        <Tex display e="\hat u_{t+\Delta t}=\Phi_{\theta,\Delta t}(u_t)" />
      </div>
    </template>
    <template v-else>
      <div class="blk">
        <div class="bh">Residual Update</div>
        <Tex display e="\hat u_{t+\Delta t}=\htmlClass{tc-field}{u_t}+\htmlClass{tc-learned}{M_\theta(u_t)}" />
        <div class="eqlab"><span><Tex e="\htmlClass{tc-learned}{M_\theta(u_t)}" /> Finite-time increment</span></div>
        <Tex display e="\htmlClass{tc-learned}{M_\theta(u_t)}\approx\Phi_{\Delta t}(u_t)-\htmlClass{tc-field}{u_t}" />
      </div>
      <div class="key vf-key">A residual update does not necessarily represent a time derivative.</div>
    </template>
  </div>
</div>

<Src badge="illustration">Newton's law of cooling, u = T − T<sub>amb</sub>, u(t) = 20 K · 2<sup>−t / 1 min</sup> · slope at 20 K: −γ · 20 K = −13.9 K/min; change over 1 min: −10 K</Src>

<style>
.vf { display: grid; grid-template-columns: 525px 1fr; gap: 14px; align-items: start; margin-top: 2px; }
.vf-l { display: flex; flex-direction: column; align-items: center; gap: 2px; }
.vf-law { font-size: 1.1em; border: 1.5px solid var(--key-line); border-radius: 4px; padding: 2px 14px; }
.vf-r { display: flex; flex-direction: column; gap: 12px; padding-top: 4px; }
.vf .blk .katex-display { margin: 3px 0; }
.vf .bh { font-size: 17px; font-weight: 700; color: var(--navy); }
.vf .ph { font-size: 14.5px; color: var(--fg-muted); font-style: italic; }
.vf .eqlab { font-size: 14px; }
.vf-r .blk { font-size: 1.02em; }
.vf-key { font-size: 17px; margin-top: 14px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 2
---

# Autoregressive Rollout

<p class="subtitle">Using Predictions as Inputs</p>

<div class="ar-wrap"><DynRollout :step="$clicks" /></div>

<Src badge="illustration">Procedural cylinder wake (not simulation data), fixed view and colour range · cf. MeshGraphNets CylinderFlow, Pfaff et al., ICLR 2021 (arXiv 2010.03409) · frames chosen to show how the input window moves</Src>

<style>
.ar-wrap { margin-top: 40px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 2
---

# Generalization in SciML

<p class="subtitle">Different Levels of Generalization</p>

<table class="ptab gz">
  <thead><tr><th>Generalization axis</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td>Initial condition</td><td>New initial velocity field</td></tr>
    <tr><td>Parameter</td><td>Different Reynolds number</td></tr>
    <tr><td>Geometry</td><td>Different obstacle shape</td></tr>
    <tr><td>Resolution</td><td>Finer spatial grid</td></tr>
    <tr><td>Physical regime</td><td>Laminar → Turbulent flow</td></tr>
    <tr class="fade" :class="{ off: $clicks < 1, hl: $clicks === 1 }"><td>Cross-system</td><td><div class="gz-ex">Fluid dynamics <DynField kind="wake" :t="1.2" :w="64" :h="38" class="thumb" /> → Reaction–diffusion <DynField kind="rd" :w="64" :h="38" class="thumb" /></div></td></tr>
    <tr class="fade" :class="{ off: $clicks < 2, hl: $clicks === 2 }"><td>Sim-to-real</td><td>Numerical simulation → Physical experiment</td></tr>
  </tbody>
</table>

<div class="qframe gz-q fade" :class="{ off: $clicks < 2 }">Can a single model predict the dynamics of different physical systems?</div>

<Src :badge="$clicks >= 1 ? ['illustration'] : []">Evaluation axes can overlap (e.g. changing the Reynolds number can change the flow regime); row order does not indicate difficulty · thumbnails: procedural illustrations</Src>

<style>
.gz { font-size: 17px; margin-top: 4px; }
.gz td { padding: 5px 12px; height: 34px; }
.gz td:first-child { width: 260px; color: var(--navy); font-weight: 600; }
.gz tr { transition: opacity var(--t-fast); }
.gz tr td { transition: background var(--t-fast); }
.gz-ex { display: flex; align-items: center; gap: 8px; }
.gz-ex .thumb { border: 1px solid var(--rule); border-radius: 2px; }
.gz-q { margin: 16px auto 0; width: 640px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 2
---

# Physics Foundation Models

<p class="subtitle">One Model, Multiple Physical Systems</p>

<div class="fm" :class="{ merged: $clicks >= 1 }">
  <div class="fm-top fade" :class="{ off: $clicks < 1 }">Pretraining across multiple physical systems</div>
  <div v-for="(r, i) in [
      { name: 'Fluid Dynamics', kind: 'wake', m: 'Model A' },
      { name: 'Acoustic Waves', kind: 'wave', m: 'Model B' },
      { name: 'Reaction–Diffusion', kind: 'rd', m: 'Model C' },
      { name: 'Unseen System', kind: 'shear', m: '' }]" :key="r.name"
      class="fm-row fade" :class="{ off: i === 3 && $clicks < 2, unseen: i === 3 }" :style="{ gridRow: i + 2 }">
    <div class="fm-name">{{ r.name }}</div>
    <div class="fm-in"><DynField v-for="k in 3" :key="k" :kind="r.kind" :t="(k - 1) * 0.6" :w="92" :h="55" class="fobs" /></div>
    <div class="fm-ar">→</div>
    <div class="fm-m"><div class="fmb msep fade" :class="{ off: $clicks >= 1 || i === 3 }">{{ r.m }}</div></div>
    <div class="fm-ar">→</div>
    <div class="fm-out">
      <DynField v-if="i < 3" :kind="r.kind" :t="1.8" :w="92" :h="55" class="fpred" />
      <div v-else class="ask">?</div>
    </div>
  </div>
  <div class="fmb big fade" :class="{ off: $clicks < 1, tall: $clicks >= 2 }">Physics<br>Foundation<br>Model</div>
</div>

<div class="key fm-key fade" :class="{ off: $clicks < 2 }">Transfer knowledge across physical systems with less task-specific data and training.</div>

<Src badge="illustration">Procedural fields (cylinder wake, acoustic wavefront, reaction–diffusion pattern, shear layer), not simulation data · each row feeds a different physical system to the same model</Src>

<style>
.fm { position: relative; display: grid; grid-template-rows: 24px repeat(4, 66px); row-gap: 4px; margin-top: 2px; }
.fm-top { grid-row: 1; justify-self: center; margin-left: 300px; font-size: 14.5px; font-weight: 700; color: var(--c-learned); align-self: end; }
.fm-row { display: grid; grid-template-columns: 150px 300px 30px 150px 30px 100px; align-items: center; transition: opacity var(--t-fast); }
.fm-name { font-size: 15px; font-weight: 700; color: var(--navy); }
.fm-row.unseen .fm-name { color: var(--c-focus); }
.fm-in { display: flex; gap: 5px; }
.fm-in .fobs { border: 2px solid var(--c-field); border-radius: 2px; }
.fm-out .fpred { border: 2px dashed var(--c-learned); border-radius: 2px; }
.ask { width: 92px; height: 55px; border: 2px dashed var(--c-focus); border-radius: 2px; display: grid; place-items: center; font-size: 30px; font-weight: 700; color: var(--c-focus); }
.fm-ar { text-align: center; color: var(--fg-muted); font-size: 20px; }
.fm-m { display: flex; justify-content: center; }
.fmb { border: 2px solid var(--c-learned); background: #f9eef6; border-radius: 6px; color: var(--c-learned); font-weight: 700; font-size: 15px; text-align: center; }
.fmb.msep { width: 120px; padding: 14px 0; }
.fmb.big { position: absolute; left: 495px; width: 120px; top: 30px; height: 206px; display: grid; place-items: center; line-height: 1.25; font-size: 16px; transition: opacity var(--t-fast), height var(--t-slow) var(--ease); }
.fmb.big.tall { height: 276px; }
.fm-key { margin-top: 10px; font-size: 17px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 7
---

# Transfer Learning

<p class="subtitle">Pretraining, Zero-shot and Fine-tuning</p>

<div v-if="$clicks <= 2" class="tl">
  <div class="tl-q">What has the model seen during pretraining?</div>
  <table class="ptab tl-tab">
    <thead><tr><th>System</th><th>Evaluation setting</th></tr></thead>
    <tbody>
      <tr><td>Seen system</td><td>New initial conditions within a known system</td></tr>
      <tr :class="{ hl: $clicks === 0 }"><td>Held-out system</td><td>A physical system excluded from pretraining</td></tr>
    </tbody>
  </table>
  <div class="fade" :class="{ off: $clicks < 1 }">
    <div class="tl-q">How does the model adapt to a new task?</div>
    <table class="ptab tl-tab">
      <thead><tr><th>Adaptation</th><th>Model parameters</th><th>Target-task training</th></tr></thead>
      <tbody>
        <tr :class="{ hl: $clicks === 1 }"><td>Zero-shot</td><td><Tex e="\theta" /> frozen</td><td>None</td></tr>
        <tr :class="{ hl: $clicks === 2 }"><td>Fine-tuning</td><td><Tex e="\theta\rightarrow\htmlClass{tc-learned}{\theta'}" /></td><td>Required</td></tr>
      </tbody>
    </table>
    <div class="key tl-key fade" :class="{ off: $clicks < 2 }">Providing observation frames does not require updating model parameters.</div>
  </div>
</div>
<div v-else class="tw">
  <div class="tw-cols">
    <div v-for="c in [
        { kind: 'temp', name: 'Temperature', sym: 'T(x,y)', type: 'Scalar · 2D' },
        { kind: 'vel3d', name: 'Velocity', sym: '\\mathbf v(x,y,z)', type: 'Vector · 3D' },
        { kind: 'pres3d', name: 'Pressure', sym: 'p(x,y,z)', type: 'Scalar · 3D' }]" :key="c.name" class="tw-c">
      <div class="tw-fig"><DynField :kind="c.kind" :w="c.kind === 'temp' ? 200 : 205" :h="c.kind === 'temp' ? 130 : 145" :class="{ flat: c.kind === 'temp' }" /></div>
      <div class="tw-n">{{ c.name }}</div>
      <div class="tw-s"><Tex :e="c.sym" /></div>
      <div class="tw-t">{{ c.type }}</div>
    </div>
  </div>
  <div class="tw-lines">
    <div class="fade" :class="{ off: $clicks < 4 }">Different physical quantities</div>
    <div class="fade" :class="{ off: $clicks < 5 }">Different spatial dimensions</div>
    <div class="fade" :class="{ off: $clicks < 6 }">Different resolutions and time scales</div>
  </div>
  <div class="qframe tw-q fade" :class="{ off: $clicks < 7 }">How can a single model represent such different physical systems?</div>
</div>

<Src :badge="$clicks >= 3 ? ['illustration'] : []">Held-out systems can also be fine-tuned; held-out vs. seen and zero-shot vs. fine-tuning are independent evaluation conditions<template v-if="$clicks >= 3"> · fields: procedural illustrations of a 2D scalar, a 3D vector and a 3D scalar field (slice)</template></Src>

<style>
.tl { margin-top: 0; }
.tl-q { font-size: 17px; font-weight: 700; color: var(--navy); margin: 6px 0 2px; }
.tl-tab { font-size: 16px; }
.tl-tab td { padding: 5px 10px; }
.tl-tab td:first-child { width: 200px; color: var(--navy); font-weight: 600; }
.tl-key { font-size: 16px; margin-top: 12px; }
.tw-cols { display: flex; justify-content: center; gap: 46px; margin-top: 6px; }
.tw-c { display: flex; flex-direction: column; align-items: center; width: 220px; }
.tw-fig { height: 146px; display: flex; align-items: center; }
.tw-fig .flat { border: 1px solid var(--rule); }
.tw-n { font-size: 16px; font-weight: 700; color: var(--navy); margin-top: 4px; }
.tw-s { font-size: 18px; }
.tw-t { font-size: 14px; color: var(--fg-muted); }
.tw-lines { display: flex; flex-direction: column; align-items: center; gap: 2px; margin-top: 12px; font-size: 17px; font-weight: 600; color: var(--fg); }
.tw-q { margin: 12px auto 0; width: 600px; }
</style>
