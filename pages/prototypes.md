---
layout: section
heading: "V. Walrus: A Cross-Domain Foundation Model"
band: green
---

<div class="sec-q">One model, many physical systems:<br>what does it predict, and how does it compute one step?</div>

<div class="three5">
  <div><b>The task</b><span>predict the next field from recent frames, across 19 simulation scenarios</span></div>
  <div><b>One step</b><span>past fields → patch tokens → attention in time and space → change on the grid</span></div>
  <div><b>The results</b><span>one-step accuracy, rollout stability, transfer after fine-tuning</span></div>
</div>

<style>
.sec-q { font-size: 24px; font-weight: 700; color: var(--navy); line-height: 1.4; margin: 30px 0 30px; }
.three5 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.three5 > div { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px; font-size: 15.5px; }
.three5 b { color: var(--blue); font-size: 17px; }
</style>

<!--
Part V에서는 cross-domain physics foundation model인 Walrus를 봅니다. 무엇을 예측하는지, 한 스텝을 어떻게 계산하는지, 결과가 어떤지를 차례로 봅니다.
-->

---
section: V · Walrus
clicks: 2
---

# Walrus · A Cross-Domain Physics Foundation Model

<p class="subtitle">One prediction task across 19 simulation scenarios</p>

<div class="wfigs">
  <figure><div class="pair17"><img src="/figures/walrus-shear.png" alt="shear flow tracer"><div class="blank17">?</div></div><figcaption>shear flow · tracer concentration</figcaption></figure>
  <figure><img src="/figures/walrus-mhd.png" alt="MHD turbulence density"><figcaption>MHD turbulence · density</figcaption></figure>
  <figure><img src="/figures/walrus-grayscott.png" alt="Gray–Scott concentration A"><figcaption>Gray–Scott · species A</figcaption></figure>
  <figure><div class="pair17"><img src="/figures/walrus-maze.png" alt="acoustic pressure in a maze"><div v-if="$clicks >= 1" class="blank17">?</div></div><figcaption>acoustics in a maze · pressure</figcaption></figure>
</div>

<div v-if="$clicks === 0" class="qframe mt-4">Shear flow: the last frame is hidden, so the blank needs a <b>concentration</b> field. Part I asked whether one model could serve several systems.</div>
<div v-if="$clicks === 1" class="qframe mt-4">Hide the last frame of the maze too: what has to go in this blank?</div>
<div v-if="$clicks >= 2" class="task17 mt-4">
  <div class="flow17"><span class="c-field">recent frames</span> → <span class="mdl17">Walrus · 1.3B parameters</span> → <span class="c-learned">the next spatial field</span></div>
  <div class="facts17">Different variables, different equations, one shared task, pretrained on <b>19 continuum-dynamics scenarios</b>. One frame can hold several fields observed at one time; the colors show one of them.</div>
</div>

<Src badge="paper figure">McCabe et al. 2026 (Walrus), arXiv 2511.15684v2, Figs. 16, 35, 26, 22 (reference simulations), §§2–3</Src>

<style>
.wfigs { display: grid; grid-template-columns: 1.6fr 1fr 1fr 1.6fr; gap: 14px; align-items: end; }
.wfigs figure { margin: 0; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.wfigs img { height: 150px; width: auto; max-width: 100%; object-fit: contain; border: 1px solid var(--rule); }
.wfigs figcaption { font-size: 13.5px; color: var(--fg-muted); text-align: center; }
.pair17 { display: flex; gap: 6px; align-items: center; }
.pair17 img { max-width: 150px; }
.blank17 { width: 70px; height: 150px; display: grid; place-items: center; border: 2px dashed var(--c-learned); color: var(--c-learned); font-size: 30px; font-weight: 700; border-radius: 3px; }
.task17 { display: flex; flex-direction: column; gap: 8px; }
.flow17 { font-size: 18px; display: flex; gap: 10px; align-items: center; }
.mdl17 { border: 1.5px solid var(--c-learned); color: var(--c-learned); border-radius: 4px; padding: 2px 10px; font-weight: 700; }
.facts17 { font-size: 15px; line-height: 1.5; }
</style>

<!--
1d에서 던진 질문을 네 시뮬레이션으로 다시 꺼냅니다. 전단류에서는 흐름을 따라가는 추적 물질의 농도, MHD 난류에서는 밀도, Gray–Scott 반응확산에서는 화학종 A의 농도, 미로에서는 음압을 읽습니다. 전단류의 마지막 프레임을 가립니다. "여기서는 빈칸에 농도장을 채워야 합니다."

[click] "오른쪽 미로에서 마지막 장을 가리면 무엇을 채워야 할까요?"

[click] "변수도 방정식도 다르지만, 네 경우 모두 최근 몇 장을 보고 다음 순간의 공간 분포를 예측할 수 있습니다. Walrus는 연속체 동역학 19개 시나리오로 이 공통 과제를 사전학습한 13억 파라미터 모델입니다. 이제 빈칸 한 장이 어떻게 계산되는지 보겠습니다." 프레임 하나에는 한 시각에 관측한 여러 물리장이 함께 들어갈 수 있고, 화면의 색은 그중 한 물리량을 나타냅니다.
-->

---
section: V · Walrus
clicks: 3
---

# Walrus · From Observed Fields to the Next Frame

<p class="subtitle">How Does Walrus Predict One Step?</p>

<div v-if="$clicks === 0" class="full18"><img src="/figures/part-v/walrus_fig1.png" alt="Walrus Figure 1: full architecture"></div>
<div v-else>
  <FigFocus src="/figures/part-v/walrus_fig1_path.png" alt="Walrus Figure 1, bottom path: past fields to patch tokens, temporal and spatial attention, unpatching, residual addition" :aspect="2019/597"
    :boxes="[
      { x: 2, y: 15, w: 42, h: 83, at: 1, label: '① past frames Uₜ → patch tokens', below: true },
      { x: 45, y: 17, w: 39, h: 76, at: 2, label: '② attention ×L → change Δû on the grid', below: true },
      { x: 21.5, y: 88, w: 64, h: 11, at: 3, label: '③ last frame uₜ, carried along' },
      { x: 84, y: 30, w: 15.5, h: 56, at: 3, label: 'ûₜ₊Δₜ' },
    ]" />
  <div class="cap18">
    <span v-if="$clicks === 1">The encoder turns the physical quantities in each small spatial region of each frame into one feature vector, a <b>patch token</b>. Adaptive-compute tokenization sets the compression to the input resolution, keeping tokens per frame manageable.</span>
    <span v-else-if="$clicks === 2"><span style="color: #c8701e"><b>Temporal causal attention</b></span> and <span style="color: #2b86b8"><b>spatial parallel attention</b></span>, repeated L times, update each token; the decoder maps tokens back to the grid and restores the physical scale. Dye example: where will the concentration rise or fall, and by how much?</span>
    <span v-else class="eq18"><Tex e="\hat u_{t+\Delta t}=\underbrace{u_t}_{\text{last frame}}+\underbrace{M_\theta(U_t)}_{\text{predicted change}}" /></span>
  </div>
</div>

<Src badge="paper figure">McCabe et al. 2026 (Walrus), arXiv 2511.15684v2, Fig. 1 (p. 3), Eq. (1); history 6 frames in 2D, 3 in 3D (Table 3)</Src>

<style>
.full18 { display: flex; justify-content: center; }
.full18 img { height: 390px; width: auto; }
.cap18 { font-size: 15px; line-height: 1.55; margin-top: 30px; min-height: 60px; }
.eq18 { font-size: 22px; display: block; text-align: center; }
</style>

<!--
원 논문 Fig. 1 전체 구조입니다. 과거 프레임에서 시작한 예측 경로와 마지막 프레임을 가져오는 경로가 오른쪽 덧셈에서 만납니다.

[click] 아래쪽 가로 경로를 확대합니다. 과거 프레임 → 패치 토큰. 왼쪽의 포개진 장에서 마지막 시각의 장 u_t를 짚고, 묶음 전체에 U_t라고 붙입니다. 인코더는 각 프레임의 작은 공간 영역에 들어 있는 물리량을 특징 벡터 하나, 즉 패치 토큰으로 바꿉니다. Adaptive-compute tokenization은 입력 해상도에 맞춰 압축률을 조절해 프레임당 처리할 토큰 수를 관리합니다.

[click] 토큰 → 격자 위의 변화량. 가운데의 주황색 Temporal Causal Attention과 파란색 Spatial Parallel Attention을 차례로 짚습니다. 두 연산을 반복해 각 토큰의 특징을 갱신하고, 디코더가 이를 원래 격자로 되돌립니다. 물리량의 스케일까지 복원한 지점, 즉 오른쪽 덧셈 바로 앞이 Δû_{t+Δt}입니다. 염료 예로 보면 "어느 위치에서 농도가 얼마나 늘거나 줄 것인가?"에 해당합니다.

[click] 마지막 장 + 변화량 → 다음 장. 맨 아래의 긴 Full Residual Connection을 따라 u_t를 덧셈 기호까지 옮깁니다. 두 화살표가 만나는 순간에 식과 오른쪽의 예측 프레임을 공개합니다.
"지금 보이는 유체의 상태는 이미 알고 있습니다. 학습할 때는 연속한 두 실제 장을 빼서 각 위치가 얼마나 변했는지 알려줍니다. 추론할 때는 Walrus가 예측한 변화량을 마지막 장에 더합니다. 가운데 두 블록은 그 변화량을 계산할 때 어디에서 정보를 가져올까요?"
발표자 노트: 기본 입력 이력은 2D 6장, 3D 3장(Table 3). 학습 목표는 Δu_{t+Δt} = u_{t+Δt} − u_t이며, Eq. 4에서는 물리량마다 예측 오차의 L1 크기를 이력 안에서 계산한 변화량의 RMS로 나눠 평균합니다.
-->

---
section: V · Walrus
clicks: 5
---

# Walrus · Temporal and Spatial Attention

<p class="subtitle">What Can One Patch Learn Across Time and Space?</p>

<div v-if="$clicks < 5" class="grid gap-5 items-start" :style="{ gridTemplateColumns: $clicks >= 4 ? '1fr' : '1fr 330px' }">
  <div>
    <WalrusAttention />
    <div class="lg19"><span class="sw sel" /> selected patch · color = tokens the selected patch can attend to <span class="muted">(schematic reach, not learned weights)</span></div>
    <div class="cap19">
      <span v-if="$clicks === 0">The dye drifting right (Part I), three consecutive frames with one patch grid. Selected: the patch the blob's leading edge just reached.</span>
      <span v-else-if="$clicks === 1"><b style="color: #c8701e">Temporal</b>: the <b>same position</b> in this and earlier frames. Clear two frames ago, darkening just now.</span>
      <span v-else-if="$clicks === 2">Causal: select the same position one frame earlier, and the later frame stays dark.</span>
      <span v-else-if="$clicks === 3"><b style="color: #2b86b8">Spatial</b>: <b>every patch of that frame</b>: the dense center to the left, the clear region to the right.</span>
      <span v-else>Both, repeated ×L blocks (like message passing in MeshGraphNet). One pass through the model gives the field <b>one step</b> later.</span>
    </div>
  </div>
  <FigFocus v-if="$clicks < 4" src="/figures/part-v/walrus_fig1_attention.png" alt="Walrus Figure 1, temporal and spatial attention panels" :aspect="990/595"
    :boxes="[{ x: 0, y: 0, w: 50, h: 100, at: [1, 2] }, { x: 50, y: 0, w: 50, h: 100, at: 3 }]" />
</div>
<div v-else class="grid grid-cols-[440px_1fr] gap-6 items-center">
  <img src="/figures/part-v/walrus_fig12.png" alt="Walrus Figure 12: rollout error vs number of input frames on linear advection without velocity" style="width: 440px">
  <div class="r19">
    <div class="qframe">Hide the velocity and give one snapshot of the blob: can you tell where it goes next? With the frame before as well?</div>
    <div>2D linear advection, velocity left out of the input; only the history length τ changes. Avg VRMSE over steps 10–30 (lower is better):</div>
    <div class="num19">τ = 1: <b>1.269</b> · τ = 2: <b class="c-learned">0.186</b> · τ = 6: 0.183</div>
    <div class="muted">The displacement between two frames gives the direction and speed.</div>
  </div>
</div>

<Src :badge="$clicks < 5 ? ['paper figure', 'schematic (frames)'] : 'paper figure'">McCabe et al. 2026 (Walrus), arXiv 2511.15684v2, Fig. 1 (attention panels), App. B.3, Fig. 10; App. E, Figs. 11–12 · frames: exact advection–diffusion field</Src>

<style>
.lg19 { font-size: 12.5px; color: var(--fg-muted); margin-top: 8px; display: flex; align-items: center; gap: 6px; }
.sw.sel { display: inline-block; width: 12px; height: 12px; border: 2.5px solid #111; }
.cap19 { font-size: 15px; line-height: 1.5; margin-top: 10px; min-height: 48px; }
.r19 { display: flex; flex-direction: column; gap: 12px; font-size: 15px; line-height: 1.5; }
.num19 { font-size: 18px; }
</style>

<!--
1b의 오른쪽으로 흐르는 염료를 다시 씁니다. 연속한 세 프레임에 같은 패치 격자를 얹고 왼쪽부터 시간순으로 놓았습니다. 마지막 프레임에서 얼룩의 앞쪽 가장자리가 닿은 패치 하나를 테두리로 표시했습니다. 세 프레임은 참조 범위를 보여주는 모식도입니다. 오른쪽은 원 논문 Fig. 1의 두 attention 패널이고, 원 그림과 같은 주황·파랑을 시간·공간에 씁니다.

[click] Temporal attention: 주황색 패널과 세 프레임의 동일한 위치를 밝힙니다. "여기는 두 프레임 전에는 맑았고 바로 전부터 짙어졌습니다. 이 위치의 토큰은 자기 시각과 그 이전의 같은 위치에서 정보를 모읍니다."

[click] 선택을 가운데 프레임으로 잠시 옮기면 마지막 프레임은 어둡게 남습니다(causal).

[click] Spatial attention: 마지막 프레임의 같은 패치로 돌아옵니다. 파란색 패널과 그 프레임의 모든 패치를 밝힙니다. "이제 왼쪽의 진한 중심과 오른쪽의 맑은 영역도 참조할 수 있습니다. 각 위치가 앞 단계에서 얻은 시간 정보를 같은 시각의 다른 위치와 나눕니다."

[click] 두 연산을 합치면: 시간·공간 패널을 Figure 1 아래쪽의 ×L에 대응시킨 뒤 출력 프레임 한 장을 엽니다. "9장의 메시지 전달처럼 블록을 반복할 때마다 특징이 바뀝니다. 전체 모델을 한 번 통과해 얻는 예측은 한 스텝 뒤의 장입니다."

[click] 왜 과거를 줄까? "유속을 가리고 이 얼룩 한 장만 주면 다음 위치를 정할 수 있을까요? 한 장 전의 위치까지 보이면요?" 논문은 2D 선형 이류에서 속도를 입력에서 생략하고, Walrus에 주는 이력 길이 τ를 바꾸었습니다. 같은 Walrus의 1장과 2장 막대를 먼저 가리킵니다. 10–30스텝 평균 VRMSE(낮을수록 정확)는 1장에서 1.269, 2장에서 0.186, 6장에서 0.183입니다. 이 문제에서는 두 관측 사이의 변위가 이동 방향과 속력의 단서를 줍니다. 가로축에서 바꾼 조건은 입력 프레임 수입니다.
발표자 노트: 공간 패널의 Parallel은 spatial attention과 MLP가 병렬로 계산된다는 뜻입니다. 한 processor 블록 안에서는 temporal attention 다음에 spatial 처리를 수행합니다. 각 head에서는 선택한 토큰의 query와 참조할 토큰들의 key로 가중치를 구해 각 value를 가중합합니다. 시간 패널에서는 같은 위치의 이력에, 공간 패널에서는 같은 시각의 전체 격자에 이 계산을 적용합니다. 격자의 강조색은 참조 가능한 범위이며, 실제 가중치는 입력과 head에 따라 달라집니다.
-->

---
section: V · Walrus
clicks: 5
---

# Walrus · Forecast Accuracy, Stability, and Transfer

<p class="subtitle">How Well Does Walrus Predict, Roll Out, and Transfer?</p>

<div class="win19">
  <template v-if="$clicks === 0">
    <div class="fbx">u<sub>t−Δt</sub></div><div class="fbx">u<sub>t</sub></div><span class="arr">→ model →</span><div class="fbx pred">û<sub>t+Δt</sub></div>
  </template>
  <template v-else>
    <div class="fbx gone">u<sub>t−Δt</sub></div><div class="fbx">u<sub>t</sub></div><div class="fbx pred">û<sub>t+Δt</sub></div><span class="arr">→ model →</span><div class="fbx blank">?</div>
  </template>
  <div class="leg">solid = observed · dashed = predicted · history of 2 frames shown</div>
</div>
<div v-if="$clicks === 1" class="qframe mt-3">Filling the next blank: who made the most recent frame in the window? Applying the same model again is an <b>autoregressive rollout</b>.</div>

<table v-if="$clicks >= 2" class="t19"><tbody>
  <tr><th>evaluation</th><th>what to read</th><th>Walrus</th></tr>
  <tr><td>one-step</td><td>Table 1, Shear Flow: true past → the very next frame</td><td><b>0.0012</b></td></tr>
  <tr v-if="$clicks >= 3"><td>rollout</td><td>same row: average over steps 1–20 / 21–60, fed its own predictions</td><td><b>0.0146</b> / <b>0.0810</b></td></tr>
  <tr v-if="$clicks >= 4"><td>transfer</td><td>Fig. 4, PoolBoil-Subcooled: each model fine-tuned on new boiling data, one-step</td><td><b class="c-learned">0.0618</b> <span class="muted">vs. Poseidon-L 0.0829</span></td></tr>
</tbody></table>
<div v-if="$clicks === 3" class="lbl mt-2">Patch jittering shifts the patch start every step and undoes it on output, so grid-shaped errors don't pile up in long rollouts.</div>
<div v-if="$clicks >= 5" class="qframe mt-3">So far the answer was the simulator's next frame. Now feed two frames from a real tank: when simulation and experiment grow at different rates, which will the model follow?</div>

<Src badge="paper values">McCabe et al. 2026 (Walrus), arXiv 2511.15684v2, Table 1 (p. 7), Fig. 4 and §5.1 (p. 6) · VRMSE = √(MSE / variance of the reference), lower is better</Src>

<style>
.win19 { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin-top: 6px; }
.fbx { width: 90px; height: 70px; display: flex; align-items: center; justify-content: center; border: 2px solid var(--c-field); border-radius: 4px; font-size: 18px; color: var(--c-field); background: #eef6f6; }
.fbx.pred { border-style: dashed; border-color: var(--c-learned); color: var(--c-learned); background: #f9eef6; }
.fbx.gone { opacity: 0.25; }
.fbx.blank { border: 2px dashed var(--c-focus); color: var(--c-focus); background: #fff; font-size: 26px; font-weight: 700; }
.arr { color: var(--fg-muted); font-size: 15px; }
.leg { width: 100%; font-size: 12.5px; color: var(--fg-muted); }
.t19 { width: 100%; border-collapse: collapse; font-size: 15px; margin-top: 14px; }
.t19 th { text-align: left; color: var(--blue); border-bottom: 2px solid var(--navy); padding: 4px 8px; font-size: 13.5px; }
.t19 td { border-bottom: 1px solid var(--rule); padding: 7px 8px; }
.t19 td:first-child { font-weight: 700; width: 110px; }
.t19 td:last-child { width: 230px; }
</style>

<!--
18장에서 계산한 û_{t+Δt}를 점선 테두리로 가져옵니다. 과거 관측은 실선입니다.

[click] 한 칸 밀기: 가장 오래된 프레임을 빼고 예측을 창 끝에 넣은 뒤 "이제 오른쪽 빈칸을 채울 때 가장 최근에 본 장은 누가 만들었나요?"라고 묻습니다. 답을 듣고 같은 모델을 다시 적용합니다. 이력 두 장으로 그리면 창은 (u_{t−Δt}, u_t)에서 (u_t, û_{t+Δt})로 바뀝니다. 이 동작이 autoregressive rollout입니다.

[click] 한 스텝 예측: Table 1의 Shear Flow 한 행에서 Walrus의 one-step VRMSE 0.0012를 먼저 엽니다. 실제 과거를 주고 바로 다음 장을 맞힌 오차입니다.

[click] 긴 rollout: 같은 행의 1–20스텝 평균 0.0146, 21–60스텝 평균 0.0810을 차례로 엽니다. 둘 다 초기 이력에서 출발해 자기 예측을 되먹인 궤적의 구간 평균입니다. Patch jittering은 스텝마다 패치 시작 위치를 옮기고 복원할 때 되돌려, 긴 rollout에 격자무늬 오차가 쌓이는 것을 줄입니다.

[click] 새 과제로의 전이: Fig. 4의 PoolBoil-Subcooled 행. 각 모델을 새 비등 시뮬레이션 데이터에 미세조정한 뒤 첫 열의 한 스텝 오차를 비교합니다. 빨간 Walrus 막대는 0.0618, 파란 Poseidon-L 막대는 0.0829입니다.
발표자 노트: VRMSE는 MSE를 참조장의 분산으로 나눈 뒤 제곱근을 취한 값이고 작을수록 기준해와 가깝습니다. Table 1은 사전학습 시나리오에서의 평가, Fig. 4는 다운스트림 미세조정 평가입니다. 이후 21장의 수조 실험은 실제 관측 두 장에서 시작해 자기 예측을 되먹이고, 24장의 Sparse Probes는 평가 시각마다 실제 과거 여섯 장을 다시 넣습니다.

[click] 20장으로 넘기는 말: "지금까지 정답은 시뮬레이터가 만든 다음 장이었습니다. 이제 실제 수조에서 찍은 두 장을 넣어 봅시다. 시뮬레이션과 실험에서 혼합층이 서로 다른 속도로 자랄 때, 모델은 어느 쪽을 따라갈까요?"
-->

---
layout: section
heading: "VI. Evidence of Physics Learning"
band: brown
---

<div class="sec-subtitle">Can SciML Actually Learn Physics?</div>

<div class="sec-q">Accurate prediction is evidence of successful modeling.<br>Is it also evidence of <span class="c-focus">physical understanding</span>?</div>

<div class="three">
  <div><b>Behavior</b><span>Does it predict an unfamiliar tank?</span><em>Emergent Transfer · next</em></div>
  <div><b>Intervention</b><span>Can an internal direction create or remove vortices?</span><em>Physics Steering · then</em></div>
  <div><b>Representation</b><span>Does one feature keep its meaning?</span><em>Sparse Probes · then</em></div>
</div>

<style>
.sec-q { font-size: 24px; font-weight: 700; color: var(--navy); line-height: 1.4; margin: 18px 0 34px; }
.three { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.three > div { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 12px 14px; display: flex; flex-direction: column; gap: 6px; font-size: 16px; }
.three b { color: var(--blue); font-size: 17px; }
.three em { margin-top: auto; font-style: normal; font-size: 12px; color: var(--fg-muted); }
</style>

<!--
지금까지 Walrus가 잘 예측한다는 것을 봤습니다. 정확한 예측은 모델링이 성공했다는 증거입니다. 그런데 물리를 이해했다는 증거이기도 할까요? 세 가지 종류의 증거로 나눠 묻겠습니다: 행동, 개입, 표현.
-->

---
section: VI · Behavior
clicks: 3
---

# Walrus · Transfer to a Rayleigh–Taylor Experiment

<p class="subtitle">Which Growth Rate Would You Bet On?</p>

<div class="crumbs"><span class="on">behavior</span><span>intervention</span><span>representation</span></div>

<div class="grid grid-cols-[260px_1fr] gap-8 items-start">
<div>
  <RtiTank :w="210" />
  <div class="lbl muted mt-1">Rayleigh–Taylor instability: heavy fluid on top; the mixed layer <span class="c-focus">h(t)</span> grows.</div>
</div>
<div>
  <div v-if="$clicks === 1" class="paper-fig" style="width: 470px"><img src="/figures/et-fig7.png" alt="Fig. 7: DNS vs experimental initial conditions"></div>
  <div v-if="$clicks >= 2">
    <AlphaBets style="width: 100%; height: auto" />
    <div v-if="$clicks >= 3" class="qframe mt-2">A model fine-tuned only on simulations gets the tank's first two frames. Which band does its late-time α enter?</div>
  </div>
</div>
</div>

<Src :badge="$clicks === 1 ? 'paper figure' : 'schematic'">Mukhopadhyay et al. 2026, arXiv 2606.01470v2 · Fig. 7 · bands = literature values quoted in its abstract</Src>

<!--
투명한 수조에서 무거운 유체를 위에, 가벼운 유체를 아래에 두고 칸막이를 뺍니다. 경계가 흔들리면 가벼운 유체는 솟고 무거운 유체는 파고들어, 뒤섞인 층 h(t)가 두꺼워집니다. 이것이 Rayleigh–Taylor instability입니다.

[click] 논문 Fig. 7. 왼쪽은 이상화된 DNS의 초기 경계로 짧은 파장의 작은 교란입니다. 오른쪽은 칸막이를 뺀 실제 수조로, 칸막이가 남긴 큰 규모 구조가 있습니다.

[click] 혼합층이 얼마나 빨리 자라는지는 무차원 성장계수 α로 잽니다. 문헌에서 이상화된 시뮬레이션은 약 0.02–0.03, 실제 수조는 약 0.06–0.07로, 대략 세 배 차이가 납니다. 이 세 배는 이 논문이 측정한 비율이 아니라 문헌값입니다.

[click] 질문: RTI를 시뮬레이션으로만 배운 모델에 수조의 첫 두 장을 주면, 이후 어느 띠로 들어갈까요? 손을 들어 봅시다. A, 시뮬레이션 쪽? B, 수조 쪽?
-->

---
section: VI · Behavior
clicks: 6
---

# Walrus · Simulated and Experimental Growth Rates

<p class="subtitle">One Model, Two Initial Histories</p>

<div class="crumbs"><span class="on">behavior</span><span>intervention</span><span>representation</span></div>

<div v-if="$clicks >= 3" class="summary is-context">
  trained: no RTI → 10 DNS slices &nbsp;·&nbsp; given: 2 DNS | 2 tank frames, then rollout &nbsp;·&nbsp; measured: <Tex e="\alpha=\dot h^2/(8A_t g h)" />
</div>

<div v-else class="cards">
  <div class="card">
    <div class="hd">what was trained</div>
    <div>Walrus pretrained <b>without RTI</b> → fine-tuned on 10 slices of <b>one</b> 3D DNS run</div>
    <div class="muted lbl">then weights fixed for (a) and (b)</div>
  </div>
  <div class="card" v-if="$clicks >= 1">
    <div class="hd">what was given</div>
    <div class="row"><span class="tag">(a)</span><i class="cell tr" /><i class="cell tr" /><i v-for="j in 4" :key="j" class="cell pr" /><span class="lbl muted">&nbsp;DNS start</span></div>
    <div class="row"><span class="tag">(b)</span><i class="cell tr ex" /><i class="cell tr ex" /><i v-for="j in 4" :key="j" class="cell pr" /><span class="lbl muted">&nbsp;tank start</span></div>
    <div class="muted lbl">zero experimental training of any kind</div>
  </div>
  <div class="card" v-if="$clicks >= 2">
    <div class="hd">what was measured</div>

$\alpha(t)=\dfrac{\htmlClass{tc-learned}{\dot h}^{2}}{8\,A_t\,g\,\htmlClass{tc-learned}{h}}$

  <div class="muted lbl">h: mixed-layer thickness from the predicted concentration · A<sub>t</sub>: density contrast (Atwood no.) · same formula on the reference</div>
  </div>
</div>

<div class="chart">
  <AlphaBets v-if="$clicks === 3" windows style="width: 640px; height: auto" />
  <div v-if="$clicks >= 4" class="legend8">same weights <i>W</i> (DNS-fine-tuned) · <b>black</b> = reference · <b class="c8-blue">blue</b> = DNS start · <b class="c8-gold">gold</b> = tank start</div>
  <div v-if="$clicks >= 4" class="figs">
    <div class="paper-fig"><img src="/figures/et-fig8a-axis.png" alt="Fig. 8a"></div>
    <div class="paper-fig" :style="{ visibility: $clicks >= 5 ? 'visible' : 'hidden' }"><div class="f8b">
      <img src="/figures/et-fig8b-axis.png" alt="Fig. 8b">
      <!-- added: (b) shares (a)'s y-axis (verified: identical tick rows in the paper PDF); ticks at 0.15/0.10/0.05 = 12.2/35.2/58.3 % of crop height -->
      <span class="tk8" style="top: 12.2%">0.15</span><span class="tk8" style="top: 35.2%">0.10</span><span class="tk8" style="top: 58.3%">0.05</span>
      <div class="band8" />
      <span class="band8-lb">tank α<br>0.06–0.07</span>
    </div></div>
  </div>
</div>

<div v-if="$clicks >= 6" class="takeaway">가중치가 같아도 첫 두 장에 따라 후기 성장이 달라졌다. 원인 성분은 아직 분리되지 않았다.</div>

<Src :badge="$clicks >= 4 ? 'paper figure' : $clicks === 3 ? 'schematic' : []">Mukhopadhyay et al. 2026, arXiv 2606.01470v2 · Eq. 5, Fig. 8 (b: ±1 s.d., 3 runs; b ticks/band added) · late-time growth only</Src>

<style>
.cards { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; font-size: 15px; transition: opacity var(--t-fast); }
.card { border: 1px solid color-mix(in srgb, var(--fg) 18%, transparent); border-radius: 6px; padding: 8px 12px; min-height: 104px; }
.card .hd { font-size: 12px; text-transform: uppercase; letter-spacing: .06em; color: var(--fg-muted); margin-bottom: 4px; }
.card .katex-display { margin: 2px 0; }
.card .row { display: flex; align-items: center; gap: 4px; margin: 3px 0; }
.card .tag { width: 26px; color: var(--fg-muted); }
.cell { width: 16px; height: 11px; border-radius: 2px; display: inline-block; }
.cell.tr { border: 2px solid var(--c-field); background: color-mix(in srgb, var(--c-field) 30%, transparent); }
.cell.tr.ex { background: color-mix(in srgb, var(--c-field) 70%, transparent); }
.cell.pr { border: 2px dashed var(--c-learned); }
.summary { font-size: 14px; white-space: nowrap; }
.summary .katex { font-size: 1em; }
.chart { margin-top: 8px; display: flex; flex-direction: column; align-items: center; gap: 8px; }
.figs { display: grid; grid-template-columns: 1270fr 1070fr; gap: 34px; width: 730px; }
.f8b { position: relative; line-height: 0; } .f8b img { display: block; width: 100%; }
.tk8 { position: absolute; line-height: 1; right: calc(100% + 6px); transform: translateY(-50%); font-size: 12px; color: var(--fg-muted); }
.band8 { position: absolute; left: 3.3%; width: 93%; top: 48.75%; height: 4.6%; background: var(--c-focus); opacity: .28; }
.band8-lb { position: absolute; line-height: 1.15; left: calc(100% + 12px); top: 51%; transform: translateY(-50%); white-space: nowrap; font-size: 13px; color: var(--c-focus); font-weight: 600; }
.legend8 { font-size: 16px; color: var(--fg-muted); }
.legend8 b { color: var(--fg); } .legend8 .c8-blue { color: #3a7ebf; } .legend8 .c8-gold { color: #d89a22; }
.verdict { font-size: 17px; max-width: 760px; text-align: center; }
</style>

<!--
그림을 읽는 순서는 네 단계입니다. 무엇을 학습했나, 무엇을 줬나, 무엇을 쟀나, 그리고 비교.

학습: 사전학습에서 RTI는 빠져 있습니다. 그다음 이상화된 RTI DNS로 미세조정합니다. 이 그림의 모델은 3D DNS 한 번의 실행에서 자른 2D 단면 10장으로 미세조정했습니다. (a)와 (b)에서 가중치는 같습니다.

[click] 입력: (a)에는 보지 않은 DNS의 첫 두 장, (b)에는 실제 수조의 첫 두 장을 넣습니다. 그 뒤는 둘 다 자기 예측을 되먹이는 rollout입니다. 여기서 zero-shot은 실험 데이터로 학습한 횟수가 0이라는 뜻입니다. 첫 두 관측은 출발 상황을 알려주는 추론 입력입니다.

[click] 측정: 모델 출력은 매 시각의 농도장입니다. 거기서 혼합층 두께 h를 구하고 (논문 Eq. 1: h = 6∫c̄(1−c̄)dz, 문턱값이 아니라 적분 폭) 성장계수 α = ḣ²/(8A_t g h)를 계산합니다. A_t는 두 유체의 밀도 대비, Atwood 수입니다. 같은 정의를 참조 데이터에도 씁니다.

[click] 아까의 두 띠와, 논문이 비교에 쓰는 후기 구간입니다. DNS는 t ≳ 50, 수조는 t ≈ 25–42입니다. 수조가 칸막이 때문에 더 일찍 자기유사 구간에 들어갑니다.

[click] Fig. 8a: DNS로 시작하면 참조(검정)와 예측(파랑)이 후기에 약 0.02로 모입니다.

[click] Fig. 8b: 수조로 시작하면 초기 구간은 크게 어긋나지만, 25–42 구간에서 예측(금색)이 실험(검정)의 높은 α 띠로 들어갑니다.

[click] 판단: 가중치가 같아도 첫 두 장에 따라 다른 후기 성장 특성이 나왔습니다. 저자들은 이것이 DNS–실험 차이가 상당 부분 초기 방출 조건에서 온다는 견해를 지지한다고 말합니다. 다만 초기 조건의 어느 성분이 원인인지는 독립적으로 바꿔 본 비교가 필요합니다. 그리고 주장은 후기 성장 진단 수준이지, 매 시각 장의 정확한 재현이 아닙니다.
다리 질문: "어떤 초기 정보가 이 차이를 만들었는지 모델 안에서도 찾아낼 수 있을까요?"
(Q&A: Fig. 9는 실험 샘플 2개로 추가 미세조정한 별도 조건 — 주로 초기 구간이 개선됨. Fig. 10 성층 실험은 3D 모델, DNS 참조와 비교.)
-->

---
section: VI · Intervention
clicks: 2
---

# Physics Steering · Intervening on Walrus Activations

<p class="subtitle">What Would Count as Control?</p>

<div class="crumbs"><span>behavior</span><span class="on">intervention</span><span>representation</span></div>

<div class="grid grid-cols-[400px_1fr] gap-8 items-start">
<div>
  <div class="two22">
    <figure><img src="/figures/part-vi/steering_laminar.png" alt="laminar shear flow"><figcaption>laminar: parallel layers</figcaption></figure>
    <figure><img src="/figures/part-vi/steering_vortex.png" alt="shear flow with vortices"><figcaption>vortices roll up at the interface</figcaption></figure>
  </div>
  <div class="lbl mt-2">vorticity <Tex e="\boldsymbol\omega=\nabla\times\mathbf u" />: the local rotation of the velocity field</div>
</div>
<div class="r22">
  <div v-if="$clicks >= 1">
    <div class="hd">Intervention</div>
    <div class="lbl">Run vortex inputs and comparison inputs through Walrus; average the normalized activations of the last processor block in each group.</div>
    <div class="eq22"><Tex e="d=\bar a_{\rm vortex}-\bar a_{\rm comparison},\qquad a'=a+\alpha\,d" /></div>
    <div class="lbl muted">α: steering strength, applied during inference</div>
  </div>
  <div v-if="$clicks >= 2" class="qframe">Subtracting d removed the vortices. Did we find a "vortex direction"? Or did the predicted changes just shrink toward 0, so the initial parallel state lingers?</div>
</div>
</div>

<Src badge="paper figure">Physics Steering, arXiv 2511.20798v1, §2, Fig. 1, Eq. (5); thumbnails: true fields at α = 0 from Figs. 2–3</Src>

<style>
.two22 { display: flex; gap: 14px; }
.two22 figure { margin: 0; display: flex; flex-direction: column; gap: 4px; align-items: center; }
.two22 img { width: 190px; height: auto; border: 1px solid var(--rule); }
.two22 figcaption { font-size: 13px; color: var(--fg-muted); text-align: center; }
.r22 { display: flex; flex-direction: column; gap: 14px; font-size: 15px; }
.r22 .hd { font-size: 14px; font-weight: 700; color: var(--blue); margin-bottom: 4px; }
.r22 .lbl { font-size: 14.5px; line-height: 1.5; }
.eq22 { font-size: 20px; margin: 8px 0 4px; }
</style>

<!--
서로 다른 속도로 미끄러지는 두 유체층의 경계에서 흐름이 말려 들어갈 수 있습니다. 왼쪽은 평행하게 흐르는 층류, 오른쪽은 와류가 자란 전단류입니다. 와도(vorticity)는 속도장의 국소 회전을 측정하는 ω = ∇×u입니다.

[click] 개입: 와류가 있는 입력과 비교 입력을 Walrus에 통과시킨 뒤, 마지막 processor block에서 정규화한 activation을 각 집단 안에서 평균합니다. 평균의 차이를 d라 두고 추론 중 activation a를 a' = a + αd로 바꿉니다. 방향을 얻는 과정을 줄여 쓴 식입니다. (논문은 세기를 α로 씁니다.)

[click] 질문: 와류가 생기던 흐름에 d를 빼자 와류가 사라졌습니다. 이것만으로 와류 방향을 찾았다고 할 수 있을까요? 18장의 예측식을 되짚습니다. 여러 위치에서 예측 변화량이 일괄적으로 0에 가까워지기만 해도 초기의 평행한 상태가 오래 남습니다. 이 대안 설명을 가르기 위해, 반대 실험의 결과를 먼저 예상하게 합니다.
-->

---
section: VI · Intervention
clicks: 3
---

# Physics Steering · From Vortices to Chemical Spirals

<p class="subtitle">Suppress, Induce, Then Transfer</p>

<div class="crumbs"><span>behavior</span><span class="on">intervention</span><span>representation</span></div>

<div class="grid grid-cols-[1fr_210px] gap-6 items-start">
<div class="col23">
  <div :class="{ dim23: $clicks >= 2 }">
    <div class="hd">Fig. 2 · vortex regime, subtract d (α = 0 → −1.0)</div>
    <img src="/figures/part-vi/steering_fig2.png" alt="Physics Steering Fig. 2: negative injection suppresses vortices">
    <div class="lbl">stronger subtraction → weaker vortices, parallel layers</div>
  </div>
  <div class="layer" :class="{ dim23: $clicks >= 2 }" :style="{ opacity: $clicks >= 1 ? undefined : 0 }">
    <div class="hd">Fig. 3 · laminar regime, add d (α = 0 → 0.4)</div>
    <img src="/figures/part-vi/steering_fig3.png" alt="Physics Steering Fig. 3: positive injection induces vortices">
    <div class="lbl">adding the same direction <b>creates</b> vortices: "everything just slows down" cannot explain both</div>
  </div>
</div>
<div class="layer gs23" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
  <div class="hd">Fig. 6 · Gray–Scott, species B</div>
  <img src="/figures/part-vi/steering_fig6_grayscott.png" alt="Physics Steering Fig. 6 right: Gray–Scott with increased, unmodified, decreased vortex direction">
  <div class="lbl">top α = +0.1 · middle 0 · bottom −0.1</div>
</div>
</div>

<div v-if="$clicks === 2" class="qframe q23">The direction came from shear flow. In Gray–Scott, <b>what</b> is rotating? There is no velocity field here.</div>
<div v-if="$clicks >= 3" class="key q23">Removing and creating both work → a <b>causal effect on the model's output</b>. Whether the steered field obeys the equations, and whether "vortex" is the right name across systems, needs separate checks.</div>

<Src badge="paper figure">Physics Steering, arXiv 2511.20798v1, Figs. 2, 3 (rows: true · predicted · error; frame 64), Fig. 6 right (frame 48)</Src>

<style>
.col23 { display: flex; flex-direction: column; gap: 6px; }
.col23 img { width: 100%; max-width: 480px; display: block; }
.hd { font-size: 13.5px; font-weight: 700; color: var(--blue); }
.col23 .lbl, .gs23 .lbl { font-size: 13px; color: var(--fg-muted); }
.dim23 { opacity: 0.4; }
.gs23 { display: flex; flex-direction: column; gap: 4px; align-items: center; }
.gs23 img { height: 250px; width: auto; }
.q23 { margin-top: 6px; font-size: 15px; }
</style>

<!--
먼저 Fig. 2에서 같은 시점의 무개입과 개입 이미지를 번갈아 봅니다. 와류가 생기는 전단류에 음의 개입을 강하게 할수록 와류가 약해지고 층이 평행해집니다. 이 방향을 빼면 와류 형성을 억제할 수 있을까요? (각 그림은 위에서부터 참값·예측·오차입니다.)

[click] Fig. 3: 층류의 무개입 예측과 양의 개입. 이번에는 같은 방향을 더했을 때 층류에서 와류가 생깁니다. 단순히 모든 움직임을 약하게 만든다는 설명으로는 두 결과를 함께 설명할 수 없습니다.

[click] Fig. 6 오른쪽: Gray–Scott의 양·무·음의 개입. 전단류에서 얻은 방향을 적용하면 양의 개입에서 화학종 B의 농도 무늬가 나선으로 바뀝니다. 물리계가 바뀌어도 옮겨 가는 것이 무엇일까요? 질문: 이 패널에서 무엇이 회전하나요? 표시된 양은 두 화학종 중 하나의 농도입니다. 나선 모양은 보이지만, 유체 와도를 계산하는 데 필요한 속도장이 이 계의 상태변수에 없습니다.

[click] 제거와 생성이 모두 가능하다는 결과가 특정 내부 방향의 모델 출력에 대한 인과적 효과를 뒷받침합니다. 개입한 장이 원래 방정식을 얼마나 잘 따르는지는 별도로 검사해야 합니다. Gray–Scott 결과에는 계를 가로지르는 '회전 형태'라는 해석도 가능합니다. 물리 개념이라는 이름을 붙이려면 조건이 바뀌어도 그 이름이 유지되는지 살펴봐야 합니다.
-->

---
section: VI · Representation
clicks: 4
---

# Sparse Probes · Tracking a Walrus Feature

<p class="subtitle">Does Feature 8245 Keep Its Meaning?</p>

<div class="crumbs"><span>behavior</span><span>intervention</span><span class="on">representation</span></div>

<div v-if="$clicks <= 1" class="grid grid-cols-[1fr_1fr] gap-8">
  <div class="st24">
    <div class="qframe">One feature lights up when rotation is strong in one trajectory. Open the same feature number on another trajectory: where will it light up?</div>
    <ol>
      <li><b>Readout:</b> give Walrus the <b>true</b> past 6 frames, predict one step; refetch true history at every evaluation. Weights frozen.</li>
      <li><b>Decompose:</b> a sparse autoencoder (SAE) on a middle-layer activation, so only a few features fire at each location.</li>
    </ol>
  </div>
  <div class="st24 layer" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
    <div class="hd">find candidates</div>
    <div>enstrophy, total rotation strength: <Tex e="\mathcal E(t)=\int_\Omega|\boldsymbol\omega|^2\,dx" /></div>
    <div>sum one feature's activation over space at each time; rank-correlate that time series with <Tex e="\mathcal E(t)" /></div>
    <div class="muted">One number per time step hides <b>where</b> the feature fired, so go back to the maps.</div>
  </div>
</div>

<div v-else class="figs24">
  <div><div class="hd">Sim 50 · feature 8245</div>
    <FigFocus src="/figures/part-vi/sparse_fig3_sim50.png" alt="Sparse Probes Fig. 3: enstrophy vs feature 8245 activation and maps in Sim 50" :aspect="1880/930"
      :boxes="[{ x: 1, y: 39, w: 23.5, h: 49, at: [2, 4], label: 'step 15' }, { x: 25.5, y: 39, w: 73.5, h: 49, at: 3, label: 'steps 40–80' }]" /></div>
  <div><div class="hd">Sim 56 · same feature 8245</div>
    <FigFocus src="/figures/part-vi/sparse_fig4_sim56.png" alt="Sparse Probes Fig. 4: enstrophy vs feature 8245 activation and maps in Sim 56" :aspect="1880/920"
      :boxes="[{ x: 1, y: 39, w: 23.5, h: 49, at: [2, 4], label: 'step 15' }, { x: 25.5, y: 39, w: 73.5, h: 49, at: 3, label: 'steps 40–80' }]" /></div>
</div>

<div v-if="$clicks === 2" class="cap24">Step 15: in <b>both</b> trajectories feature 8245 (red) fires in the blue column regions.</div>
<div v-if="$clicks === 3" class="cap24">Later steps: the correspondence does not persist consistently across the two trajectories.</div>
<div v-if="$clicks >= 4" class="key cap24">Early shared response = evidence of a partly reused representation; too weak later to give this one feature a physical name valid in all conditions. True history every step, so no accumulated rollout error · one layer, one SAE.</div>

<Src badge="paper figure">Sparse Probes, arXiv 2606.11657v1, §§2–3, Figs. 3 (Sim 50) and 4 (Sim 56); top: 𝓔 and feature 8245 over time · middle: tracer · bottom: enstrophy (blue) and feature (red)</Src>

<style>
.st24 { display: flex; flex-direction: column; gap: 10px; font-size: 15px; line-height: 1.5; }
.st24 ol { margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 6px; }
.st24 .hd, .figs24 .hd { font-size: 14px; font-weight: 700; color: var(--blue); }
.figs24 { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.cap24 { font-size: 15px; margin-top: 10px; }
</style>

<!--
질문: 한 궤적에서 회전이 강한 때 함께 켜지는 특징을 찾았습니다. 다른 궤적에서 같은 번호의 특징을 열면 어디가 밝아질까요? 이 논문은 Walrus의 중간층을 관찰합니다. 방향을 주입한 앞 실험과는 독립적인 분석입니다.
읽어 낼 대상: 수치 시뮬레이션의 실제 과거 6장을 입력해 한 스텝을 예측합니다. 각 평가 시점마다 이력을 다시 실제 데이터에서 가져옵니다. 중간층 activation에 sparse autoencoder(SAE)를 학습해, 한 위치에서 소수의 특징만 켜지도록 분해합니다. Walrus 가중치는 고정합니다.

[click] 후보 찾기: enstrophy는 영역 전체 회전의 세기로, 이 논문은 𝓔(t) = ∫|ω|² dx를 씁니다. 각 시각에 한 특징의 활성도를 공간적으로 합산하고, 그 시계열이 𝓔(t)와 함께 오르내리는지 순위상관으로 봅니다. 한 숫자로 합치면 어디에서 켜졌는지는 사라집니다. 그 위치를 다시 지도에서 확인합니다.

[click] 같은 번호를 고정해 비교합니다. Fig. 3은 Sim 50, Fig. 4는 Sim 56입니다. 두 그림에서 feature 8245와 tracer 지도를 같은 시각끼리 짝지어 봅니다. 초반 step 15에는 두 궤적 모두 파란 기둥 영역에서 활성화됩니다.

[click] 뒤의 시각으로 옮기면 그 대응이 두 궤적에서 일관되게 지속되지 않습니다. (Fig. 2의 최대 상관 특징은 11253이고, 여기의 8245는 비교 예시입니다. 둘을 구분해서 설명합니다.)

[click] 판단 기준: 초기의 공통 반응은 부분적으로 재사용되는 표현의 증거입니다. 같은 특징 하나에 모든 조건에서 통하는 물리적 이름을 붙이기에는 이후 시점의 대응이 약합니다. 매번 실제 과거를 넣었으므로 이전 예측의 오차가 다음 입력에 쌓였다는 설명은 여기에는 적용되지 않습니다. 관찰 범위는 한 층과 한 SAE가 드러낸 특징들입니다.
질의응답 메모: 기준 궤적 Sim 50에서 최고 Spearman ρ는 0.85였습니다. 순열검정 기준 0.30을 넘은 특징이 약 10%여서 enstrophy만으로 고유한 특징을 고르기 어렵습니다. 이는 후보 선별 통계입니다.
-->

---
section: VI · From Walrus to grokking
clicks: 5
---

# Grokking

<p class="subtitle">Can a Model Learn a Rule We Never Gave It?</p>

<div v-if="$clicks === 0" class="recap">
  <div class="r"><span class="k">behavior</span>Tank's late-time growth reached from two observed frames</div>
  <div class="r"><span class="k">intervention</span>One internal direction suppressed or induced vortices in shear flow</div>
  <div class="r"><span class="k">representation</span>Feature 8245's early match did not persist across trajectories</div>
  <div class="qframe mt-6">How would we recognize a representation the model found on its own?</div>
</div>

<div v-else class="grid grid-cols-2 gap-6 items-start">
<div>
  <div class="lbl mb-1">Task: <span class="c-field">a</span> + <span class="c-field">b</span> mod 113, one-layer transformer</div>
  <GrokCurve :show="$clicks >= 1" />
  <div v-if="$clicks < 5" class="lbl muted">train acc ≈ 100% early; held-out pairs jump after ≈10k epochs</div>
  <div v-else class="lbl">Ablate a key frequency → loss rises sharply; ablate others → no harm.</div>
</div>
<div>
  <ModClock v-if="$clicks >= 2" :start="2" />
</div>
</div>

<div v-if="$clicks >= 5" class="bottom">
  <span class="qframe">Here we knew the rule to check against. For a tank, what would we check against?</span>
</div>

<Src :badge="$clicks === 0 ? [] : $clicks >= 2 ? ['schematic curve', 'computed (ideal algorithm)', 'analogy: clock'] : 'schematic curve'">Nanda et al. 2023 §3, §4.1, §4.4, §5.2 (curve after Fig. 2) · term: Power et al. 2022</Src>

<style>
.recap { display: flex; flex-direction: column; gap: 14px; margin-top: 30px; font-size: 20px; }
.recap .r { display: flex; gap: 16px; align-items: baseline; }
.recap .nst { color: var(--fg-muted); }
.recap .nst em { font-style: normal; font-size: 13px; border: 1px solid var(--rule); border-radius: 3px; padding: 0 6px; white-space: nowrap; }
.recap .k { width: 150px; color: var(--fg-muted); font-size: 15px; text-transform: uppercase; letter-spacing: .05em; padding-top: 3px; }
.bottom { position: absolute; left: 40px; right: 40px; bottom: 44px; display: flex; justify-content: flex-end; gap: 20px; font-size: 15px; align-items: center; }
.bottom .qframe { font-size: 16px; }
</style>

<!--
앞의 세 실험을 묶으면: Walrus는 낯선 수조의 후기 성장을 예측했고, 내부 방향 하나를 조작하자 출력의 와류가 달라졌습니다. 그러나 같은 특징에 '회전'이라는 이름을 붙여 다른 궤적까지 따라가기는 어려웠습니다. 그러면 사람이 이름 붙여 주지 않은 표현을 모델이 스스로 찾아 쓰는지 어떻게 알아볼까요?

[click] 별도 사례입니다. 작은 Transformer에 두 정수를 주고 (a+b) mod 113을 맞히게 합니다. 가능한 쌍의 30%만 학습에 씁니다. 훈련 쌍은 금방 거의 다 맞힙니다. 같은 예시로 계속 업데이트하면, 한참 뒤 약 1만 epoch에서야 보지 않은 쌍도 맞힙니다. 이 늦은 일반화를 grokking이라 부릅니다. (곡선 모양은 개략도이고, 구간 경계 1.4k/9.4k/14k는 Nanda §5.2 값입니다. 'grokking'이라는 이름은 Power et al. 2022 — 그들의 Fig. 1은 mod 97 나눗셈입니다.)

[click] 시계에서 10시에 4시간을 더하면 원을 따라 네 칸 돌아 2시가 됩니다. 비유입니다.

[click] Nanda 등의 모델은 수를 여러 주파수의 원 위의 각도로 표현합니다. 주파수 하나(k = 14)로 각 후보 c의 점수 cos(w(a+b−c))를 원 둘레에 그리면 정답 c = 22가 최고점이지만 거의 같은 높이의 후보가 있습니다.

[click] 다섯 개의 핵심 주파수를 더하면 정답에서만 보강 간섭이 일어나 봉우리가 하나만 남습니다. 이것은 이상화된 알고리즘의 계산이며, 학습된 네트워크의 logit 자체는 아닙니다.

[click] 연구진이 핵심 주파수 성분을 하나 지우면 loss가 크게 오르고, 다른 주파수를 지우면 영향이 없었습니다. 입출력 예시만으로 학습한 모델 안에서 표현과 그것을 쓰는 계산법을 함께 확인한 것입니다.
다리 질문: "여기서는 사람이 정답 규칙을 알고 있어서 검산할 수 있었습니다. 수조를 본 모델이 우리가 써 본 적 없는 상태변수를 골랐다면, 무엇으로 검산할까요?"
발표자 메모: '오래 학습'은 같은 구조에서 최적화 스텝을 더 밟았다는 뜻. 층수, 스텝 수, 데이터 양·다양성은 별개 변수. 정규화(weight decay) 없이는 grokking이 관찰되지 않았음(Nanda §5.3).
-->
