---
section: Part 2 · Towards a Foundation Model
clicks: 3
---

# Walrus

<p class="subtitle">A Cross-Domain Physics Foundation Model</p>

<div class="wl-stats">1.3B Parameters<span class="wal-dot">·</span>19 Simulation Scenarios<span class="wal-dot">·</span>2D &amp; 3D</div>

<div class="wl-fig">
<FigFocus src="/figures/p2b/walrus-path.png" alt="McCabe et al. Fig. 1 (bottom): Walrus processing path from the input fields to the predicted field" :aspect="2019/600"
  :boxes="[
    { x: 2.7, y: 17.5, w: 19.3, h: 80, at: 0 }, { x: 87.2, y: 35.3, w: 11.9, h: 48.8, at: 0 },
    { x: 39.1, y: 29.2, w: 5.2, h: 52.2, at: [1, 2] }, { x: 62.6, y: 29.2, w: 5.3, h: 52.2, at: 2 },
    { x: 45.2, y: 18.7, w: 18.5, h: 74.7, at: 3, label: 'Spatiotemporal Transformer', below: true },
  ]" />
</div>

<div class="wl-eq">
  <template v-if="$clicks === 0">
    <div class="wl-t">Past physical fields → Next physical field</div>
    <Tex display e="\htmlClass{tc-field}{U_t=[u_{t-(k-1)\Delta t},\ldots,u_t]}\quad\longrightarrow\quad\htmlClass{tc-learned}{\hat u_{t+\Delta t}}" />
  </template>
  <div v-else-if="$clicks <= 2" class="wl-chain">
    <span>Physical Fields</span><span class="wal-ar">→</span><span :class="{ 'wal-on': $clicks >= 1 }">Patch Tokens</span><span class="wal-ar">→</span><span :class="{ 'wal-on': $clicks >= 2 }">Physical Fields</span>
  </div>
  <div v-else class="wl-chain">
    <span class="wal-on">Temporal Causal Attention</span><span class="wal-ar">→</span><span class="wal-on">Spatial Parallel Attention</span><span class="wal-ar">×</span><Tex e="L" />
  </div>
</div>

<Src badge="paper figure">McCabe et al., Walrus (arXiv 2511.15684v2), Fig. 1 (bottom) &amp; §3.1 · top detail panels omitted · input = consecutive frames of one system</Src>

<style>
.wl-stats { text-align: center; font-size: 19px; font-weight: 700; color: var(--navy); margin: -2px 0 6px; }
.wl-stats .wal-dot { margin: 0 16px; color: var(--fg-muted); font-weight: 400; }
.wl-fig { width: 860px; margin: 0 auto; }
.wl-eq { min-height: 84px; margin-top: 6px; display: flex; flex-direction: column; align-items: center; justify-content: center; font-size: 1.1em; }
.wl-eq :deep(.katex-display) { margin: 4px 0; }
.wl-t { font-size: 17px; font-weight: 600; color: var(--fg-muted); }
.wl-chain { display: flex; align-items: center; gap: 14px; font-size: 20px; font-weight: 700; color: var(--fg-muted); }
.wl-chain .wal-ar { font-weight: 400; }
.wl-chain .wal-on { color: var(--c-focus); }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 3
---

# Spatiotemporal Attention

<p class="subtitle">Attention Across Time and Space</p>

<div class="sa-fig"><WalAttention :mode="['time', 'space', 'time3', 'space3'][$clicks]" /></div>

<div class="sa-txt">
  <div v-if="$clicks === 0" class="sa-q"><b>Same location, different times</b><span>How has this location changed over time?</span></div>
  <div v-else-if="$clicks === 1" class="sa-q"><b>Same time, different locations</b><span>What is happening elsewhere in the field?</span></div>
  <div v-else class="sa-eq" :class="`wal-s${$clicks}`">
    <Tex display e="\boxed{\htmlClass{t-ta}{\text{Temporal Attention}}\longrightarrow\htmlClass{t-sa}{\text{Spatial Attention}}}\;\times L" />
  </div>
</div>

<Src badge="illustration">McCabe et al., Walrus (arXiv 2511.15684v2), Fig. 10 &amp; App. B.3 · illustrative dye field (exact advection–diffusion solution) on a 6×6 patch grid · teal = patches the query can attend to (causal in time, all positions in space), uniform highlight, not attention weights</Src>

<style>
.sa-fig { margin-top: 10px; }
.sa-txt { min-height: 110px; margin-top: 18px; display: flex; justify-content: center; align-items: center; }
.sa-q { display: flex; flex-direction: column; align-items: center; gap: 4px; border-left: 4px solid var(--c-field); padding: 4px 18px; }
.sa-q b { font-size: 20px; color: var(--fg); }
.sa-q span { font-size: 17px; color: var(--fg-muted); font-style: italic; }
.sa-eq { font-size: 1.2em; }
.sa-eq :deep(.t-ta), .sa-eq :deep(.t-sa) { transition: color var(--t-fast); color: var(--fg-muted); }
.sa-eq.wal-s2 :deep(.t-ta), .sa-eq.wal-s3 :deep(.t-sa) { color: var(--c-field); font-weight: 700; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 4
---

# Walrus and ResNet

<p class="subtitle">Residual Prediction in Physical Time</p>

<div class="wr">
  <div class="wr-l">
    <div class="figlbl">ResNet</div>
    <BlockDiagram kind="res" simplified :width="172" :hl="$clicks === 0 ? ['id'] : $clicks === 1 ? ['id', 'res'] : ['id', 'res', 'sum']" />
  </div>
  <div class="wr-r">
    <div class="figlbl">Walrus</div>
    <div class="wr-fig">
      <img src="/figures/p2b/walrus-path.png" alt="McCabe et al. Fig. 1 (bottom): Walrus processing path with the fully residual connection">
      <svg viewBox="0 0 2019 600" preserveAspectRatio="none">
        <defs>
          <marker id="wr-at" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="2.4" markerHeight="2.4" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--c-field)" /></marker>
        </defs>
        <g class="fade" :class="{ off: $clicks < 1 }">
          <rect x="466" y="104" width="1226" height="440" rx="18" fill="var(--c-learned)" fill-opacity="0.06" stroke="var(--c-learned)" stroke-width="9" />
        </g>
        <path d="M424,330 H452 V577 H1714 V352" fill="none" stroke="var(--c-field)" stroke-width="12" stroke-opacity="0.9" marker-end="url(#wr-at)" />
        <circle cx="1714" cy="330" r="20" fill="none" stroke="var(--c-field)" stroke-width="8" />
      </svg>
      <div class="wr-lab wal-tl"><Tex e="\htmlClass{tc-field}{u_t}" /></div>
      <div class="wr-lab wal-ml fade" :class="{ off: $clicks < 1 }"><Tex e="\htmlClass{tc-learned}{M_\theta(U_t)}" /></div>
    </div>
  </div>
</div>

<div class="wr-eqs fade" :class="{ off: $clicks < 2 }">
  <div>
    <Tex display e="h_{k+1}=\htmlClass{tc-field}{h_k}+\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" />
    <div class="eqlab"><span><Tex e="\htmlClass{tc-field}{h_k}" /> Current state</span><span class="sep">·</span><span><Tex e="\htmlClass{tc-learned}{F_{\theta_k}(h_k)}" /> Learned increment</span></div>
  </div>
  <div>
    <Tex display e="\hat u_{t+\Delta t}=\htmlClass{tc-field}{u_t}+\htmlClass{tc-learned}{M_\theta(U_t)}" />
    <div class="eqlab"><span><Tex e="\htmlClass{tc-field}{u_t}" /> Current state</span><span class="sep">·</span><span><Tex e="\htmlClass{tc-learned}{M_\theta(U_t)}" /> Learned increment</span></div>
  </div>
</div>

<div class="wr-bot">
  <table class="ptab wr-tab fade" :class="{ off: $clicks < 3 }">
    <thead><tr><th class="c">ResNet</th><th class="c">Walrus</th></tr></thead>
    <tbody>
      <tr><td class="c">One residual block</td><td class="c">One model evaluation</td></tr>
      <tr class="hl"><td class="c"><Tex e="k\rightarrow k+1" /></td><td class="c"><Tex e="t\rightarrow t+\Delta t" /></td></tr>
      <tr class="hl"><td class="c">Layer depth</td><td class="c">Physical time</td></tr>
    </tbody>
  </table>
  <div class="key wr-key fade" :class="{ off: $clicks < 4 }">Walrus is a spatiotemporal Transformer with a residual output connection.</div>
</div>

<Src :badge="['schematic', 'paper figure']">He et al. (arXiv 1512.03385), Fig. 2, output ReLU dimmed · McCabe et al., Walrus (arXiv 2511.15684v2), Fig. 1 · only the last observed field u<sub>t</sub> of U<sub>t</sub> takes the residual path · M<sub>θ</sub>(U<sub>t</sub>): change over a finite Δt</Src>

<style>
.wr { display: grid; grid-template-columns: 320px 1fr; gap: 14px; align-items: end; margin-top: -4px; }
.wr-l, .wr-r { display: flex; flex-direction: column; align-items: center; }
.wr-fig { position: relative; width: 560px; aspect-ratio: 2019 / 600; margin-bottom: 4px; }
.wr-fig img, .wr-fig svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.wr-fig svg { overflow: visible; }
.wr-lab { position: absolute; font-size: 13px; background: rgba(255, 255, 255, 0.9); padding: 0 3px; border-radius: 3px; }
.wr-lab.wal-tl { left: 85.8%; top: 79%; }
.wr-lab.wal-ml { left: 71%; top: 77%; }
.wr-eqs { display: grid; grid-template-columns: 320px 1fr; gap: 14px; margin-top: -2px; font-size: 0.98em; }
.wr-eqs :deep(.katex-display) { margin: 2px 0; }
.wr-bot { display: flex; align-items: center; justify-content: center; gap: 30px; margin-top: 2px; }
.wr-tab { width: 380px; font-size: 14.5px; }
.wr-tab td, .wr-tab th { padding: 3px 10px; }
.wr-key { width: 380px; font-size: 16px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 4
---

# Walrus Forecasting

<p class="subtitle">One-Step Prediction and Long-Term Rollout</p>

<div class="wf-fig">
<FigFocus src="/figures/p2b/walrus-fig16.png" alt="McCabe et al. Fig. 16: shear-flow tracer, ground truth vs. Walrus prediction at t = 0, 15, 30, 45, 60" :aspect="2115/480"
  :boxes="[{ x: 63.5, y: 2.5, w: 36, h: 84, at: 1 }]" />
</div>

<div class="wf-bot">
  <div v-if="$clicks >= 2 && $clicks <= 3" class="wf-tabw">
    <table class="ptab wf-tab" :class="`wal-s${$clicks}`">
      <thead><tr><th class="c">One-step</th><th class="c">Steps 1–20</th><th class="c">Steps 21–60</th></tr></thead>
      <tbody><tr><td class="c wal-c1">0.0012</td><td class="c wal-c2">0.0146</td><td class="c wal-c2">0.0810</td></tr></tbody>
    </table>
    <div class="wf-cap">Median VRMSE ↓ · Shear Flow · Walrus</div>
  </div>
  <div v-else-if="$clicks === 4" class="qframe wf-q">What has Walrus actually learned?</div>
</div>

<Src badge="paper figure">McCabe et al., Walrus (arXiv 2511.15684v2), Fig. 16 &amp; Table 1 · One-step: true history as input at each time · Steps 1–20 / 21–60: rollouts from the initial condition, window-averaged error summarized by the median · table values do not correspond to individual panels</Src>

<style>
.wf-fig { width: 900px; margin: 6px auto 0; }
.wf-bot { min-height: 130px; margin-top: 22px; display: flex; justify-content: center; align-items: center; }
.wf-tabw { display: flex; flex-direction: column; align-items: center; gap: 6px; }
.wf-tab { width: 520px; font-size: 20px; }
.wf-tab th { font-size: 16px; text-align: center; }
.wf-tab td { font-variant-numeric: tabular-nums; padding: 8px 10px; transition: background var(--t-fast); }
.wf-tab.wal-s2 td.wal-c1, .wf-tab.wal-s3 td.wal-c2 { background: color-mix(in srgb, var(--c-focus) 12%, white); font-weight: 700; }
.wf-cap { font-size: 14.5px; color: var(--fg-muted); }
.wf-q { font-size: 20px; padding: 10px 26px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 3
---

# Emergent Transfer

<p class="subtitle">From Simulation to Laboratory Turbulence</p>

<div class="et-flow"><span>Pretraining without RTI</span><span class="wal-ar">→</span><span>Fine-tuning on RTI simulations</span><span class="wal-ar">→</span><span class="c-focus">Zero-shot transfer to experiments</span></div>

<div class="et-fig">
<FigFocus src="/figures/p2b/rti-fig8.png" alt="Mukhopadhyay et al. Fig. 8: mixing-layer growth coefficient α vs. time t; (a) DNS validation, (b) zero-shot experiment transfer" :aspect="2315/860"
  :boxes="[
    { x: 0, y: 0, w: 52.5, h: 100, at: 0 },
    { x: 54.5, y: 0, w: 45.5, h: 100, at: 1 },
    { x: 80.2, y: 12, w: 16.9, h: 71.5, at: 2 },
    { x: 38.7, y: 12, w: 12.9, h: 71.5, at: 3 }, { x: 80.2, y: 12, w: 16.9, h: 71.5, at: 3 },
  ]" />
</div>

<div class="et-caps">
  <div><Tex e="\alpha" />: dimensionless growth coefficient of the mixing layer</div>
  <div class="fade" :class="{ off: $clicks < 1 }"><b>Same weights. Only two experimental input frames.</b></div>
</div>

<div class="key et-key fade" :class="{ off: $clicks < 3 }">Walrus captured the late-time mixing behavior of a real experiment.</div>

<Src badge="paper figure">Mukhopadhyay et al. (arXiv 2606.01470v2), Fig. 8 · Walrus pretrained without RTI, fine-tuned on RTI simulations · zero-shot: no weight update on tank data; after the first two experimental frames the model's predictions are fed back as inputs</Src>

<style>
.et-flow { display: flex; justify-content: center; align-items: center; gap: 12px; font-size: 16.5px; font-weight: 700; color: var(--navy); margin: 0 0 6px; }
.et-flow .wal-ar { color: var(--fg-muted); font-weight: 400; }
.et-fig { width: 700px; margin: 0 auto; }
.et-caps { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; width: 860px; margin: 4px auto 0; font-size: 13.5px; color: var(--fg-muted); text-align: center; }
.et-caps b { color: var(--navy); font-size: 15px; }
.et-key { width: fit-content; margin: 8px auto 0; font-size: 18px; }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 4
---

# Physics Steering

<p class="subtitle">Controlling Physical Concepts</p>

<div class="ps-src">Vorticity-related direction learned from shear flow</div>

<div class="ps-gs">Gray–Scott Reaction–Diffusion</div>
<div class="ps-row">
  <div class="ps-p fade" :class="{ off: $clicks < 1 }">
    <div class="ps-h">Decreased</div>
    <div class="ps-img"><FigFocus src="/figures/p2b/steer-decreased.png" alt="Fear et al. Fig. 6 (right), Decreased" :aspect="1" /></div>
    <div class="ps-l fade" :class="{ off: $clicks < 1 || $clicks > 2 }"><Tex e="\lambda<0" /></div>
  </div>
  <div class="ps-p">
    <div class="ps-h">Unmodified</div>
    <div class="ps-img"><FigFocus src="/figures/p2b/steer-unmodified.png" alt="Fear et al. Fig. 6 (right), Unmodified" :aspect="1" :boxes="[{ x: 22, y: 1, w: 56, h: 32, at: 2 }]" /></div>
    <div class="ps-l fade" :class="{ off: $clicks < 1 || $clicks > 2 }"><Tex e="\lambda=0" /></div>
  </div>
  <div class="ps-p fade" :class="{ off: $clicks < 1 }">
    <div class="ps-h">Increased</div>
    <div class="ps-img"><FigFocus src="/figures/p2b/steer-increased.png" alt="Fear et al. Fig. 6 (right), Increased" :aspect="1" :boxes="[{ x: 22, y: 1, w: 56, h: 32, at: 2 }]" /></div>
    <div class="ps-l fade" :class="{ off: $clicks < 1 || $clicks > 2 }"><Tex e="\lambda>0" /></div>
  </div>
</div>

<div class="ps-bot">
  <div v-if="$clicks >= 1 && $clicks <= 2" class="ps-eqs">
    <Tex display e="\htmlClass{tc-focus}{v_{\mathrm{vortex}}}=\bar h_{\text{vortex}}-\bar h_{\text{parallel}}" />
    <Tex display e="h'=h+\lambda\,\htmlClass{tc-focus}{v_{\mathrm{vortex}}}" />
  </div>
  <div v-else-if="$clicks >= 3" class="ps-int">
    <div class="ps-lines"><b>Chemical concentration field</b><span>No fluid velocity field</span></div>
    <div class="qframe fade" :class="{ off: $clicks < 4 }">Vorticity or spiral patterns?</div>
  </div>
</div>

<Src badge="paper figure">Fear et al. (arXiv 2511.20798v3), Figs. 2–3 &amp; Fig. 6 (right), panels rearranged · v<sub>vortex</sub>: mean activation difference, vortex-forming vs. parallel shear flow · notation shows direction and sign only · color = species B concentration</Src>

<style>
.ps-src { text-align: center; font-size: 16px; font-weight: 600; color: var(--c-focus); margin: -2px 0 4px; }
.ps-gs { text-align: center; font-size: 15px; font-weight: 700; color: var(--navy); margin-bottom: 2px; }
.ps-row { display: flex; justify-content: center; gap: 22px; }
.ps-p { display: flex; flex-direction: column; align-items: center; gap: 3px; }
.ps-h { font-size: 15px; font-weight: 700; color: var(--fg); }
.ps-img { width: 172px; }
.ps-l { font-size: 16px; min-height: 22px; }
.ps-bot { min-height: 76px; display: flex; justify-content: center; align-items: center; }
.ps-eqs { display: flex; gap: 56px; align-items: center; font-size: 1.02em; }
.ps-eqs :deep(.katex-display) { margin: 0; }
.ps-int { display: flex; gap: 40px; align-items: center; }
.ps-lines { display: flex; flex-direction: column; font-size: 18px; line-height: 1.35; border-left: 4px solid var(--blue); padding-left: 14px; }
.ps-lines span { color: var(--fg-muted); }
</style>

---
section: Part 2 · Towards a Foundation Model
clicks: 3
---

# Sparse Probes and Murky Physics

<p class="subtitle">Interpreting Internal Representations</p>

<div class="sp-top">Tracking the same internal feature — Feature #8245</div>

<div class="sp">
  <div class="sp-grid">
    <div></div><div class="sp-ch">Step 15</div><div class="sp-ch fade" :class="{ off: $clicks < 1 }">Step 80</div>
    <div class="sp-rh">Simulation 50</div>
    <div class="sp-c"><FigFocus src="/figures/p2b/probe-sim50-s15.png" alt="Simulation 50, step 15: tracer concentration and feature 8245 activation" :aspect="357/367"
      :boxes="[{ x: 14, y: 0.5, w: 20, h: 99, at: 0 }, { x: 64, y: 0.5, w: 20, h: 99, at: 0 }]" /></div>
    <div class="sp-c fade" :class="{ off: $clicks < 1 }"><FigFocus src="/figures/p2b/probe-sim50-s80.png" alt="Simulation 50, step 80: tracer concentration and feature 8245 activation" :aspect="357/367" /></div>
    <div class="sp-rh">Simulation 56</div>
    <div class="sp-c"><FigFocus src="/figures/p2b/probe-sim56-s15.png" alt="Simulation 56, step 15: tracer concentration and feature 8245 activation" :aspect="357/367"
      :boxes="[{ x: 14, y: 0.5, w: 20, h: 99, at: 0 }, { x: 64, y: 0.5, w: 20, h: 99, at: 0 }]" /></div>
    <div class="sp-c fade" :class="{ off: $clicks < 1 }"><FigFocus src="/figures/p2b/probe-sim56-s80.png" alt="Simulation 56, step 80: tracer concentration and feature 8245 activation" :aspect="357/367"
      :boxes="[{ x: 41, y: 0.5, w: 11, h: 99, at: 2 }, { x: 91.5, y: 0.5, w: 8, h: 99, at: 2 }]" /></div>
  </div>
  <div class="sp-leg">
    <div class="sp-lh">In each cell</div>
    <div>Top: tracer concentration</div>
    <div>Bottom: activation map</div>
    <div class="sp-sw"><span class="sw-b">Enstrophy</span><span class="sw-r">Feature 8245</span></div>
  </div>
</div>

<div class="key sp-key fade" :class="{ off: $clicks < 3 }">A single feature may be difficult to associate with a consistent physical meaning.</div>

<Src badge="paper figure">Rosenfeld &amp; Sonnewald (arXiv 2606.11657v1), Fig. 3 (bottom) &amp; Fig. 4 (bottom), first and last columns, §3.2 · six past simulation frames re-input at each step · feature found independently of slide 53's steering direction</Src>

<style>
.sp-top { text-align: center; font-size: 17px; font-weight: 700; color: var(--navy); margin: -2px 0 4px; }
.sp { display: flex; justify-content: center; align-items: center; gap: 34px; }
.sp-grid { display: grid; grid-template-columns: auto 130px 130px; gap: 4px 12px; align-items: center; }
.sp-ch { text-align: center; font-size: 15px; font-weight: 700; color: var(--fg); }
.sp-rh { font-size: 15px; font-weight: 700; color: var(--fg); writing-mode: vertical-rl; transform: rotate(180deg); text-align: center; }
.sp-c { width: 130px; }
.sp-leg { display: flex; flex-direction: column; gap: 4px; font-size: 14.5px; color: var(--fg-muted); }
.sp-lh { font-size: 13px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.sp-sw { display: flex; flex-direction: column; gap: 2px; margin-top: 6px; font-size: 16px; }
.sp-sw .sw-b { color: #1f4fd8; }
.sp-sw .sw-r { color: #e01a1a; }
.sp-key { width: fit-content; margin: 8px auto 0; font-size: 17px; }
</style>
