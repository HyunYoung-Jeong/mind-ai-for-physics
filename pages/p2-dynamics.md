---
layout: part
---

<div class="pt-title"><span class="pt-no">Part 2.</span> Towards a Foundation Model</div>
<div class="pt-q">Can a single model predict the dynamics of different physical systems?</div>
<div class="pt-flow"><span>Learning Dynamics</span><span class="ar">→</span><span>Physics Foundation Models</span><span class="ar">→</span><span>Walrus</span></div>

<!--
- 지금까지는 풀고 싶은 물리 문제에 맞춰 모델을 골랐습니다. 이번에는 모델 하나를 두고 물리 문제를 바꿔 보겠습니다.
- 서로 다른 물리계의 다음 상태를 하나의 모델이 예측할 수 있을까요? 먼저 ‘다음 상태를 배운다’는 말의 의미를 구분한 뒤, physics foundation model이 무엇인지 보고, 실제로 이 시도를 한 Walrus를 보겠습니다.
-->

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

<Src><a href="https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html" target="_blank">He et al., CVPR 2016</a></Src>

<style>
.rn { display: grid; grid-template-columns: 370px 1fr; gap: 20px; align-items: center; margin-top: 16px; }
.rn-l { display: flex; justify-content: center; }
.rn-r { display: flex; flex-direction: column; gap: 6px; font-size: 1.25em; min-height: 220px; justify-content: center; }
.rn-r .katex-display { margin: 6px 0; }
.rn .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; }
.rn .ph { font-size: 16px; color: var(--fg-muted); font-style: italic; }
.rn .eqlab { font-size: 15px; }
</style>

<!--
ResNet 블록 하나를 보죠. 자홍색 경로에서는 두 층의 가중치와 그 사이의 ReLU를 거쳐 입력에 얼마를 더할지 계산합니다. 이게 residual function F_θk(h_k)입니다.

[click]
청록색 선을 따라가면 같은 입력이 아무 변환 없이 덧셈 기호까지 갑니다. 이 지름길 덕분에 원래 특징 h_k를 유지하면서 필요한 부분만 고쳐 갈 수 있습니다. 더한 값이 y = h_k + F_θk(h_k)입니다.

[click]
원 논문 그림에서는 더한 뒤에 ReLU가 한 번 더 있습니다. 그래서 다음 층의 상태는 h_k+1 = ReLU(y)입니다.

[click]
다음 식과 비교하는 동안만 이 마지막 활성화를 잠시 빼겠습니다. 그러면 h_k+1 = h_k + F_θk(h_k), **기존 값에 학습한 변화량을 더한다**는 모양이 남습니다. 이 모양을 기억해 주세요.
-->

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

<Src><a href="https://papers.nips.cc/paper/2018/hash/69386f6bb1dfed68692a24c8686939b9-Abstract.html" target="_blank">Chen et al., NeurIPS 2018</a></Src>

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

<!--
위에 방금 본 ResNet 식을 올려 두었습니다. 아래는 상미분방정식 du/dt = f(u, t)입니다. 현재 상태에서 순간 변화율을 안다고 해 보겠습니다.

[click]
아주 짧은 시간 동안 그 기울기가 유지된다고 보면, 얼마나 움직일지는 기울기에 시간 간격을 곱해 구할 수 있죠. 그만큼을 현재 상태에 더하는 게 explicit Euler 한 스텝, u_n+1 = u_n + Δt·f(u_n, t_n)입니다.

[click]
이제 두 식을 나란히 놓았습니다. 위의 ResNet 식과 아래의 Euler 식에서 덧셈 기호 왼쪽은 둘 다 현재 상태입니다. 덧셈 기호 오른쪽을 비교해 보세요. 한쪽은 학습한 변화량, 다른 쪽은 추정한 변화량입니다.

[click]
Euler 쪽은 시간 간격 Δt와 변화율 f를 구분해서 썼습니다. ResNet 쪽은 블록이 변화량 전체를 출력합니다. 이 블록에도 시간 간격과 공통된 변화율 함수를 넣어 보겠습니다.
-->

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

<Src><a href="https://papers.nips.cc/paper/2018/hash/69386f6bb1dfed68692a24c8686939b9-Abstract.html" target="_blank">Chen et al., NeurIPS 2018</a></Src>

<style>
.no { display: flex; flex-direction: column; align-items: center; margin-top: 4px; font-size: 1.12em; }
.no .katex-display { margin: 1px 0; }
.no .lh { font-size: 14px; font-weight: 700; color: var(--blue); text-transform: uppercase; letter-spacing: .03em; margin-bottom: 4px; }
.no .dimmed { transition: opacity var(--t-fast); }
.no .eqlab { font-size: 14.5px; }
.no-cap { min-height: 24px; margin-top: 6px; color: var(--c-focus); font-weight: 600; }
.no-key { margin-top: 26px; }
</style>

<!--
출발점은 방금 본 ResNet 식입니다. 여기서는 층마다 가중치 θ_k가 달라도 됐습니다.

[click]
이제는 어느 단계에서든 같은 신경망 f_θ에 현재 상태와 시각을 넣어 변화율을 얻고, 스텝 크기 Δt를 곱합니다. θ는 모든 스텝이 공유합니다. 이렇게 쓰면 Euler 방법으로 한 스텝 계산한 모양입니다.

[click]
Δt를 0으로 보내면 여기에 대응하는 연속적인 변화 법칙 dh/dt = f_θ(h(t), t)가 나옵니다. 이 변화 법칙을 신경망으로 정의한 게 **Neural ODE**입니다.

[click]
그러면 목표 시각 t₁의 상태는 시작 상태 h(t₀)에 f_θ를 t₀부터 t₁까지 적분한 값을 더해서 얻습니다.

[click]
여기서 신경망이 주는 건 f_θ, 즉 그때그때의 순간 변화율, 기울기입니다.

[click]
이 적분은 ODE solver가 수치적으로 계산합니다. 목표 시각까지 가는 동안 solver가 필요한 여러 지점에서 같은 신경망을 호출합니다.

[click]
solver가 그 기울기들을 이용해 목표 시각의 상태 h(t₁)를 구합니다. 정리하면, 신경망 하나를 ODE solver가 반복해서 호출하는 구조입니다.
-->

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

<Src><a href="https://papers.nips.cc/paper/2018/hash/69386f6bb1dfed68692a24c8686939b9-Abstract.html" target="_blank">Chen et al., NeurIPS 2018</a> · <a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a></Src>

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

<!--
그런데 신경망을 열 번 호출했다면, 실제로도 시간이 열 스텝 흘렀을까요? 한 스텝이 무엇을 뜻하는지 정리해 보겠습니다. ResNet의 k는 몇 번째 층인지, 즉 layer depth를 나타냅니다.

[click]
Neural ODE의 t는 모델을 어떻게 정의하느냐에 따라 연속적인 깊이일 수도 있고, 실제 관측 시각일 수도 있습니다.

[click]
물리 시뮬레이션에서는 u(t_n)에서 u(t_n+1)로 갈 때 실제 물리 시간이 Δt만큼 흐릅니다.

[click]
아까 MeshGraphNets를 떠올려 보세요. G⁰에서 G^L까지 메시지 패싱을 거듭해 이웃의 이웃까지 메시지가 전달돼도, 모두 같은 물리 시각 t_n에서 일어난 일입니다. 천은 아직 움직이지 않았습니다.

[click]
마지막에 가속도로 위치를 바꿨을 때, 즉 메시 M^t_n이 M^t_n+1로 바뀔 때 비로소 물리 시간 한 스텝이 흘렀죠.

[click]
그럼 물리 상태에 모델 출력값을 더하는 식을 봤을 때, 그 값이 시간 미분인지 어떻게 구별할 수 있을까요? residual update를 배운다는 게 곧 물리적인 시간 미분을 배운다는 뜻일까요?
-->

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

<!--
주변과 온도 차이가 지금 20 K이고, 1분마다 그 차이가 절반으로 줄어드는 물체입니다. **지금 얼마나 빨리 식고 있나요?** 접선의 기울기는 분당 약 마이너스 13.9 K입니다. 이런 순간 변화율을 상태마다 주는 게 vector field입니다. 모델이 f_θ를 배웠다면 다음 상태는 ODE solver로 구합니다.

[click]
이번에는 **1분 뒤 온도 차이가 얼마인가요?** 곡선을 따라가면 10 K입니다. 현재 상태에서 정해진 시간 뒤의 상태로 바로 보내는 게 flow map입니다.

1분 내내 처음 기울기로 식지는 않습니다. 온도 차이가 줄면서 식는 속도도 느려지니까요. 실제로 1분 동안 바뀐 양은 마이너스 10 K입니다.

[click]
이걸 residual update로 써 보면, 모델 출력 M_θ는 1분이라는 유한한 시간 동안의 변화량입니다. 모델이 20에 마이너스 10을 더해서 답을 맞혔다면, 모델 출력의 단위는 K입니다. 이걸 곧바로 분당 몇 K라는 순간 변화율로 읽을 수는 없습니다. residual update가 꼭 시간 미분을 나타내는 건 아닙니다.
-->

---
section: Part 2 · Towards a Foundation Model
clicks: 2
---

# Autoregressive Rollout

<p class="subtitle">Using Predictions as Inputs</p>

<div class="ar-wrap"><DynRollout :step="$clicks" /></div>

<style>
.ar-wrap { margin-top: 40px; }
</style>

<!--
여기서는 관측한 세 장 u₀, u₁, u₂로 바로 다음 한 장 û₃를 예측합니다. 그다음에도 실제 관측값이 계속 들어온다고 가정하지 않겠습니다.

[click]
맨 앞 장을 빼고 방금 예측한 장을 맨 뒤에 넣습니다. 같은 모델에 이 세 장을 다시 주면 한 스텝 더 갈 수 있습니다. 이게 **autoregressive rollout**입니다.

[click]
점선 테두리를 따라가 보세요. 맨 오른쪽 û₆를 예측할 때는 입력 세 장이 모두 모델이 만든 값입니다. 한 번의 작은 오차도 다음 입력에 섞여 rollout 동안 쌓일 수 있기 때문에 장기 예측은 따로 평가해야 합니다.
-->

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

<!--
‘처음 보는 문제에서도 잘했다’는 말을 들으면 무엇이 달라졌는지부터 확인해야 합니다.

같은 원기둥 유동에서도 초기 속도장, Reynolds 수, 장애물 모양, 격자 간격을 바꿀 수 있습니다. 조건이 달라지면서 층류가 난류로 바뀔 수도 있습니다.

[click]
유체의 속도장에서 배운 걸 화학종의 농도 패턴, 즉 reaction–diffusion에 쓴다면 물리계 자체를 건너가는 **cross-system**입니다.

[click]
시뮬레이션으로 배운 모델에 실제 실험을 보여 주면 **sim-to-real**이고요. 이 구분들은 겹칠 수 있습니다. 앞으로 볼 결과마다 어떤 경계를 넘은 건지 짚어 보겠습니다. 오늘의 질문은 이겁니다. 하나의 모델이 서로 다른 물리계의 dynamics를 예측할 수 있을까요?
-->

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

<!--
첫째 줄은 유체가 움직이고, 둘째 줄은 음파가 퍼지고, 셋째 줄은 반응과 확산으로 농도 무늬가 바뀝니다. 지금은 Model A, B, C처럼 각자 전용 모델을 씁니다.

[click]
가운데 세 모델을 하나로 합쳐 보겠습니다. 물리량은 서로 달라도 과거 몇 장에서 다음 한 장을 예측한다는 문제를 공유할 수 있습니다. 이렇게 여러 물리계로 사전학습한 모델이 오늘 이야기하는 **physics foundation model**입니다.

[click]
진짜 시험대는 맨 아래 물음표 칸입니다. 학습에서 통째로 빼 둔 물리계를 가져왔을 때도 더 적은 데이터와 학습으로 잘 적응할 수 있을까요?
-->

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

<!--
여기서는 질문을 두 개로 나눠야 합니다. 첫째, 사전학습 때 이 종류의 물리계를 봤나요? 이미 본 계의 새 초기조건과, 물리계 전체를 사전학습에서 빼 둔 held-out system은 다릅니다.

[click]
둘째, 평가할 문제에 맞춰 가중치를 다시 바꿨나요? θ를 그대로 쓰면 **zero-shot**입니다.

[click]
추가 데이터로 가중치를 θ′로 조정하면 **fine-tuning**입니다. 그리고 실험의 첫 두 프레임을 입력으로 보여 줘도 가중치는 그대로일 수 있습니다. 잠시 뒤 실제 수조 결과를 볼 때 이 점이 중요합니다.

[click]
그 전에 입력부터 맞춰야 합니다. 2차원 온도는 한 점에 값 하나지만 3차원 속도는 방향별 값이 필요합니다. 3차원 압력은 다시 스칼라고요.

[click]
우선 물리량 자체가 다릅니다.

[click]
공간 차원도 2차원과 3차원으로 다릅니다.

[click]
해상도와 시간 스케일도 데이터마다 다릅니다.

[click]
이걸 한 모델이 어떻게 받을까요?
-->
