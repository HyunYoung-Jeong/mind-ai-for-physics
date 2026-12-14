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

<Src><a href="https://proceedings.mlr.press/v306/mccabe26a.html" target="_blank">McCabe et al., ICML 2026</a></Src>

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

<!--
여기서 볼 모델은 **Walrus**입니다. 약 13억 개의 파라미터를 가진 Transformer이고, 2차원과 3차원에 걸친 19개 시뮬레이션 시나리오로 사전학습했습니다.

먼저 그림 양 끝만 보겠습니다. 왼쪽에는 한 물리계에서 연속으로 관측한 여러 장 U_t가 들어오고, 오른쪽에선 바로 다음 시점의 장 한 장 û_t+Δt가 나옵니다.

[click]
왼쪽에서는 해상도에 맞춰 공간을 작은 패치로 나누고 토큰으로 바꿉니다. 그림의 Adaptive-Compute Patching 단계입니다.

[click]
가운데에서 처리한 뒤, 오른쪽 Unpatching 단계에서 토큰을 다시 격자 위의 물리장으로 펼칩니다.

[click]
그럼 가운데 Transformer는 시간이 다른 정보와 위치가 다른 정보를 어떻게 연결할까요? 그림을 보면 temporal causal attention과 spatial parallel attention이 짝을 이뤄 L번 반복됩니다.
-->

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

<Src><a href="https://proceedings.mlr.press/v306/mccabe26a.html" target="_blank">McCabe et al., ICML 2026</a></Src>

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

<!--
염료가 왼쪽에서 오른쪽으로 이동하고 있습니다. 마지막 화면에서 자홍색으로 표시한 Query 한 칸에 서 있다고 생각해 보세요.

**Temporal attention**에서는 같은 자리에 계속 서서 지금까지의 기록을 봅니다. 청록색 칸들을 따라가 보면, 아까는 거의 투명했는데 이 칸에 염료가 도착하면서 점점 짙어졌습니다.

[click]
**Spatial attention**에서는 시간을 멈춰 두고 주변을 둘러봅니다. 지금 왼쪽에 진한 염료 띠가 길게 이어져 있다는 정보가 보이죠.

[click]
Walrus는 이 두 연산을 거듭합니다. 먼저 temporal attention으로 같은 위치의 과거를 보고,

[click]
이어서 spatial attention으로 같은 시각의 다른 위치를 봅니다. 이 쌍이 L번 반복됩니다. 여기서 테두리는 정보를 가져올 수 있는 범위를 표시한 겁니다. 어느 칸에 실제로 얼마나 큰 가중치를 줬는지는 이 그림으로 알 수 없습니다.
-->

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

<Src><a href="https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html" target="_blank">He et al., CVPR 2016</a> · <a href="https://proceedings.mlr.press/v306/mccabe26a.html" target="_blank">McCabe et al., ICML 2026</a></Src>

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

<!--
이제 오른쪽 Walrus 그림 맨 아래의 긴 청록색 선을 보죠. 왼쪽 ResNet의 identity 지름길과 어디가 닮았는지 보이시나요?

[click]
과거 여러 장 U_t를 보고 Transformer가 얼마만큼 바뀔지, M_θ(U_t)를 계산합니다. 맨 아래로 곧장 건너가 그 변화량과 더해지는 건 **맨 마지막 관측장 한 장** u_t입니다.

[click]
식으로 나란히 쓰면 둘 다 현재 상태에 학습한 변화량을 더하는 모양입니다. 왼쪽은 h_k + F_θk(h_k), 오른쪽은 u_t + M_θ(U_t)입니다.

[click]
차이는 한 스텝의 의미입니다. 왼쪽의 덧셈은 residual block 하나를 지나 다음 층의 특징을 만듭니다. 오른쪽은 모델 전체를 한 번 통과한 뒤 다음 물리 시각 t+Δt의 상태를 만듭니다. 냉각 예시에서 1분 동안 달라진 양을 더했던 쪽에 해당하죠.

[click]
그래서 Walrus는 출력에 residual connection을 둔 시공간 Transformer라고 정리할 수 있습니다.
-->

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

<Src><a href="https://proceedings.mlr.press/v306/mccabe26a.html" target="_blank">McCabe et al., ICML 2026</a></Src>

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

<!--
전단류에서 추적 물질의 농도가 변하는 모습입니다. 위는 실제 시뮬레이션, 아래는 Walrus 예측입니다. 위아래 같은 열을 비교해 보세요.

[click]
뒤쪽 두 열로 갈수록 가느다란 띠가 말리는 위치에 차이가 보입니다.

[click]
오차 지표는 VRMSE이고, 표에는 중앙값을 적었습니다. 작을수록 좋습니다. 첫 숫자 0.0012는 매번 실제 이력을 넣고 바로 다음 장만 예측했을 때의 오차입니다.

[click]
자기 예측을 다시 넣으면 1~20스텝 구간에서 0.0146, 21~60스텝 구간에서 0.0810입니다. 이 숫자들은 여러 예측을 요약한 값이라 위 그림 한 칸씩의 점수와는 다릅니다.

[click]
이제 성능표를 잠시 내려놓고, Walrus가 실제로 무엇을 배웠는지 서로 다른 방식으로 살펴본 연구 세 편을 보겠습니다.
-->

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

<Src><a href="https://arxiv.org/abs/2606.01470" target="_blank">Mukhopadhyay et al., arXiv 2026</a></Src>

<style>
.et-flow { display: flex; justify-content: center; align-items: center; gap: 12px; font-size: 16.5px; font-weight: 700; color: var(--navy); margin: 0 0 6px; }
.et-flow .wal-ar { color: var(--fg-muted); font-weight: 400; }
.et-fig { width: 700px; margin: 0 auto; }
.et-caps { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; width: 860px; margin: 4px auto 0; font-size: 13.5px; color: var(--fg-muted); text-align: center; }
.et-caps b { color: var(--navy); font-size: 15px; }
.et-key { width: fit-content; margin: 8px auto 0; font-size: 18px; }
</style>

<!--
무거운 유체를 위에, 가벼운 유체를 아래에 두면 두 유체가 서로 파고들면서 섞인 층이 두꺼워집니다. 이게 **Rayleigh–Taylor 불안정성**, 줄여서 RTI입니다. 세로축 α는 혼합층이 자라는 속도를 나타내는 무차원 계수입니다.

맨 위 흐름처럼, 이 현상은 사전학습에서 빼 두고 이후 수치 시뮬레이션으로 미세조정했습니다. 왼쪽 시뮬레이션 검증에선 뒤쪽 self-similar 구간의 성장계수가 약 0.02입니다.

[click]
오른쪽은 실제 수조 실험입니다. 여기서는 가중치를 바꾸지 않고 **처음 두 장만** 줬습니다. 금색 선은 초반에 실험값과 꽤 어긋납니다.

[click]
그런데 뒤쪽 self-similar 구간에선 실제 수조의 더 높은 성장계수 범위로 들어옵니다.

[click]
두 구간을 나란히 보면, 같은 가중치로도 출발 장면에 따라 후기 혼합 특성이 달라졌습니다. 시뮬레이션에선 약 0.02, 실험 입력에선 실험값 수준입니다. 그러면 내부에서 어떤 정보를 썼는지도 알아낼 수 있을까요?
-->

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

<Src><a href="https://arxiv.org/abs/2511.20798" target="_blank">Fear et al., arXiv 2025</a></Src>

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

<!--
가운데 작은 점들은 Gray–Scott 반응·확산계에서 나타난 화학종의 농도 무늬입니다. 여기에 유체에서 찾은 신호, 위에 적힌 전단류의 와도 관련 방향을 넣으면 어떻게 될까요?

[click]
연구진은 전단류에서 와류가 생긴 경우와 평행하게 흐른 경우의 평균 활성값 차이로 방향 v_vortex 하나를 구했습니다. 모델 내부에서 λ를 음수로 해 그 방향을 빼거나, 양수로 해 더한 결과가 양옆입니다.

[click]
오른쪽 위를 보시면 무늬가 나선처럼 말립니다. 가운데 원래 예측의 같은 자리와 비교해 보세요. 여기서 실제로 무엇이 돌고 있을까요?

[click]
이 색은 화학종 B의 농도이고, 이 문제에는 유체 속도장이 없습니다.

[click]
한 계에서 찾은 방향이 다른 계의 예측까지 바꿨습니다. 이 방향에 **와도**라는 이름을 붙여도 될까요? 두 계에 공통으로 나타나는 **나선 모양**을 바꾼 것일 수도 있습니다.
-->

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

<Src><a href="https://arxiv.org/abs/2606.11657" target="_blank">Rosenfeld &amp; Sonnewald, arXiv 2026</a></Src>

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

<!--
세 번째 연구는 내부에 손을 대지 않고 특징 하나를 계속 읽어 봅니다. 8245번은 방금 개입에 쓴 방향과 별도로 찾은 특징입니다. 각 칸의 위는 추적 물질 농도, 아래는 activation map이고, 파란색이 enstrophy, 빨간색이 feature 8245입니다.

15스텝에서 위의 보라색 기둥과 아래의 빨간 활성 띠가 어디에 있는지 보세요. 두 시뮬레이션 모두 꽤 잘 맞아 보입니다.

[click]
80스텝까지 가면 어떨까요?

[click]
특히 아래쪽 56번 시뮬레이션에서 빨간 띠가 기둥 중심을 벗어납니다. 매번 실제 시뮬레이션 이력 여섯 장을 새로 넣었으니 rollout 오차가 쌓인 탓으로 보기도 어렵습니다.

[click]
특징 하나에 늘 통하는 물리적 이름을 붙이기가 쉽지 않습니다. 여러 특징이 함께 정보를 나눠 담고 있을 가능성도 남습니다.
-->
