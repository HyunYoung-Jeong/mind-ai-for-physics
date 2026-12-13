---
layout: part
---

<div class="pt-title"><span class="pt-no">Part 3.</span> A Physics Foundation Model Is Possible</div>
<div class="pt-q">What if neural networks are already learning more physics than we can see?</div>
<div class="pt-flow"><span>Grokking</span><span class="p3-ar">→</span><span>Hidden Breakthroughs</span><span class="p3-ar">→</span><span>Open Discussion</span></div>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Training Dynamics

<p class="subtitle">From Trained Models to the Learning Process</p>

<div class="td-grp" :class="{ 'p3-small': $clicks >= 2 }">
  <div class="td-col">
    <div class="td-m">Transfer</div>
    <div class="td-img" style="width: 250px">
      <FigFocus src="/figures/p3/rti-fig8b.png" alt="Mukhopadhyay et al. Fig. 8(b): zero-shot transfer to tank experiments" :aspect="1075/860"
        :boxes="[{ x: 0, y: 87, w: 100, h: 13, at: 1, label: 'Physical time' }]" />
    </div>
    <div class="td-q">What transfers?</div>
  </div>
  <div class="td-col">
    <div class="td-m">Steering</div>
    <div class="td-img" style="width: 247px"><img src="/figures/p3/steering-increased.png" alt="Fear et al. Fig. 6 (right), increased steering: spiral patterns"></div>
    <div class="td-q">What can we control?</div>
  </div>
  <div class="td-col">
    <div class="td-m">Probing</div>
    <div class="td-img" style="width: 182px"><img src="/figures/p3/probes-sim56-step80.png" alt="Rosenfeld and Sonnewald Fig. 4: Simulation 56, step 80, feature 8245"></div>
    <div class="td-q">What can we interpret?</div>
  </div>
</div>

<div class="key td-key fade" :class="{ off: $clicks >= 2 }">All three studies examine trained models.</div>

<div class="td-link fade" :class="{ off: $clicks < 2 }" />
<div class="td-axis fade" :class="{ off: $clicks < 2 }"><P3Axis :back="$clicks >= 3" /></div>

<div class="qframe td-qq fade" :class="{ off: $clicks < 3 }">When do these abilities emerge during training?</div>

<Src :badge="$clicks >= 2 ? ['paper figure', 'schematic'] : 'paper figure'">Mukhopadhyay et al. (arXiv 2606.01470v2), Fig. 8(b) · Fear et al. (arXiv 2511.20798v3), Fig. 6 (right) · Rosenfeld &amp; Sonnewald (arXiv 2606.11657v1), Fig. 4 · checkpoint axis is a schematic</Src>

<style>
.td-grp { position: absolute; left: 124px; top: 112px; display: flex; gap: 24px; transform-origin: 0 0; transition: transform var(--t-slow, .6s) var(--ease, ease); }
.td-grp.p3-small { transform: translate(489px, -4px) scale(0.42); }
.td-col { display: flex; flex-direction: column; align-items: center; justify-content: flex-end; }
.td-m { font-size: 17px; font-weight: 700; color: var(--blue); margin-bottom: 4px; }
.td-img { height: 200px; display: flex; align-items: flex-end; }
.td-img img { width: 100%; display: block; }
.td-q { margin-top: 8px; font-size: 16px; color: var(--fg-muted); font-style: italic; }
.td-key { position: absolute; left: 124px; top: 400px; }
.td-link { position: absolute; left: 766px; top: 222px; height: 70px; border-left: 2px dashed var(--grid); }
.td-axis { position: absolute; left: 40px; top: 262px; width: 900px; }
.td-qq { position: absolute; left: 230px; right: 230px; top: 440px; font-size: 19px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Grokking

<p class="subtitle">Delayed Generalization</p>

<div class="gk-fig">
  <FigFocus src="/figures/p3/grokking-fig1-left.png" alt="Power et al. Fig. 1 (left): train and validation accuracy for modular division" :aspect="710/555"
    :covers="[{ x: 63.7, y: 7.6, w: 35.4, h: 77, until: 2 }]"
    :boxes="[
      { x: 40.5, y: 8.5, w: 23.2, h: 6.5, at: 0, label: 'Training accuracy ≈ 100%' },
      { x: 11.5, y: 77.5, w: 52.2, h: 6, at: 1, label: 'Validation accuracy ≈ 1%' },
    ]" />
  <svg class="gk-ov" viewBox="0 0 710 555">
    <defs>
      <marker id="gk-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10Z" fill="var(--c-focus)" /></marker>
    </defs>
    <rect v-if="$clicks >= 3" x="316" y="42" width="232" height="427" fill="var(--c-focus)" fill-opacity="0.13" />
    <g v-if="$clicks >= 2">
      <line x1="316" y1="42" x2="316" y2="469" class="gk-dl" />
      <line x1="548" y1="42" x2="548" y2="469" class="gk-dl" />
      <line x1="322" y1="250" x2="542" y2="250" stroke="var(--c-focus)" stroke-width="2.5" marker-start="url(#gk-ar)" marker-end="url(#gk-ar)" />
    </g>
  </svg>
</div>

<div class="gk-txt">
  <div v-if="$clicks === 2" class="key">Generalization emerges long after the model has fit the training data.</div>
  <div v-else-if="$clicks >= 3" class="qframe">What was happening inside the network during this period?</div>
</div>

<Src badge="paper figure">Power et al. (arXiv 2201.02177v1), Fig. 1 (left), modular division · dashed lines, arrow and shading added</Src>

<style>
.gk-fig { position: relative; width: 440px; margin: 0 auto; }
.gk-ov { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.gk-dl { stroke: var(--c-focus); stroke-width: 2; stroke-dasharray: 7 5; }
.gk-txt { position: absolute; left: 40px; right: 40px; top: 452px; display: flex; justify-content: center; }
.gk-txt .key { font-size: 19px; }
.gk-txt .qframe { font-size: 18px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Grokking Dynamics

<p class="subtitle">Hidden Progress During Training</p>

<div class="gd-wrap fade" :class="{ dimmed: $clicks >= 3 }">
  <div class="gd-left">
    <div class="gd-lbl">Modular Addition</div>
    <div class="gd-fig">
      <FigFocus :src="$clicks < 1 ? '/figures/p3/grokking-fig7-nogreen.png' : '/figures/p3/grokking-fig7-restricted.png'"
        alt="Nanda et al. Fig. 7 (top right): train, test and restricted loss for modular addition" :aspect="1070/616"
        :covers="[{ x: 30, y: 0, w: 42, h: 11, until: 1 }, { x: 64, y: 47.8, w: 23.4, h: 8, until: 1 }]" />
      <svg class="gd-ov" viewBox="0 0 1070 616">
        <rect v-if="$clicks >= 2" x="174" y="68" width="223" height="420" fill="var(--c-focus)" fill-opacity="0.14" />
      </svg>
    </div>
  </div>
  <div class="gd-right">
    <div v-if="$clicks === 1" class="gd-def">
      <div class="gd-h">Restricted Loss</div>
      <div>Loss computed using only the key Fourier components.</div>
    </div>
    <div v-else-if="$clicks === 2" class="key">Internal progress can precede observable generalization.</div>
  </div>
</div>

<div class="gd-q fade" :class="{ off: $clicks < 3 }">If neural networks can discover mathematical structure, can they also discover physical structure?</div>

<Src badge="paper figure">Nanda et al. (arXiv 2301.05217v3), Fig. 7 (top right), §5.1–5.2 · a modular-addition experiment, separate from slide 57 · shading: ≈1.4k–9.4k epochs</Src>

<style>
.gd-wrap { display: flex; align-items: center; gap: 28px; margin-top: 4px; }
.gd-left { width: 590px; flex: none; }
.gd-lbl { font-size: 14px; font-weight: 700; color: var(--fg-muted); text-transform: uppercase; letter-spacing: .03em; margin-left: 10px; }
.gd-fig { position: relative; }
.gd-ov { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.gd-right { flex: 1; font-size: 17px; }
.gd-def { border-left: 4px solid var(--c-physics); padding: 4px 0 4px 14px; line-height: 1.45; }
.gd-h { font-weight: 700; color: var(--c-physics); font-size: 19px; margin-bottom: 4px; }
.gd-q { position: absolute; left: 110px; right: 110px; top: 210px; text-align: center; font-size: 27px; font-weight: 700; color: var(--navy); line-height: 1.35; background: rgba(255, 255, 255, .9); padding: 18px 10px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 5
---

# Ising Model

<p class="subtitle">Phase Classification</p>

<div class="is-spins" :class="{ 'p3-small': $clicks >= 3 }">
  <P3Spins :pairs="$clicks === 1 || $clicks === 2" :bounds="$clicks === 2" :labels="$clicks === 2" :phase-only="$clicks >= 3" />
</div>

<div class="is-bot">
  <div v-if="$clicks === 0" class="qframe">Which configuration has lower energy?</div>
  <div v-else-if="$clicks <= 2" class="is-eq">
    <Tex display e="\boxed{E=-J\sum_{\langle i,j\rangle}s_i s_j}\qquad s_i\in\{-1,+1\},\quad J>0" />
    <table class="ptab is-tab">
      <thead><tr><th class="c">Aligned</th><th class="c">Anti-aligned</th></tr></thead>
      <tbody>
        <tr><td class="c"><Tex e="\uparrow\uparrow" /></td><td class="c"><Tex e="\uparrow\downarrow" /></td></tr>
        <tr><td class="c"><Tex e="-J" /></td><td class="c"><Tex e="+J" /></td></tr>
      </tbody>
    </table>
  </div>
</div>

<div class="is-task fade" :class="{ off: $clicks < 3 }">
  <div class="is-pipe"><span class="p3-bx">Spin Configuration</span><span class="p3-ar">→</span><span class="p3-bx p3-cnn">CNN</span><span class="p3-ar">→</span><span class="p3-bx">Ordered / Disordered</span></div>
  <div class="is-no fade" :class="{ off: $clicks < 4 }">No temperature. No energy labels. No Hamiltonian.</div>
  <div class="qframe is-q fade" :class="{ off: $clicks < 5 }">Can the network discover energy on its own?</div>
</div>

<Src :badge="$clicks >= 3 ? 'schematic' : 'illustration'">Illustrative 16 × 16 configurations, periodic boundaries · task: Manning-Coe et al. (arXiv 2502.01739v1), Fig. 1, §2.1 (label: T below or above T<sub>c</sub>)</Src>

<style>
.is-spins { position: absolute; left: 250px; top: 96px; width: 480px; transform-origin: 0 0; transition: transform var(--t-slow, .6s) var(--ease, ease); }
.is-spins.p3-small { transform: translate(-210px, 90px) scale(0.82); }
.is-bot { position: absolute; left: 40px; right: 40px; top: 374px; display: flex; justify-content: center; }
.is-eq { display: flex; align-items: center; gap: 36px; font-size: 1.0em; }
.is-eq .katex-display { margin: 0; }
.is-tab { width: auto; font-size: 15px; }
.is-tab td, .is-tab th { padding: 2px 16px; }
.is-task { position: absolute; left: 470px; right: 40px; top: 200px; display: flex; flex-direction: column; gap: 26px; align-items: center; }
.is-pipe { display: flex; align-items: center; gap: 8px; font-size: 16px; font-weight: 600; }
.is-pipe .p3-bx { border: 1.5px solid var(--navy); border-radius: 4px; padding: 6px 9px; white-space: nowrap; }
.is-pipe .p3-bx.p3-cnn { background: color-mix(in srgb, var(--c-learned) 12%, white); border-color: var(--c-learned); color: var(--c-learned); }
.is-pipe .p3-ar { color: var(--fg-muted); }
.is-no { font-size: 18px; color: var(--fg-muted); }
.is-q { font-size: 19px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Grokking in the Ising Model

<p class="subtitle">Learning Energy from Spin Configurations</p>

<div v-if="$clicks === 0" class="gi-acc">
  <div class="gi-fig">
    <FigFocus src="/figures/p3/ising-fig2a-accuracy.png" alt="Manning-Coe et al. Fig. 2(a): train and test accuracy of Ising phase classification" :aspect="1060/716"
      :boxes="[{ x: 17, y: 5, w: 33, h: 45, at: 0 }]" />
  </div>
  <div class="gi-leg">
    <div><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="#e8102e" stroke-width="3" stroke-dasharray="7 4" /></svg> Train · dashed</div>
    <div><svg width="40" height="10"><line x1="0" y1="5" x2="40" y2="5" stroke="#e8102e" stroke-width="3" /></svg> Test · solid</div>
    <div class="gi-note">Colour: initial weight scale</div>
  </div>
</div>
<div v-if="$clicks === 0" class="key gi-key">Grokking also occurs in physical systems.</div>

<div v-if="$clicks >= 1" class="gi-sc">
  <div class="gi-tt"><span class="p3-g">Grokking</span><span class="p3-s fade" :class="{ off: $clicks < 2 }">Steady Learning</span></div>
  <FigFocus src="/figures/p3/ising-fig3ab.png" alt="Manning-Coe et al. Fig. 3(a–b): neuron pre-activation versus normalized energy" :aspect="1685/540"
    :covers="[{ x: 50, y: 0, w: 50, h: 100, until: 2 }]"
    :boxes="[{ x: 15, y: 89, w: 26, h: 11, at: 1 }, { x: 0.5, y: 8, w: 4.2, h: 60, at: 1 }]" />
  <div class="figcap">Each point = one input configuration · y: pre-activation of one last-layer neuron</div>
</div>

<div v-if="$clicks >= 3" class="gi-take">
  <Tex display e="E=-J\sum_{\langle i,j\rangle}s_i s_j" />
  <div class="key"><span class="c-focus">Both models</span> developed internal representations strongly correlated with energy.</div>
</div>

<Src badge="paper figure">Manning-Coe et al. (arXiv 2502.01739v1), Fig. 2(a), Fig. 3(a–b), §4.1 · correlation with energy, not a recovered Hamiltonian</Src>

<style>
.gi-acc { display: flex; align-items: center; justify-content: center; gap: 26px; margin-top: 2px; }
.gi-fig { width: 500px; }
.gi-leg { display: flex; flex-direction: column; gap: 10px; font-size: 16px; font-weight: 600; }
.gi-leg svg { vertical-align: middle; margin-right: 6px; }
.gi-note { font-size: 13.5px; font-weight: 400; color: var(--fg-muted); }
.gi-key { position: absolute; left: 240px; top: 452px; }
.gi-sc { width: 760px; margin: 0 auto; }
.gi-tt { display: flex; font-size: 17px; font-weight: 700; margin-bottom: 2px; }
.gi-tt span { width: 50%; text-align: center; }
.gi-tt .p3-g { color: #e8102e; }
.gi-tt .p3-s { color: #1a2fe0; }
.gi-take { display: flex; align-items: center; justify-content: center; gap: 30px; margin-top: 4px; }
.gi-take .katex-display { margin: 0; }
.gi-take .key { font-size: 18px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 5
---

# The Emergence of Physical Representations

<p class="subtitle">From Representation to Generalization</p>

<div v-if="$clicks <= 1" class="em-cmp">
  <div class="em-col">
    <div class="figlbl">Modular Addition</div>
    <div class="em-fig" style="width: 410px">
      <img src="/figures/p3/grokking-fig7-restricted.png" alt="Nanda et al. Fig. 7 (top right): restricted loss">
      <svg viewBox="0 0 1070 616"><rect x="174" y="68" width="223" height="420" fill="var(--c-focus)" fill-opacity="0.14" /></svg>
    </div>
    <div class="em-cap">Fourier representation</div>
  </div>
  <div class="em-col">
    <div class="figlbl">Ising Model</div>
    <div class="em-fig" style="width: 450px">
      <img src="/figures/p3/ising-fig7a.png" alt="Manning-Coe et al. Fig. 7(a): correlation of neuron response with energy during grokking">
      <svg viewBox="0 0 862 340"><rect x="215" y="28" width="129" height="272" fill="var(--c-focus)" fill-opacity="0.14" /></svg>
    </div>
    <div class="em-ep">Epoch</div>
    <div class="em-cap">Energy correlation</div>
  </div>
</div>
<div v-if="$clicks === 1" class="key em-key">The dynamics of representation learning can be task-dependent.</div>

<div v-if="$clicks >= 2" class="em-oq">
  <P3Axis />
  <table class="ptab em-tab">
    <thead><tr><th></th><th>Open Questions</th></tr></thead>
    <tbody :class="{ dimmed: $clicks >= 5 }">
      <tr class="fade"><td><b>Representation</b></td><td>When can we read out energy?</td></tr>
      <tr class="fade" :class="{ off: $clicks < 3 }"><td><b>Utilization</b></td><td>When does the classifier start using it?</td></tr>
      <tr class="fade" :class="{ off: $clicks < 4 }"><td><b>Generalization</b></td><td>When does it generalize to unseen temperatures?</td></tr>
    </tbody>
  </table>
  <div class="em-q fade" :class="{ off: $clicks < 5 }">Can meaningful changes occur even when the loss curve looks smooth?</div>
</div>

<Src :badge="$clicks >= 2 ? 'schematic' : 'paper figure'">Nanda et al. (arXiv 2301.05217v3), Fig. 7 (top right) · Manning-Coe et al. (arXiv 2502.01739v1), Fig. 7(a), §6.1 · axes and units kept from each paper · open questions are proposals</Src>

<style>
.em-cmp { display: flex; justify-content: center; align-items: flex-end; gap: 30px; margin-top: 18px; }
.em-col { display: flex; flex-direction: column; align-items: center; }
.em-fig { position: relative; }
.em-fig img { width: 100%; display: block; }
.em-fig svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.em-ep { font-size: 17px; color: #2a3f5f; margin-top: -2px; }
.em-cap { margin-top: 6px; font-size: 16px; font-weight: 600; color: var(--fg-muted); border-top: 2px solid var(--navy); padding-top: 4px; width: 100%; text-align: center; }
.em-key { position: absolute; left: 190px; top: 440px; }
.em-oq { margin: 0 auto; width: 900px; }
.em-tab { width: 640px; margin: -14px auto 0; font-size: 17px; }
.em-tab td:first-child { width: 170px; color: var(--navy); }
.em-tab tr.off td { border-color: transparent; }
.em-q { text-align: center; font-size: 22px; font-weight: 700; color: var(--navy); margin-top: 18px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 4
---

# Hidden Breakthroughs

<p class="subtitle">What Loss Curves Hide</p>

<div class="hb-ch" :class="{ 'p3-left': $clicks >= 3 }">
  <P3LossCurves :indiv="$clicks >= 1" :hl="$clicks >= 2" />
</div>

<div class="qframe hb-q fade" :class="{ off: $clicks >= 3 }">Is the model learning gradually?</div>

<div class="hb-r fade" :class="{ off: $clicks < 3 }">
  <Tex class="eqc" display e="\boxed{\mathcal L_{\mathrm{total}}=\sum_{k=1}^{K}w_k\mathcal L_k}\qquad \sum_{k=1}^{K}w_k=1" />
  <div class="eqlab"><span><Tex e="\mathcal L_k" /> Mean loss of subpopulation <i>k</i></span><span class="sep">·</span><span><Tex e="w_k" /> Its share</span></div>
  <table class="ptab hb-tab">
    <thead><tr><th>Example</th><th class="r">Value</th></tr></thead>
    <tbody>
      <tr><td>Subpopulation weight</td><td class="r">1%</td></tr>
      <tr><td>Loss reduction in this group</td><td class="r">1.0</td></tr>
      <tr class="fade" :class="{ off: $clicks < 4, hl: $clicks >= 4 }"><td>Aggregate loss reduction</td><td class="r"><b>0.01</b></td></tr>
    </tbody>
  </table>
  <div class="key hb-key fade" :class="{ off: $clicks < 4 }">A smooth loss curve can hide abrupt changes in individual skills.</div>
</div>

<Src badge="schematic">After Kangaslahti et al. (arXiv 2506.15872v4), Fig. 1 (right) · staggered sigmoid drops; red = their per-step average · 1% is a hypothetical share</Src>

<style>
.hb-ch { position: absolute; left: 225px; top: 98px; width: 530px; transform-origin: 0 0; transition: transform var(--t-slow, .6s) var(--ease, ease); }
.hb-ch.p3-left { transform: translate(-190px, 20px) scale(0.86); }
.hb-q { position: absolute; left: 330px; right: 330px; top: 448px; font-size: 18px; }
.hb-r { position: absolute; left: 520px; right: 36px; top: 104px; display: flex; flex-direction: column; gap: 6px; }
.hb-r .eqc { font-size: 0.92em; }
.hb-tab tr.off td { border-color: transparent; }
.hb-tab td, .hb-tab th { padding: 4px 10px; }
.hb-r .katex-display { margin: 0; }
.hb-tab { font-size: 15px; }
.hb-key { font-size: 17px; margin-top: 4px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 7
---

# Hidden Breakthroughs in Language Models

<p class="subtitle">Learning to Carry</p>

<div class="lc-all fade" :class="{ dimmed: $clicks >= 7 }">
  <div class="lc-add p3-l1" :class="{ 'p3-up': $clicks >= 2 }"><P3Addition a="123" b="214" sum="337" tens :ans="$clicks >= 1" /></div>
  <div class="lc-add p3-l2" :class="{ 'p3-up': $clicks >= 2 }"><P3Addition a="128" b="219" sum="347" tens :ones="$clicks === 1" :carry="$clicks >= 1" :ans="$clicks >= 1" /></div>

  <table v-if="$clicks === 1" class="ptab lc-tab">
    <thead><tr><th class="c">No Carry</th><th class="c">Carry</th></tr></thead>
    <tbody>
      <tr><td class="c"><Tex e="2+1=3" /></td><td class="c"><Tex e="2+1+\htmlClass{tc-learned}{1}=4" /></td></tr>
      <tr><td class="c"><Tex e="123+214=337" /></td><td class="c"><Tex e="128+219=347" /></td></tr>
    </tbody>
  </table>

  <div v-if="$clicks >= 2" class="lc-polca">
    <div class="lc-h">POLCA</div>
    <div class="p3-st">Decompose loss changes</div>
    <div class="p3-dn fade" :class="{ off: $clicks < 3 }">↓</div>
    <div class="p3-st fade" :class="{ off: $clicks < 3 }">Cluster similar learning trajectories</div>
    <div class="p3-dn fade" :class="{ off: $clicks < 4 }">↓</div>
    <div class="p3-st fade" :class="{ off: $clicks < 4 }">Identify shared skills</div>
  </div>

  <div v-if="$clicks >= 2" class="lc-fig">
    <FigFocus src="/figures/p3/polca-fig4f.png" alt="Kangaslahti et al. Fig. 4(f): digit and carry composition of the three POLCA clusters" :aspect="979/705"
      :boxes="[{ x: 70.5, y: 64.5, w: 20.5, h: 6.5, at: 5 }, { x: 14.3, y: 39.5, w: 12.6, h: 41.5, at: [6, 7], label: 'Cluster 1' }]" />
    <div class="key lc-key fade" :class="{ off: $clicks < 6 }"><span class="c-focus">≈90%</span> of tokens in Cluster 1 required carrying.</div>
  </div>
</div>

<div class="lc-q fade" :class="{ off: $clicks < 7 }">What might be hidden in the loss curves of physics simulation models?</div>

<Src :badge="$clicks >= 2 ? 'paper figure' : undefined">Kangaslahti et al. (arXiv 2506.15872v4), Fig. 4(f), §4.2 · colour = digit of the output, hatching = carry needed · ≈90% is the share within Cluster 1</Src>

<style>
.lc-add { position: absolute; top: 100px; font-size: 44px; transition: all var(--t-slow, .6s) var(--ease, ease); }
.lc-add.p3-l1 { left: 215px; }
.lc-add.p3-l2 { left: 600px; }
.lc-add.p3-up { top: 104px; font-size: 27px; }
.lc-add.p3-l1.p3-up { left: 60px; }
.lc-add.p3-l2.p3-up { left: 250px; }
.lc-tab { position: absolute; left: 190px; width: 600px; top: 390px; font-size: 16px; }
.lc-tab td, .lc-tab th { width: 50%; padding: 4px 10px; }
.lc-polca { position: absolute; left: 60px; top: 292px; width: 360px; display: flex; flex-direction: column; align-items: center; gap: 2px; }
.lc-h { font-size: 17px; font-weight: 800; color: var(--blue); letter-spacing: .05em; margin-bottom: 4px; }
.lc-polca .p3-st { border: 1.5px solid var(--key-line); background: var(--key-fill); border-radius: 4px; padding: 5px 12px; font-size: 16px; font-weight: 600; color: var(--navy); width: 100%; text-align: center; }
.lc-polca .p3-dn { color: var(--fg-muted); font-size: 18px; line-height: 1.1; }
.lc-fig { position: absolute; left: 480px; top: 100px; width: 440px; }
.lc-key { font-size: 17px; margin-top: 8px; }
.lc-q { position: absolute; left: 110px; right: 110px; top: 230px; text-align: center; font-size: 27px; font-weight: 700; color: var(--navy); line-height: 1.35; background: rgba(255, 255, 255, .85); padding: 18px 10px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
clicks: 3
---

# Hidden Breakthroughs in Physics Simulation

<p class="subtitle">Beyond Field Prediction Error</p>

<div class="pe-wrap"><P3Errors :rows="$clicks + 1" :dim="$clicks >= 3" /></div>

<div class="key pe-q fade" :class="{ off: $clicks < 3 }">Could a model acquire different physical capabilities at different stages of training?</div>

<Src badge="schematic">Hypothesis for follow-up work, not measured Walrus results · t, n = physical time and rollout step; horizontal axis = training step · same initial conditions and horizon H at every checkpoint</Src>

<style>
.pe-wrap { margin-top: -2px; }
.pe-q { position: absolute; left: 60px; right: 60px; top: 452px; font-size: 19px; }
</style>

---
section: Part 3 · A Physics Foundation Model Is Possible
---

# Open Discussion

<div class="od">
  <div class="p3-q1">What if physics is already emerging inside neural networks, and we simply have not learned how to observe it?</div>
  <div class="p3-q2">What would convince you that a neural network has learned physics?</div>
</div>

<style>
.od { position: absolute; left: 110px; right: 110px; top: 110px; bottom: 60px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; gap: 30px; }
.od .p3-q1 { font-size: 30px; font-weight: 800; color: var(--navy); line-height: 1.35; }
.od .p3-q2 { font-size: 22px; color: var(--fg-muted); line-height: 1.4; }
</style>
