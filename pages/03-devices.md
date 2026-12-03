---
layout: section
heading: "III. SciML & Next Generation Devices"
band: brown
---

<div class="sec-q">The same operator idea, seen from both sides of a device.</div>

<div class="dirrow">
  <div class="m"><b>SciML for devices</b><span>a learned solver predicts the light field inside a photonic chip</span><em>NeurOLight · NeurIPS 2022</em></div>
  <div class="m"><b>Devices for SciML</b><span>light propagating through optics computes part of a neural operator</span><em>Optical Neural Engine · Nat. Commun. 2025</em></div>
</div>

<style>
.sec-q { font-size: 26px; font-weight: 700; color: var(--navy); margin: 40px 0 26px; }
.dirrow { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
.dirrow .m { border: 1.5px solid var(--key-line); border-radius: 4px; padding: 12px 16px; display: flex; flex-direction: column; gap: 6px; font-size: 15px; }
.dirrow b { color: var(--blue); font-size: 17px; }
.dirrow em { font-style: normal; font-size: 12.5px; color: var(--fg-muted); }
</style>

<!--
Part III에서는 Part II의 연산자 아이디어를 소자 쪽에서 두 방향으로 봅니다. 하나는 SciML이 광소자 안의 파동을 예측하는 경우, 다른 하나는 광학 소자 자체가 SciML 모델의 계산 일부를 맡는 경우입니다.
-->

---
section: III · SciML for devices
clicks: 4
---

# SciML for Devices

<p class="subtitle">NeurOLight · Predicting the electromagnetic field inside a photonic chip</p>

<div v-if="$clicks <= 2">
  <FigFocus src="/figures/part-iii/neurolight_fig2.jpg" alt="NeurOLight Fig. 2: PDE encoder from domain, permittivity, frequency and source to masked fields and wave prior, Fourier backbone, recovered H_y" :aspect="2400/649"
    :boxes="[
      { x: 1, y: 23, w: 34, h: 76, at: 0, label: 'one device + one input: εᵣ, ω, port J, grid', below: false },
      { x: 35, y: 27, w: 18.5, h: 73, at: 1, label: 'known incident field + wave prior' },
      { x: 54, y: 33, w: 46, h: 52, at: 2, label: 'Fourier backbone → complex field Hy' },
    ]" />
  <div class="nl-cap">
    <div v-if="$clicks === 0"><b>A silicon MMI</b>: waveguides meet in a wide region; modes interfere into a spatial pattern. One training example = permittivity map <Tex e="\epsilon_r(x,z)" />, wavelength λ (or ω), input port, grid spacing. Target: the <b>complex</b> magnetic field <Tex e="H_y(x,z)" /> (2D TM) from FDFD: amplitude and phase at every point.</div>
    <div v-else-if="$clicks === 1">Hide the inside of the device: only the incident field <Tex e="H_y^J" /> in the input waveguide is known. Material and wavelength change how many cells one period spans, so the <b>wave prior</b> <Tex e="\mathcal P_x,\mathcal P_z" /> writes that phase advance along both axes.</div>
    <div v-else class="axrow">
      <div>Half the channels: 1D Fourier along <b>x</b>; half: along <b>z</b>. Concatenate, repeat K times, read <Tex e="H_y" /> at every grid point. Trained against FDFD fields of many devices.</div>
      <svg class="ax" viewBox="0 0 300 120" width="300" height="120" aria-label="axis split schematic: half the channels mix along x, half along z, then concatenate">
        <defs><marker id="ax-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="var(--c-learned)" /></marker></defs>
        <rect x="70" y="22" width="170" height="70" rx="3" fill="#f3f4f7" stroke="var(--fg-muted)" stroke-width="1.2" />
        <line x1="82" y1="57" x2="228" y2="57" stroke="var(--c-learned)" stroke-width="2.5" marker-start="url(#ax-a)" marker-end="url(#ax-a)" />
        <line x1="155" y1="28" x2="155" y2="86" stroke="var(--c-field)" stroke-width="2.5" marker-start="url(#ax-a2)" marker-end="url(#ax-a2)" />
        <defs><marker id="ax-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="var(--c-field)" /></marker></defs>
        <text x="155" y="15" text-anchor="middle" class="t" style="fill: var(--c-learned)">C/2 ch.: 1D 𝓕 along z</text>
        <text x="62" y="52" text-anchor="end" class="t" style="fill: var(--c-field)">C/2 ch.:</text>
        <text x="62" y="70" text-anchor="end" class="t" style="fill: var(--c-field)">along x</text>
        <text x="155" y="112" text-anchor="middle" class="t" style="fill: var(--navy); font-weight: 700">concat → next block</text>
      </svg>
    </div>
  </div>
</div>

<div v-else class="grid grid-cols-[530px_1fr] gap-6 items-start">
  <div>
   <div class="f8">
    <div class="rl"><span class="c-learned" style="top: 16%">prediction<br>Re Ĥ<sub>y</sub></span><span class="c-physics" style="top: 49%">FDFD<br>Re H<sub>y</sub></span><span style="top: 83%">|complex<br>error|</span></div>
    <FigFocus src="/figures/part-iii/neurolight_fig8_nl_rows.png" alt="NeurOLight column of Fig. 8: predicted and FDFD real part of H_y, and complex error magnitude for a tunable MMI, with colorbars" :aspect="1300/856"
      :covers="[{ x: 0, y: 67, w: 100, h: 33, until: 4 }]" />
   </div>
    <div v-if="$clicks >= 4" class="fno">
      <span class="rl2">FNO-2d<br>error</span>
      <img src="/figures/part-iii/neurolight_fig8_fno_err.png" alt="FNO-2d column of Fig. 8: complex error magnitude, same color scale">
    </div>
  </div>
  <div class="nl-side">
    <div v-if="$clicks === 3" class="qframe">The bright and dark stripes look alike. If the pattern were shifted by half a period, where would the error show?</div>
    <template v-if="$clicks >= 4">
      <div><Tex e="\mathrm{N\text{-}MAE}=\dfrac{\|\widehat H_y-H_y^{\rm ref}\|_1}{\|H_y^{\rm ref}\|_1}" /> <span class="muted">ref = FDFD</span></div>
      <div class="num16">Tunable MMI, test set (Table 1): <b class="c-learned">NeurOLight 0.122</b> vs. FNO-2d 0.244</div>
      <div class="lbl muted">For this dataset and training setup. Fig. 8 is one device (same color scale in every error map); the table aggregates many.</div>
      <div class="lbl"><b>Frozen weights → a forward solver design search can call repeatedly.</b></div>
    </template>
  </div>
</div>

<Src :badge="$clicks === 2 ? ['paper figure', 'schematic (axis split)'] : 'paper figure'">Gu et al., NeurOLight, NeurIPS 2022, §§3.1–3.3, 4.2, Figs. 2, 6, 8 (cropped), Table 1 · figures: authors' repository</Src>

<style>
.nl-cap { font-size: 14px; line-height: 1.5; margin-top: 10px; min-height: 64px; }
.nl-cap b { color: var(--blue); }
.axrow { display: grid; grid-template-columns: 1fr 300px; gap: 18px; align-items: center; }
.ax .t { font-size: 14px; font-weight: 600; }
.f8 { position: relative; padding-left: 88px; }
.rl span { position: absolute; left: 0; transform: translateY(-50%); font-size: 14px; line-height: 1.25; color: var(--fg); font-weight: 600; text-align: right; width: 80px; }
.rl span.c-learned { color: var(--c-learned); } .rl span.c-physics { color: var(--c-physics); }
.fno { position: relative; margin: 6px 0 0 88px; }
.fno img { width: 90.8%; display: block; }
.rl2 { position: absolute; left: -88px; top: 50%; transform: translateY(-50%); width: 80px; text-align: right; font-size: 14px; line-height: 1.25; font-weight: 600; }
.num16 { font-size: 16px; }
.nl-side { display: flex; flex-direction: column; gap: 12px; font-size: 14.5px; line-height: 1.5; padding-top: 20px; }
.nl-side .lbl { font-size: 14px; }
</style>

<!--
출발 질문: 8장에서는 같은 Darcy 방정식에서 투수계수 지도를 바꿔 압력장을 구했습니다. 이번에는 광칩에 새 패턴을 식각하고 왼쪽 포트로 레이저를 넣습니다. 이 구조 안에서 파동이 어디서 겹치고 상쇄될지, Maxwell 방정식을 매번 다시 풀지 않고 예측할 수 있을까요?
무엇을 한 쌍으로 배우는가: NeurOLight의 사례는 여러 도파로가 넓은 영역에서 만나는 실리콘 다중모드 간섭 소자(MMI)입니다. 빛은 여러 모드로 전파되고, 서로 다른 위상으로 겹치면서 공간 무늬가 생깁니다. 한 학습 예시의 입력은 소자 배치에 따른 상대유전율 지도 ε_r(x,z), 입사 파장 λ 또는 주파수 ω, 어느 포트로 빛을 넣었는지, 격자의 물리적 간격입니다. 정답은 주파수 영역 유한차분법(FDFD)으로 구한 장입니다. 논문의 2D TM 설정에서는 평면에 수직인 복소 자기장 H_y(x,z)를 예측합니다. 한 점의 복소수에 진폭과 위상이 함께 들어 있습니다. Fig. 2 왼쪽은 어떤 소자에 어떤 빛을 넣었는지, 오른쪽은 그 조건에서 예측한 장입니다.

[click] 입력: 유전율 지도와 입사 포트를 짚고 소자 내부를 가립니다. 입력 도파로에서 이미 아는 입사장 H_y^J만 남깁니다. 같은 격자라도 재료와 파장이 달라지면 한 주기가 차지하는 칸 수가 달라집니다. 그림의 wave prior P_x, P_z는 이 위상 변화를 두 축에 표시한 입력입니다.

[click] 계산: 가운데 블록을 확대합니다. 8장에서 본 Fourier 연산을 두 축으로 나눕니다. 절반의 특징 채널에는 가로로, 나머지에는 세로로 1D Fourier 연산을 적용해 떨어진 위치의 정보를 섞습니다(논문 Fig. 6, 오른쪽 작은 그림은 개략도). 결과를 결합해 여러 층을 지나면 각 격자점의 H_y 예측값을 읽을 수 있습니다. 학습 때에는 여러 소자의 FDFD 결과와 예측장의 차이를 줄입니다.

[click] 출력과 검증: Fig. 8의 오른쪽 NeurOLight 열만 엽니다. 위에서부터 예측장의 실수부, FDFD 기준장의 실수부, 복소장 오차의 크기입니다(원본의 다른 열은 UNet, FNO-2d, F-FNO). 질문: 밝고 어두운 줄의 간격이 비슷해도 위치가 반 칸 밀리면 어디에서 오차가 보일까요? 위 두 줄을 대조한 뒤에만 오차 지도를 엽니다.

[click] 오차 지도를 엽니다. 모든 오차 지도는 위 두 줄과 같은 색 범위(0–약 8)라서, 어두울수록 오차가 작습니다. NeurOLight 오차는 거의 검은색입니다. 질문의 답은 아래에 붙인 FNO-2d 열의 오차 지도에서 보입니다. 줄무늬가 어긋난 곳에서 교차 줄무늬 모양의 오차가 생깁니다. 정량 지표는 N-MAE, 예측과 기준장(ref = FDFD) 차이의 L1 노름을 기준장의 L1 노름으로 나눈 값입니다. Fig. 8은 한 소자의 공간 무늬이고, Table 1은 여러 테스트 입력을 집계합니다. Tunable MMI에서 test N-MAE는 NeurOLight 0.122, 논문의 FNO-2d 비교 모델 0.244였습니다. 이 수치는 해당 데이터와 학습 설정의 결과입니다. 가중치를 고정하고 같은 종류의 소자 후보들을 비교하면 설계 탐색에서 반복 호출할 forward solver가 됩니다.
(양자소자에서의 다른 사용법: 스핀 큐비트 튜닝에서는 다음에 어떤 게이트 전압과 구동 조건을 시험할지가 출력입니다. 측정 결과로 다음 설정을 고르는 과정을 반복해, 구동 펄스 길이에 따라 스핀 상태가 주기적으로 바뀌는 Rabi 진동을 찾았습니다(Fully autonomous tuning of a spin qubit, Nature Electronics). 두 사례는 각각 시뮬레이션을 대리하는 모델과 실제 소자에 측정을 되돌려 주는 실험 제어입니다.)
11장으로: "지금은 컴퓨터로 광소자 안의 파동을 예측했습니다. 거꾸로 실제 빛이 전파하는 동안, 우리가 원하는 계산을 하게 할 수도 있을까요?"
-->

---
section: III · Devices for SciML
clicks: 4
---

# Devices for SciML

<p class="subtitle">The Optical Neural Engine · Computing a neural operator with light</p>

<div class="darcy"><Tex e="-\nabla\!\cdot\big(\htmlClass{tc-field}{k}\,\nabla \htmlClass{tc-learned}{p}\big)=f,\quad f=1,\ \ p|_{\partial\Omega}=0" /> <span class="muted">permeability</span> <span class="c-field">k(x, y)</span> <span class="muted">↦ steady pressure</span> <span class="c-learned">p(x, y)</span> <span class="muted">· as on the FNO slide</span></div>

<div v-if="$clicks <= 1" class="grid grid-cols-[560px_1fr] gap-6 items-center">
  <FigFocus src="/figures/part-iii/one_fig1a_engine.png" alt="Tang et al. Fig. 1a (engine part): real-space (XBAR) and Fourier-space paths summed then Nonlinear, and the DONN kernels inside the Fourier path" :aspect="938/560"
    :boxes="[
      { x: 22.5, y: 19.5, w: 37.5, h: 45, at: 0, label: 'two paths → sum → nonlinear: FNO-like', below: false },
      { x: 66.7, y: 40.7, w: 27.3, h: 8.6, at: 1, label: 'DONN kernel', below: true },
    ]" />
  <div class="cap11">
    <span v-if="$clicks === 0">Real-space path: matrix–vector products on an optical crossbar (<b>XBAR</b>). Fourier path: a diffractive network (<b>DONN</b>) mixes many positions through propagation and learned modulation. Sum, then a nonlinearity.</span>
    <span v-else>Light moves from <b>the thing we analyze</b> (the last slide) to <b>the thing that computes</b>. Follow one DONN block onto the optical table.</span>
  </div>
</div>

<div v-else-if="$clicks === 2" class="f5a">
  <FigFocus src="/figures/part-iii/one_fig5a.png" alt="Tang et al. Fig. 5a: laser, input encoder SLM0, diffractive layers SLM1 and SLM2, camera" :aspect="1594/680"
    :boxes="[
      { x: 3, y: 33, w: 22, h: 57, at: 2, label: '① laser → SLM0: input pattern', below: true },
      { x: 36, y: 33, w: 38, h: 57, at: 2, label: '② SLM1, SLM2: trained phase masks', below: true },
      { x: 86, y: 33, w: 12, h: 57, at: 2, label: '③ camera', below: true },
    ]" />
  <div class="cap11">Each layer sets the phase of the light; while it propagates to the next layer, light from many points interferes. The camera reads the <b>intensity</b> at the end.</div>
</div>

<div v-else class="grid grid-cols-[370px_1fr] gap-6 items-start">
  <div>
    <FigFocus src="/figures/part-iii/one_fig5b.png" alt="Tang et al. Fig. 5b: Darcy diffractive kernel outputs, model vs experiment vs post-processing" :aspect="830/718"
      :covers="[{ x: 0, y: 67.5, w: 100, h: 32.5, until: 4 }]" />
    <div class="cols5b"><span style="left: 35%">input 1</span><span style="left: 60.5%">input 2</span><span style="left: 85.7%">input 3</span></div>
  </div>
  <div class="side11">
    <div v-if="$clicks === 3" class="qframe">Is the pattern on the camera the pressure map of the water?</div>
    <template v-if="$clicks >= 4">
      <div class="key">No: all three rows are one diffractive kernel's output (model · camera · camera + CNN).</div>
      <ul class="hon">
        <li>Full-network pressure predictions (Fig. 2) are <b>simulated</b>.</li>
        <li>Built and measured: the DONN. XBAR is modeled.</li>
      </ul>
    </template>
  </div>
</div>

<Src badge="paper figure">Tang et al., Nat. Commun. 2025, Figs. 1a (engine part), 2, 5a–b (Darcy panel cropped), Methods: Experimental demonstration</Src>

<style>
.darcy { font-size: 14px; display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; margin-bottom: 10px; }
.darcy .katex { font-size: 1.15em; }
.f5a { width: 580px; margin: 0 auto; }
.cap11 { font-size: 14px; line-height: 1.5; margin-top: 30px; }
.cap11 b { color: var(--blue); }
.side11 .key { font-size: 15.5px; }
.side11 { display: flex; flex-direction: column; gap: 12px; font-size: 14.5px; line-height: 1.5; padding-top: 16px; }
.cols5b { position: relative; height: 20px; font-size: 13px; color: var(--fg-muted); }
.cols5b span { position: absolute; transform: translateX(-50%); white-space: nowrap; }
.hon { margin: 0; padding-left: 18px; font-size: 13.5px; line-height: 1.6; color: var(--fg); }
</style>

<!--
8장의 문제를 그대로 가져옵니다. 정사각형 영역의 어떤 부분에서 물이 더 쉽게 통과하는지 나타내는 투수계수 k(x,y)를 줍니다. 외력 f = 1과 가장자리 압력 p = 0을 고정하면 −∇·(k∇p) = f가 정상 압력장 p(x,y)를 정합니다. Tang 등의 Optical Neural Engine(ONE)은 이 대응을 기준해 데이터로 학습합니다. 이번에 빛이 맡은 역할은 광학 소자 안을 분석하는 대상에서, 이 대응을 계산하는 수단으로 바뀝니다.
설계도에서 한 블록 고르기: Fig. 1a의 실공간 경로는 optical crossbar(XBAR)의 행렬–벡터 곱으로 특징을 섞습니다. Fourier 경로의 회절 신경망(DONN)은 빛의 전파와 학습한 변조 패턴으로 여러 위치의 정보를 섞습니다. 두 경로의 결과가 더해져 비선형 처리를 거칩니다. 8장 FNO의 두 경로를 떠올려 보세요.

[click] 오른쪽 확대도의 파란 DONN 블록 하나를 가리킵니다. 이 블록을 실험대에서 따라가 봅니다.

[click] 실험대: Fig. 5a에서 레이저 → 입력 패턴을 싣는 공간광변조기(SLM0) → 학습한 패턴을 설정한 두 회절층(SLM1·2) → 카메라 순으로 짚습니다. 각 층이 빛의 위상을 조절하고, 다음 층까지 전파하는 동안 여러 지점에서 온 빛이 간섭합니다. 마지막에 카메라가 세기 분포를 읽습니다.

[click] 무엇을 측정했나? 질문: 카메라에 찍힌 무늬가 곧 물의 압력 지도일까요? Fig. 5b에서 먼저 Model과 Exp.를 보여줍니다. 세 열(input 1·2·3)은 서로 다른 입력 표본입니다.

[click] 이어서 보정 CNN을 거친 Post-processing을 엽니다. 세 줄은 Darcy 예측에 쓰이는 회절 커널 한 개의 출력을 비교합니다. 전체 네트워크의 압력장 예측은 Fig. 2의 시뮬레이션 결과이고, 이 실험에서 제작·측정한 부분은 DONN입니다. XBAR는 모델링했습니다. (화면에는 앞의 두 항목만 있습니다. 아래 두 문장은 말로만.) 실측행과 계산행의 차이에는 정렬과 변조기 응답 등의 영향이 들어갑니다. 전체 장치의 속도·에너지를 논할 때는 변조기에 쓰고 카메라에서 읽는 비용 및 전자 처리를 함께 세야 합니다.
(양자회로로 돌아가면: 4장의 PINN은 좌표를 넣어 함수값을 읽고 방정식 잔차를 계산했습니다. 미분 가능한 양자회로(DQC)에서는 좌표를 회로에 인코딩하고 관측량의 기댓값 u_θ(x) = ⟨ψ_θ(x)|Ô|ψ_θ(x)⟩를 함수값으로 읽습니다. 입력에 대한 미분과 경계값으로 loss를 구성하고 고전 최적화기로 회로 파라미터를 갱신합니다. 원 논문(Kyriienko et al., PRA 2021)은 이 절차를 시뮬레이션해 수축·팽창 노즐의 밀도·온도·속도 분포를 구했습니다. 실제 장치의 계산 이득을 평가하려면 상태 준비와 반복 측정 비용까지 필요합니다.)
12장으로: "지금까지 본 두 출력은 한 파장에서의 자기장과 정상 압력장이었습니다. 다음에 묻고 싶은 값이 '지금 상태에서 조금 뒤의 상태'라면, 신경망은 순간 변화율을 배워야 할까요, 한 스텝 뒤의 상태를 직접 배워야 할까요?" ResNet의 한 번의 갱신과 Euler의 한 스텝으로 이어갑니다.
-->
