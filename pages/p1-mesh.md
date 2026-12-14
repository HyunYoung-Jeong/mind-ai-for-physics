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

<Src><a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a></Src>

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

<!--
같은 점에 연결된 두 이웃이 모두 이 점보다 10 K 높다고 해 보죠. Case A는 1 cm, Case B는 2 cm 떨어져 있습니다. 온도 차이는 같지만 거리당 변화는 각각 10 K/cm와 5 K/cm입니다.
- 그래서 메시에서는 값뿐 아니라 **점들 사이의 공간 관계**도 같이 알아야 합니다.

[click]
**MeshGraphNets**에서는 메시를 그래프 G = (V, E)로 옮깁니다. 먼저 꼭짓점, 즉 노드에는 물리량 q_i와 노드 종류 n_i를 담습니다.

[click]
연결선, 즉 엣지에는 두 점이 어느 방향으로 얼마나 떨어져 있는지, 상대 위치와 거리를 담습니다.

[click]
CylinderFlow에서는 노드마다 운동량과 노드 종류를 줍니다. 노드 종류는 유체, 벽, 입구, 출구입니다. 같은 운동량이라도 유체 내부인지, 벽이나 입구에 있는 점인지를 모델이 구별할 수 있습니다.
-->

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

<Src><a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a></Src>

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

<!--
원기둥 뒤의 한 점 i를 골랐습니다. 이 점에서 다음 상태를 예측하려면 이웃에게 어떤 정보를 받아야 할까요? 이웃은 i와 엣지로 연결된 점들입니다.

[click]
먼저 연결선 하나를 따라가 보죠. 양 끝점의 특징과 그 사이의 엣지 정보를 같이 넣어, 이웃이 보내는 **message** e′_ij를 계산합니다.

[click]
같은 계산을 모든 이웃에 대해 합니다. 이웃마다 메시지가 하나씩 들어옵니다.

[click]
들어오는 메시지를 모두 더한 뒤, 원래 그 점이 가지고 있던 특징과 함께 써서 새 특징 v′_i를 만듭니다. 실제로는 모든 점에서 이 계산이 동시에 일어납니다.

[click]
이게 한 번의 message passing입니다. 바로 옆 이웃까지의 정보가 들어왔습니다.

[click]
한 번 더 반복하면 이웃의 이웃 정보까지 옵니다.

[click]
세 번째에서 영역이 한 겹 더 넓어집니다. 이렇게 세 겹으로 넓어지는 동안에도 왼쪽 위의 **물리 시각 t_n은 그대로**입니다. L번의 message passing이 모두 한 물리 시간 스텝 안에서 일어납니다.
-->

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

<Src><a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a></Src>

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

<!--
천이 구에 닿거나 접히는 장면을 보겠습니다. 천을 따라가면 멀리 돌아가야 하는 두 점도 공간에서는 바로 맞닿을 수 있습니다.

[click]
Encoder는 현재 메시 M^t를 그래프로 바꿉니다. 회색 선은 원래 천의 연결, mesh-space edge이고, 빨간 선은 실제 공간에서 가까워져 접촉할 수 있는 점들을 잇는 world-space edge입니다.

[click]
Processor가 두 종류의 엣지 위에서 메시지를 L번 주고받습니다. 이 동안 시각은 계속 t입니다.

[click]
Decoder에서 파란 화살표로 나온 값은 각 점의 가속도입니다.

[click]
현재 위치와 이전 위치에 이 가속도를 반영해 다음 위치를 구하는 순간, 비로소 물리 시간이 한 칸 갑니다.

[click]
새 상태 M^{t+1}에서 이 과정을 다시 시작하면, 한 스텝씩 학습한 모델로 천이 움직이는 전체 궤적을 만들 수 있습니다. 이걸 iterative rollout이라고 합니다.
-->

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

<Src><a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a> · <a href="https://sites.google.com/view/meshgraphnets" target="_blank">MeshGraphNets project page</a></Src>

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

<!--
원기둥 유동에선 메시 자체가 고정된 삼각형 메시입니다. 입력은 운동량과 노드 종류이고, 다음 시각으로 넘겨야 할 물리량은 운동량입니다.

[click]
모델은 운동량의 시간 변화율과 압력을 출력합니다. 변화율은 시간 간격 Δt만큼 적분해 운동량을 갱신하고, 압력은 출력에서 바로 읽습니다.

[click]
갱신한 운동량을 다음 입력에 다시 넣으면 지금 같은 영상이 나옵니다. 색은 가로 방향 속도입니다. 원기둥 뒤에서 와류가 번갈아 떨어져 하류로 이동하는 모습을 봐 주세요.

[click]
이 실험에서 같은 8코어 CPU로 한 스텝 전체를 비교하면 COMSOL은 820 ms, MeshGraphNets는 그래프 구성까지 포함해 168 ms입니다. 약 4.9배 차이입니다.
-->

---
section: Part 1 · Towards Faster Simulation
clicks: 1
---

# MeshGraphNets

<p class="subtitle">SphereDynamic</p>

<div class="sd">
  <ClickVideo src="/figures/part-i/spheredynamic.mp4" poster="/figures/part-i/spheredynamic_first.png" :play="$clicks >= 1" />
  <div class="sd-cap">A cloth interacting with a moving sphere · Ground truth vs. prediction with learned remeshing</div>
</div>

<Src><a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a> · <a href="https://sites.google.com/view/meshgraphnets" target="_blank">MeshGraphNets project page</a></Src>

<style>
.sd { display: flex; flex-direction: column; align-items: center; gap: 6px; margin-top: 10px; }
.sd video { width: 640px; height: 360px; display: block; border: 1px solid var(--rule); background: #fff; }
.sd-cap { font-size: 14px; font-weight: 700; color: var(--navy); }
</style>

<!--
같은 모델 구조를 이번엔 천에 적용한 예입니다. 앞에서 본 SphereDynamic, 공이 천과 부딪히는 문제입니다. 왼쪽이 실제 시뮬레이션, 오른쪽이 MeshGraphNets 예측입니다.

[click]
영상을 재생하겠습니다. 공이 천을 밀어내면서 천이 접히고 펄럭이는 모습을 양쪽에서 비교해 보세요. 오른쪽은 메시를 고정하지 않고, 주름이 생기는 곳에서 메시를 더 촘촘하게 나누는 remeshing까지 모델이 학습해서 수행합니다.
-->

---
section: Part 1 · Towards Faster Simulation
---

# Scientific Machine Learning

<p class="subtitle">Comparison of Methodologies</p>

<table class="ptab cm-tab">
  <thead><tr><th></th><th>PINN</th><th>FNO</th><th>MeshGraphNets</th></tr></thead>
  <tbody>
    <tr class="eqrow"><td>Model</td><td><Tex e="u_\theta(t,x)" /></td><td><Tex e="\mathcal G_\theta(a)" /></td><td><Tex e="M^t\rightarrow M^{t+1}" /></td></tr>
    <tr><td>Input</td><td>Coordinates</td><td>Input function</td><td>Mesh state</td></tr>
    <tr><td>Output</td><td>Solution value</td><td>Solution function</td><td>State derivatives and auxiliary fields</td></tr>
    <tr><td>Physics</td><td>PDE residual</td><td>Simulation data and operator structure</td><td>Mesh connectivity and geometry</td></tr>
    <tr><td>Learning target</td><td>Single solution</td><td>Solution operator</td><td>Dynamics on a mesh</td></tr>
    <tr><td>Prediction</td><td>Coordinate query</td><td>Operator evaluation</td><td>Iterative rollout</td></tr>
  </tbody>
</table>

<style>
.cm-tab { font-size: 16.5px; margin-top: 10px; table-layout: fixed; }
.cm-tab th { font-size: 16px; }
.cm-tab td { padding: 7px 10px; }
.cm-tab td:first-child, .cm-tab th:first-child { width: 150px; color: var(--navy); font-weight: 600; }
.cm-tab tr.eqrow td:not(:first-child) { font-size: 18px; }
</style>

<!--
세 방법을 구분할 때는 **학습한 모델에 다음번에 뭘 넣을 수 있나**를 생각해 보시면 됩니다. 표의 Input 줄입니다.
- PINN에는 좌표를 넣습니다. 이미 풀어 놓은 한 문제에서 원하는 지점의 값을 꺼냅니다.
- FNO에는 새로운 입력 함수, 예를 들어 새 초기 분포를 넣습니다. 같은 모델로 해 함수 전체를 한 번에 받습니다.
- MeshGraphNets에는 현재 메시 상태를 넣습니다. 상태를 갱신하고 그 결과를 다시 넣어서 미래로 진행합니다.

이 중 두 번째, FNO처럼 입력과 출력이 모두 장인 문제를 광소자에서도 볼 수 있습니다.
-->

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

<Src><a href="https://proceedings.neurips.cc/paper_files/paper/2022/hash/5ddfb189c022a317ff1c72e6639079de-Abstract.html" target="_blank">Gu et al., NeurIPS 2022</a></Src>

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

<!--
광소자를 설계할 때는 소자 모양을 조금씩 바꿔 가며 빛이 어디로 가는지 확인하고 싶습니다. NeurOLight는 소자 구조와 파장, 광원 조건을 받아 내부 전자기장을 예측합니다. 위 그림에서 강조한 왼쪽이 입력, 오른쪽이 예측한 장입니다.
- 아래 두 줄은 같은 소자에서 자기장의 실수부를 비교한 겁니다. 위가 NeurOLight 예측, 아래가 수치해, Ground Truth입니다. 밝고 어두운 간섭무늬가 어디에서 겹치는지 보시면 됩니다.
- 이런 모델을 쓰면 많은 설계 후보를 빠르게 살펴볼 수 있습니다. 반대로 광소자가 이 계산을 도와줄 수도 있을까요?
-->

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

<Src><a href="https://doi.org/10.1038/s41467-025-59847-3" target="_blank">Tang et al., Nat. Commun. 2025</a></Src>

<style>
.w-sci { color: var(--c-learned); font-weight: 700; } .w-dev { color: var(--blue); font-weight: 700; }
.one { display: grid; grid-template-columns: 45% 55%; gap: 20px; align-items: start; margin-top: 18px; }
.one .col { display: flex; flex-direction: column; gap: 6px; }
.exp { border: 2.5px solid var(--c-focus); border-radius: 4px; padding: 3px; }
.exp img { width: 100%; display: block; }
.one-key { position: absolute; left: 40px; bottom: 42px; font-size: 22px; }
</style>

<!--
이번에는 **빛으로 neural operator를 계산**하려는 연구입니다. 왼쪽 Architecture에서 강조한 두 경로, 실공간과 Fourier 공간을 나란히 처리하는 구조가 앞의 FNO와 닮았죠.
- 오른쪽 사진은 그중 Fourier 경로의 회절 커널 하나를 구현하고 시험한 장치입니다. 사진이 보여 주는 실험 범위는 여기까지입니다.
- 방금은 AI가 광소자 설계를 도왔고, 이번에는 광소자가 AI 연산을 맡았습니다.
-->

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

<Src><a href="https://docs.nvidia.com/physicsnemo/26.11/physicsnemo/examples_index.html" target="_blank">NVIDIA PhysicsNeMo</a> · <a href="https://openreview.net/forum?id=roNqYL0_XP" target="_blank">Pfaff et al., ICLR 2021</a></Src>

<style>
.pn-def { font-size: 19px; margin: 16px 0 26px; }
.pn3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; align-items: start; }
.pn3 .col { display: flex; flex-direction: column; align-items: center; gap: 6px; }
.pn3 img { height: 230px; max-width: 100%; object-fit: contain; }
.pn3 .mgw { height: 230px; display: flex; align-items: center; }
.pn3 .mgw img { height: auto; width: 100%; }
.pn3 .figcap { font-size: 16px; color: var(--fg); font-weight: 600; }
</style>

<!--
앞에서 보신 방법들을 직접 써 볼 수 있는 도구도 있습니다. NVIDIA PhysicsNeMo는 물리 AI 모델을 개발하고 배포하는 PyTorch 기반 오픈소스 프레임워크입니다.
- 왼쪽부터 윗벽을 움직였을 때의 유동, 다공성 물질 안의 압력, 원기둥 뒤의 와류입니다. 각각 PINN, FNO, MeshGraphNet으로 다루는 문제입니다.
- 그러면 실제 반도체 설계에서는 이 도구를 계산의 어느 부분에 썼을까요?
-->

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

<Src><a href="https://semiconductor.samsung.com/news-events/tech-blog/samsung-showcases-ai-driven-semiconductor-engineering-research-and-collaboration-with-nvidia-at-nvidia-ai-day-seoul-2026/" target="_blank">Samsung Semiconductor</a></Src>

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

<!--
삼성전자와 NVIDIA가 소개한 사례입니다. 칩 안의 미세 배선과 여러 재료를 하나하나 구분해서 계산하면 격자가 아주 많아집니다.
- 그래서 합성 레이아웃으로 작은 영역의 복잡한 구조를 보고, 그 영역이 전체적으로 열을 얼마나 잘 전달하는지 PhysicsNeMo 기반 AI로 예측합니다. 이 **유효 열전도도**를 더 큰 셀에 넣고 칩 전체의 열전달을 계산합니다. 그림 아래 흐름이 이 세 단계입니다.
- 발표된 시간은 약 18시간과 41초입니다. 왼쪽은 약 10억 개의 복셀과 32코어 CPU, 오른쪽은 약 100만 개의 셀과 Hopper GPU 한 대입니다. 격자 규모와 하드웨어가 함께 바뀐 결과입니다.
- 오른쪽 끝 99.17%도 범위를 짚고 넘어가겠습니다. 이 숫자는 **수직 방향 유효 열전도도**의 정확도입니다.
-->
