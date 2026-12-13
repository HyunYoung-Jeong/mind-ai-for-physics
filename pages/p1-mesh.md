---
section: Part 1 · Towards Faster Simulation
clicks: 3
---

# MeshGraphNets

<p class="subtitle">From Mesh to Graph</p>

<div class="mg">
  <div class="mg-l"><MeshMessage :state="['zoom', 'node', 'edge', 'edge'][$clicks]" :label="$clicks >= 1 ? 'cylinder' : ''" :flow="$clicks >= 1" :width="540" /></div>
  <div class="mg-r">
    <template v-if="$clicks === 0">
      <div class="lh">Spatial Relationships</div>
      <Tex display e="\frac{\Delta T}{\Delta s}=\frac{T_j-T_i}{\lVert\mathbf x_j-\mathbf x_i\rVert}" />
      <div class="nt">Same temperature difference (10 K), different distance → different gradient.</div>
    </template>
    <template v-else-if="$clicks <= 2">
      <div class="lh">Graph Representation</div>
      <Tex display e="G=(\htmlClass{tc-focus}{V},\htmlClass{tc-physics}{E})" />
      <div class="blk" :class="{ dim: $clicks === 2 }">
        <div class="bh c-focus">Nodes — Physical states</div>
        <Tex display e="\htmlClass{tc-focus}{\mathbf v_i}=[\mathbf q_i,\mathbf n_i]" />
        <div class="nt"><Tex e="\mathbf q_i" /> — Physical quantities<br><Tex e="\mathbf n_i" /> — Node type</div>
      </div>
      <div class="blk fade" :class="{ off: $clicks < 2 }">
        <div class="bh c-physics">Edges — Geometric relationships</div>
        <Tex display e="\htmlClass{tc-physics}{\mathbf e_{ij}}=\left[\mathbf x_i-\mathbf x_j,\;\lVert\mathbf x_i-\mathbf x_j\rVert\right]" />
        <div class="nt">Relative position and distance</div>
      </div>
    </template>
    <template v-else>
      <div class="lh">CylinderFlow</div>
      <table class="ptab mg-tab">
        <tbody>
          <tr><td>Node features</td><td>Momentum, node type</td></tr>
          <tr><td>Edge features</td><td>Relative position, distance</td></tr>
          <tr><td>Node types</td><td>Fluid, wall, inlet, outlet</td></tr>
        </tbody>
      </table>
    </template>
  </div>
</div>

<Src badge="schematic">Pfaff et al., ICLR 2021 (arXiv 2010.03409), §§3–4 · fixed mesh coordinates x<sub>i</sub> · the temperature gradient example motivates edge features</Src>

<style>
.mg { display: grid; grid-template-columns: 560px 1fr; gap: 16px; align-items: center; margin-top: 18px; }
.mg-r { display: flex; flex-direction: column; gap: 2px; }
.mg-r .katex-display { margin: 4px 0; }
.mg .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.mg .nt { font-size: 14.5px; color: var(--fg-muted); line-height: 1.45; }
.mg .blk { transition: opacity var(--t-fast); margin-top: 4px; }
.mg .blk.dim { opacity: 0.45; }
.mg .bh { font-size: 15px; font-weight: 700; }
.mg-tab { font-size: 16px; margin-top: 6px; }
.mg-tab td:first-child { color: var(--navy); font-weight: 600; width: 130px; }
</style>

---
section: Part 1 · Towards Faster Simulation
clicks: 6
---

# MeshGraphNets

<p class="subtitle">Message Passing</p>

<div class="mp">
  <div class="mp-l">
    <div class="tn">Physical time <Tex e="t_n" /></div>
    <MeshMessage :state="['select', 'msg1', 'msgall', 'agg', 'hop1', 'hop2', 'hop3'][$clicks]" label="cylinder" :width="570" />
  </div>
  <div class="mp-r">
    <template v-if="$clicks === 0">
      <div class="lh">Node Selection</div>
      <Tex display e="\mathcal N(\htmlClass{tc-focus}{i})=\{j\mid(j,\htmlClass{tc-focus}{i})\in E\}" />
    </template>
    <template v-else-if="$clicks <= 2">
      <div class="lh">Edge Update</div>
      <Tex display e="\boxed{\htmlClass{tc-learned}{\mathbf e'_{ij}}=f^E_\theta\left(\mathbf e_{ij},\htmlClass{tc-focus}{\mathbf v_i},\mathbf v_j\right)}" />
      <div class="ph">Compute messages from neighboring nodes and edge features.</div>
    </template>
    <template v-else-if="$clicks === 3">
      <div class="lh">Aggregation &amp; Node Update</div>
      <Tex display e="\mathbf m_i=\sum_{j\in\mathcal N(i)}\htmlClass{tc-learned}{\mathbf e'_{ij}}" />
      <Tex display e="\boxed{\htmlClass{tc-focus}{\mathbf v'_i}=f^V_\theta\left(\mathbf v_i,\mathbf m_i\right)}" />
      <div class="ph">Aggregate incoming messages and update node features.</div>
    </template>
    <template v-else>
      <div class="lh">Multiple Message Passing Steps</div>
      <div class="hops">
        <span v-for="h in 3" :key="h" :class="{ on: $clicks - 3 === h, past: $clicks - 3 > h }">{{ h }}-hop</span>
      </div>
      <div v-if="$clicks === 6" class="key mp-key"><Tex e="L" /> message-passing rounds within a single physical time step.</div>
    </template>
  </div>
</div>

<Src badge="schematic">Pfaff et al., ICLR 2021 (arXiv 2010.03409), Eq. (1), fixed-mesh path only · f<sup>E</sup><sub>θ</sub>, f<sup>V</sup><sub>θ</sub> are learned MLPs; v<sub>i</sub>, e<sub>ij</sub> are encoded features · in practice every node and edge is updated · three rounds shown as an example</Src>

<style>
.mp { display: grid; grid-template-columns: 590px 1fr; gap: 10px; align-items: center; margin-top: 6px; }
.mp-l { display: flex; flex-direction: column; gap: 4px; }
.tn { font-size: 15px; font-weight: 700; color: var(--navy); border: 1.5px solid var(--key-line); border-radius: 4px; padding: 1px 10px; align-self: flex-start; }
.mp-r { display: flex; flex-direction: column; gap: 4px; font-size: 0.95em; }
.mp-r .katex-display { margin: 4px 0; }
.mp .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.mp .ph { font-size: 14px; color: var(--fg-muted); font-style: italic; }
.hops { display: flex; flex-direction: column; gap: 8px; font-size: 20px; font-weight: 700; margin: 10px 0; }
.hops span { color: var(--rule); transition: color var(--t-fast); }
.hops span.past { color: color-mix(in srgb, var(--c-learned) 45%, white); }
.hops span.on { color: var(--c-learned); }
.mp-key { font-size: 16px; }
</style>

---
section: Part 1 · Towards Faster Simulation
clicks: 5
---

# MeshGraphNets

<p class="subtitle">Encode, Process and Decode</p>

<div class="ep">
  <div class="ep-fig">
    <FigFocus src="/figures/part-i/meshgraphnets_fig1.png" alt="Pfaff et al. Fig. 1: SphereDynamic, encoder, processor, decoder, update and iterative rollout" :aspect="1620/816"
      :boxes="[
        { x: 1, y: 49.5, w: 19.5, h: 46.5, at: 1 }, { x: 66.5, y: 59.5, w: 27, h: 11.5, at: 1 },
        { x: 23, y: 49.5, w: 19.5, h: 46.5, at: 2 },
        { x: 45, y: 49.5, w: 19.5, h: 46.5, at: 3 }, { x: 66.5, y: 88, w: 28, h: 7, at: 3 },
        { x: 35.5, y: 14, w: 11, h: 15, at: 4 }, { x: 50.5, y: 2, w: 19.5, h: 39.5, at: 4 },
        { x: 0.5, y: 0.5, w: 99, h: 41.5, at: 5 },
      ]" />
  </div>
  <div class="ep-r">
    <template v-if="$clicks === 1">
      <div class="lh">Encoder</div>
      <Tex display e="M^t\xrightarrow{\mathrm{Encoder}}G^{(0)}" />
      <table class="ptab ep-tab"><tbody>
        <tr><td class="c-prior">Mesh-space edges</td><td>Connectivity in the mesh</td></tr>
        <tr><td class="c-error">World-space edges</td><td>Spatial proximity and potential contact</td></tr>
      </tbody></table>
    </template>
    <template v-else-if="$clicks === 2">
      <div class="lh">Processor</div>
      <Tex display e="G^{(0)}\longrightarrow G^{(1)}\longrightarrow\cdots\longrightarrow G^{(L)}" />
      <div class="ph">Message passing along both edge types, all at the same time t.</div>
    </template>
    <template v-else-if="$clicks === 3">
      <div class="lh">Decoder</div>
      <Tex display e="\mathbf a_i^t=\mathrm{Decoder}\!\left(\mathbf v_i^{(L)}\right)" />
      <div class="ph">Predict acceleration at each node.</div>
    </template>
    <template v-else-if="$clicks === 4">
      <div class="lh">State Update</div>
      <Tex display e="\mathbf x_i^{t+1}=2\mathbf x_i^t-\mathbf x_i^{t-1}+\Delta t^2\,\mathbf a_i^t" />
      <div class="ph">Physical time advances by one step.</div>
    </template>
    <template v-else-if="$clicks === 5">
      <div class="lh">Iterative Rollout</div>
      <Tex display e="M^t\longrightarrow M^{t+1}\longrightarrow M^{t+2}\longrightarrow\cdots" />
      <div class="ph">Train on one-step predictions.<br>Generate trajectories through iterative rollout.</div>
    </template>
  </div>
</div>

<Src badge="paper figure">Pfaff et al., ICLR 2021 (arXiv 2010.03409), Fig. 1 and §§3–4 · SphereDynamic · decoder output p<sub>i</sub> = acceleration a<sub>i</sub><sup>t</sup>; the paper's Δt = 1 written as a general time step</Src>

<style>
.ep { display: grid; grid-template-columns: 620px 1fr; gap: 18px; align-items: center; margin-top: 10px; }
.ep-r { display: flex; flex-direction: column; gap: 4px; font-size: 0.92em; }
.ep-r .katex-display { margin: 4px 0; }
.ep .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.ep .ph { font-size: 14px; color: var(--fg-muted); font-style: italic; line-height: 1.5; }
.ep-tab { font-size: 13.5px; }
.ep-tab td { padding: 4px 6px; }
.ep-tab td:first-child { font-weight: 700; width: 110px; }
</style>

---
section: Part 1 · Towards Faster Simulation
clicks: 3
---

# MeshGraphNets

<p class="subtitle">CylinderFlow</p>

<div class="cf">
<div class="cf-vid">
  <ClickVideo src="/figures/part-i/cylinderflow.mp4" poster="/figures/part-i/cylinderflow_first.png" :play="$clicks >= 2" />
  <div class="vlab fade" :class="{ off: $clicks < 2 }">Velocity in the x-direction</div>
</div>

<div class="cf-b">
  <table v-if="$clicks === 0" class="ptab cf-tab">
    <thead><tr><th></th><th>CylinderFlow</th></tr></thead>
    <tbody>
      <tr><td>Mesh</td><td>Fixed triangular mesh</td></tr>
      <tr><td>Input</td><td>Momentum, node type</td></tr>
      <tr><td>Output</td><td>Momentum derivative, pressure</td></tr>
    </tbody>
  </table>
  <div v-else-if="$clicks === 1" class="cf-eq">
    <div>
      <Tex display e="\left(\dot{\mathbf w}_i^t,p_i\right)=\mathrm{Decoder}\!\left(\mathbf v_i^{(L)}\right)" />
      <Tex display e="\boxed{\mathbf w_i^{t+1}=\mathbf w_i^t+\Delta t\,\dot{\mathbf w}_i^t}" />
    </div>
    <div class="ph">Momentum derivative → Integration<br>Pressure → Direct prediction</div>
  </div>
  <div v-else-if="$clicks === 2" class="cf-eq">
    <Tex display e="\mathbf w^t\longrightarrow\mathbf w^{t+1}\longrightarrow\mathbf w^{t+2}\longrightarrow\cdots" />
  </div>
  <div v-else class="cf-perf">
    <table class="ptab cf-tab2">
      <thead><tr><th>Simulator</th><th class="r">Time per step</th></tr></thead>
      <tbody>
        <tr><td>COMSOL</td><td class="r">820 ms</td></tr>
        <tr><td>MeshGraphNets</td><td class="r"><b>168 ms</b></td></tr>
      </tbody>
    </table>
    <div class="sp"><Tex e="\boxed{4.9\times\ \mathrm{Speedup}}" /><div class="ph">CylinderFlow · Same 8-core CPU · Full step</div></div>
  </div>
</div>
</div>

<Src :badge="$clicks >= 3 ? [] : ['paper video']">Pfaff et al., ICLR 2021 (arXiv 2010.03409), §4, Appendix A.5.1 (t<sub>full</sub> incl. graph construction vs. t<sub>GT</sub>) · video: authors' site sites.google.com/view/meshgraphnets, CylinderFlow rollouts (top: ground truth, bottom: prediction)</Src>

<style>
.cf { display: grid; grid-template-columns: 520px 1fr; gap: 24px; align-items: center; margin-top: 14px; }
.cf-vid { width: 520px; }
.cf-vid video { width: 520px; height: 292px; display: block; border: 1px solid var(--rule); background: #fff; }
.vlab { font-size: 14px; font-weight: 700; color: var(--navy); text-align: center; margin-top: 4px; }
.cf-b { display: flex; justify-content: center; }
.cf-tab { width: 100%; font-size: 15px; }
.cf-tab td { padding: 5px 8px; } .cf-tab td:first-child { color: var(--navy); font-weight: 600; width: 70px; }
.cf-eq { display: flex; flex-direction: column; align-items: center; gap: 10px; font-size: 0.95em; }
.cf-eq .katex-display { margin: 2px 0; }
.ph { font-size: 14.5px; color: var(--fg-muted); font-style: italic; line-height: 1.5; }
.cf-perf { display: flex; flex-direction: column; align-items: center; gap: 22px; }
.cf-tab2 { width: 320px; font-size: 16px; } .cf-tab2 td { padding: 5px 10px; }
.sp { display: flex; flex-direction: column; align-items: center; font-size: 26px; color: var(--c-focus); gap: 4px; }
.sp .ph { font-size: 13px; }
</style>

---
section: Part 1 · Towards Faster Simulation
---

# Scientific Machine Learning

<p class="subtitle">Comparison of Methodologies</p>

<table class="ptab cm-tab">
  <thead><tr><th></th><th>PINN</th><th>FNO</th><th>MeshGraphNets</th></tr></thead>
  <tbody>
    <tr><td>Input</td><td>Coordinates</td><td>Input function</td><td>Mesh state</td></tr>
    <tr><td>Output</td><td>Solution value</td><td>Solution function</td><td>State derivatives and auxiliary fields</td></tr>
    <tr><td>Physics</td><td>PDE residual</td><td>Simulation data and operator structure</td><td>Mesh connectivity and geometry</td></tr>
    <tr><td>Learning target</td><td>Single solution</td><td>Solution operator</td><td>Dynamics on a mesh</td></tr>
    <tr><td>Prediction</td><td>Coordinate query</td><td>Operator evaluation</td><td>Iterative rollout</td></tr>
    <tr class="eqrow"><td></td><td><Tex e="\underbrace{u_\theta(t,x)}_{\mathrm{PINN}}" /></td><td><Tex e="\underbrace{\mathcal G_\theta(a)}_{\mathrm{FNO}}" /></td><td><Tex e="\underbrace{M^t\rightarrow M^{t+1}}_{\mathrm{MeshGraphNets}}" /></td></tr>
  </tbody>
</table>

<Src>Representative settings in this talk: PINN with fixed IC/BC, FNO from an input function to the solution at a fixed time, MeshGraphNets one step at a time</Src>

<style>
.cm-tab { font-size: 16.5px; margin-top: 10px; table-layout: fixed; }
.cm-tab th { font-size: 16px; }
.cm-tab td { padding: 7px 10px; }
.cm-tab td:first-child, .cm-tab th:first-child { width: 150px; color: var(--navy); font-weight: 600; }
.cm-tab tr.eqrow td { border-bottom: none; padding-top: 8px; font-size: 18px; text-align: center; }
</style>

---
section: Part 1 · Towards Faster Simulation
---

# NeurOLight

<p class="subtitle"><span class="w-sci">SciML</span> for <span class="w-dev">Devices</span></p>

<div class="nl-top">
  <FigFocus src="/figures/part-i/neurolight_fig2.jpg" alt="NeurOLight Fig. 2: device geometry, permittivity, frequency and source encoded and mapped to the recovered field" :aspect="2400/649" :step="0"
    :boxes="[{ x: 0.5, y: 22, w: 34.5, h: 77.5, at: 0 }, { x: 85.5, y: 25, w: 14, h: 51, at: 0 }]" />
</div>

<div class="nl-bot">
  <div class="io">
    <div>Device geometry + Wavelength + Light source</div>
    <div class="ar">↓</div>
    <div><b class="c-learned">Predicted electromagnetic field</b></div>
  </div>
  <div class="cmp">
    <div class="rw"><span class="rl c-learned">NeurOLight Prediction</span><img src="/figures/part-i/nl_pred.png" alt="NeurOLight predicted field"></div>
    <div class="rw"><span class="rl c-physics">Ground Truth</span><img src="/figures/part-i/nl_gt.png" alt="Ground-truth field from the numerical solver"></div>
  </div>
  <img class="cbar" src="/figures/part-i/nl_cbar.png" alt="shared color scale">
</div>

<Src badge="paper figure">Gu et al., NeurIPS 2022, Fig. 2 (p. 3) and Fig. 8 (p. 7), NeurOLight column: predicted vs. numerical (FDFD) magnetic field, same device and color scale</Src>

<style>
.w-sci { color: var(--c-learned); font-weight: 700; } .w-dev { color: var(--blue); font-weight: 700; }
.nl-top { width: 660px; margin: 2px auto 0; }
.nl-bot { display: grid; grid-template-columns: 220px 1fr 32px; gap: 14px; align-items: center; margin-top: 8px; }
.io { font-size: 15px; text-align: center; line-height: 1.4; }
.io .ar { font-size: 22px; color: var(--fg-muted); }
.cmp { display: flex; flex-direction: column; gap: 6px; }
.rw { display: grid; grid-template-columns: 140px 1fr; align-items: center; gap: 8px; }
.rw .rl { font-size: 14px; font-weight: 700; text-align: right; }
.rw img { width: 390px; display: block; }
.cbar { height: 86px; }
</style>

---
section: Part 1 · Towards Faster Simulation
---

# Optical Neural Engine (ONE)

<p class="subtitle"><span class="w-dev">Devices</span> for <span class="w-sci">SciML</span></p>

<div class="one">
  <div class="col">
    <div class="figlbl">Architecture</div>
    <FigFocus src="/figures/part-i/one_fig1a_engine.png" alt="ONE Fig. 1a: real-space and Fourier-space processing paths" :aspect="938/560" :step="0"
      :boxes="[{ x: 23, y: 20.5, w: 18.8, h: 22.5, at: 0 }, { x: 42, y: 20.5, w: 17.8, h: 22.5, at: 0 }]" />
  </div>
  <div class="col">
    <div class="figlbl">Experimental Setup</div>
    <div class="exp"><img src="/figures/part-i/one_fig5a.png" alt="ONE Fig. 5a: optical setup photo and schematic"></div>
    <div class="figcap">Verifies one diffractive kernel of the Fourier path</div>
  </div>
</div>

<div class="key one-key">Computing neural operators with light.</div>

<Src badge="paper figure">Tang et al., Nature Communications 2025, Fig. 1a and Fig. 5a · the photo shows the setup that verified one diffractive-network kernel, not the full ONE</Src>

<style>
.w-sci { color: var(--c-learned); font-weight: 700; } .w-dev { color: var(--blue); font-weight: 700; }
.one { display: grid; grid-template-columns: 45% 55%; gap: 20px; align-items: start; margin-top: 18px; }
.one .col { display: flex; flex-direction: column; gap: 6px; }
.exp { border: 2.5px solid var(--c-focus); border-radius: 4px; padding: 3px; }
.exp img { width: 100%; display: block; }
.one-key { position: absolute; left: 40px; bottom: 42px; font-size: 22px; }
</style>

---
section: Part 1 · Towards Faster Simulation
---

# NVIDIA PhysicsNeMo

<p class="subtitle">An Open-Source Framework for Physics AI</p>

<div class="key pn-def">An open-source PyTorch framework for developing and deploying physics AI models.</div>

<div class="pn3">
  <div class="col"><div class="figlbl">PINN</div><img src="/figures/part-i/nemo_ldc_u.png" alt="PINN prediction of lid-driven cavity flow (u velocity)"><div class="figcap">Lid-Driven Cavity</div></div>
  <div class="col"><div class="figlbl">FNO</div><img src="/figures/part-i/nemo_darcy_fno_pred.png" alt="FNO predicted pressure for Darcy flow"><div class="figcap">Darcy Flow</div></div>
  <div class="col"><div class="figlbl">MeshGraphNet</div><div class="mgw"><img src="/figures/part-i/cylinderflow_pred.png" alt="MeshGraphNets prediction of vortex shedding behind a cylinder"></div><div class="figcap">Vortex Shedding</div></div>
</div>

<Src>github.com/NVIDIA/physicsnemo · docs.nvidia.com/physicsnemo examples (LDC PINN, Darcy FNO, Vortex Shedding MGN) · images: PhysicsNeMo user guide (PINN, FNO); MeshGraphNet frame from Pfaff et al.'s CylinderFlow rollout (original authors' result)</Src>

<style>
.pn-def { font-size: 19px; margin: 16px 0 26px; }
.pn3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; align-items: start; }
.pn3 .col { display: flex; flex-direction: column; align-items: center; gap: 6px; }
.pn3 img { height: 230px; max-width: 100%; object-fit: contain; }
.pn3 .mgw { height: 230px; display: flex; align-items: center; }
.pn3 .mgw img { height: auto; width: 100%; }
.pn3 .figcap { font-size: 16px; color: var(--fg); font-weight: 600; }
</style>

---
section: Part 1 · Towards Faster Simulation
---

# Samsung × NVIDIA

<p class="subtitle">NVIDIA AI Day Seoul 2026</p>

<div class="ss-fig">
  <FigFocus src="/figures/part-i/samsung_cards.png" alt="Samsung End-to-End SciML Pipeline: five stages" :aspect="1622/586" :step="0"
    :boxes="[{ x: 0.3, y: 0.5, w: 19, h: 99, at: 0 }, { x: 40.5, y: 0.5, w: 39.2, h: 99, at: 0 }, { x: 80.4, y: 0.5, w: 19.3, h: 99, at: 0 }]" />
  <div class="ss-flow"><b>Synthetic Layouts</b> → <b>AI Homogenization with PhysicsNeMo</b> → <b>Large-scale Simulation</b></div>
</div>

<div class="ss-perf">
  <div class="c"><div class="t">≈ 18 hours</div><div class="s">≈ 1 billion fine voxels</div><div class="s">32-core CPU</div><div class="h">Fine-grid Simulation</div></div>
  <div class="arr">→</div>
  <div class="c ai"><div class="t">41 seconds</div><div class="s">≈ 1 million coarse cells</div><div class="s">1 NVIDIA Hopper GPU</div><div class="h">AI-Homogenized Simulation</div></div>
  <div class="acc"><b>99.17%</b> accuracy in effective vertical thermal conductivity</div>
</div>

<Src>Samsung Semiconductor tech blog, NVIDIA AI Day Seoul 2026 joint session · ≈1,600× from coarser grid and GPU acceleration combined</Src>

<style>
.ss-fig { width: 700px; margin: 0 auto; }
.ss-flow { text-align: center; font-size: 15px; margin-top: 4px; color: var(--fg); }
.ss-flow b { color: var(--c-focus); }
.ss-perf { display: grid; grid-template-columns: 1fr 50px 1fr 250px; align-items: center; gap: 10px; margin-top: 6px; }
.ss-perf .c { text-align: center; }
.ss-perf .t { font-size: 28px; font-weight: 800; color: var(--navy); line-height: 1.1; }
.ss-perf .ai .t { color: var(--c-focus); }
.ss-perf .s { font-size: 13.5px; color: var(--fg-muted); }
.ss-perf .h { font-size: 13px; font-weight: 700; color: var(--blue); margin-top: 2px; }
.ss-perf .arr { font-size: 28px; color: var(--fg-muted); text-align: center; }
.ss-perf .acc { font-size: 15px; border-left: 4px solid var(--blue); padding-left: 12px; }
.ss-perf .acc b { font-size: 22px; color: var(--navy); }
</style>
