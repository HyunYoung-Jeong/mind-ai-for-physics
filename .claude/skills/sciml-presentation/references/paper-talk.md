# Paper-explanation patterns for live research talks

Sources: ` vendor/3brown1blue/src/three_b1b/skill/rules/paper-explainer.md`, `scene-planning.md`, `animation-design-thinking.md`, `domains/physics.md`, `domains/machine-learning.md`, and `audiences/graduate.md`. Durations are converted from a 5-minute video to seminar slots, and the narration-first gate becomes a speaker-notes-first gate.

## 1. Talk skeletons

Hook first: show the punchline (the result figure, the error number, the surprising behavior) so the audience watches the rest asking "how did they do that?"

| Section | 20 min | 30 min | 45 min | Purpose |
|---|---|---|---|---|
| Hook | 1 | 1.5 | 2 | The result or phenomenon, no equations |
| Problem / gap | 2 | 3 | 4 | Why existing methods fail here, shown concretely |
| Minimal background | 3 | 4 | 7 | Only what the method needs, both half-audiences (`pedagogy.md` §4) |
| Key insight | 2 | 3 | 4 | The central idea in 1–2 sentences plus its visual proof |
| Method | 5 | 8 | 12 | Built piece by piece around the anchor diagram |
| Evidence | 4 | 6 | 9 | Results, ablations, failure cases |
| Limitations / positioning / open questions | 2 | 3 | 5 | Where it breaks and what is unresolved |
| Takeaway | 1 | 1.5 | 2 | One sentence, sparse slide |

Rule of thumb: 1–2 minutes per content slide, longer for the hero slides. Question frames and misconception slides fit inside the sections above.

Section order matters. The problem opens a gap, the background supplies vocabulary, the method fills the gap, the evidence validates it, and the takeaway fixes it in memory. If you reorder, check that the causal chain still holds.

## 2. Narrative arcs (choose one per talk)

- **Discovery**: question → explore → insight → formalize. Best for theory and "why does X work?"
- **Problem→solution**: concrete failure → obvious fix fails → key insight → solution → results. Best for most method papers.
- **Comparison**: A → B → head-to-head on the same data and chart → verdict with numbers. Best for benchmarks.
- **Build-up**: simplest case (1D, toy) → add one complexity per slide → full system → zoom out. Best for tutorials.

## 3. Explaining the method

**Equations**: use dim-and-reveal and role labels (`math-visualization.md` §2). Annotation depth:
- Standard notation: name it briefly.
- Domain-standard but established (Green's function, Jacobian, Sobolev norm): one sentence plus a small visual.
- **The contribution**: derive it, show the physical or geometric intuition, animate the mechanism.

**Pipelines and architectures**:
1. Identify 3–7 stages from the method section. Use one box per conceptually distinct operation. Merge steps whose boundary does not matter.
2. For each box, ask whether the audience needs to see inside it. If yes, plan a zoom-in slide with **persistent context**: the full pipeline stays visible, scaled down and dimmed, with the active stage highlighted.
3. Layout: horizontal for data flow, vertical for hierarchy, grid for parallel paths.
4. Reveal stage by stage. An arrow appears only after both of its endpoints exist.
5. **Show real values flowing, not a dot sliding.** Concrete tensors or fields enter, are transformed, and leave. Annotate tensor shapes (`[B, N_x, N_y, C]`) and function spaces (`a ∈ L²(D;ℝ^{d_a})`).
6. Architecture diagrams must match the paper's figure in structure. Simplify visually, never structurally, and say what was omitted.

## 4. Evidence and results

- **Baseline first, then the proposed method**, on the same axes and with the same color roles (prior work grey/blue, contribution yellow, failure red).
- Always show **dataset, metric definition, resolution or grid, and the number of seeds/runs**, at least in small print on the slide. A results slide without the protocol is not rigorous.
- Show uncertainty (error bars or seed spread) when the paper reports it. Say explicitly when it does not.
- Training or convergence curves: x-axis in epochs, steps, or wall-clock with ≥3 tick labels. Use linear easing when the curve is drawn in, because the axis is time.
- Before/after: a split panel with the same color scale and colorbar on both sides. Reveal the baseline first.
- **Error fields** beat aggregate numbers for PDE surrogates: show the |prediction − reference| field next to the reference.
- **Failure case.** After showing success, show an out-of-distribution input where it breaks (the "absurdist counterexample"). It teaches more than either case alone.
- Ablations: one bar per component. Highlight which component carries the gain.

## 5. SciML domain vocabulary and conventions

The audience expects to see these visuals:
- **Phenomenon first**: the field evolving, the trajectory, the shock forming (physics). The equation comes only after the audience has watched for several seconds.
- **Fields**: a colormap with a colorbar and units. Use a diverging map centered at 0 for signed quantities and a perceptually uniform map (viridis/cividis) for magnitudes. Use streamlines or arrows for vector fields, and always show the source or boundary.
- **Phase space**: real-space motion and phase portrait side by side, driven by one shared parameter.
- **Conservation**: a partition bar whose total stays fixed while energy moves between forms. Show drift for non-symplectic baselines.
- **Operators**: a function-to-function map. Show a discretization-invariance test (train at one resolution, evaluate at another).
- **PINNs**: plot the residual field over the domain, show the collocation points, and separate the loss into colored terms (PDE / BC / IC / data) with their weights.
- **Symmetry / equivariance**: transform the input, show that the output transforms the same way, and run the commuting-square check side by side.
- **Spectral content**: energy spectrum on log-log axes to show spectral bias or under-resolved high frequencies.
- **ML side**: architecture built layer by layer, forward pass before loss, a loss landscape only if it adds insight, and sign coloring for weights.

Notation:
- Vectors are bold or carry an arrow. Use ∂ for partial derivatives. Loss is $\mathcal{L}$, operators are calligraphic ($\mathcal{G}_\theta$), and parameters are $\theta$.
- Give units in brackets on first appearance. State whether quantities are nondimensionalized and with which reference scales.
- Annotate shapes and function spaces where they matter.
- Define every subscript the first time. Introduce constants with their values.
- Write the domain, boundary conditions, and initial conditions explicitly. Most errors in SciML results trace back to these.

Physics presentation order: phenomenon → name the quantities → governing law or symmetry → diagram (forces, fields) → equation → solve the case shown (numbers must match the animation) → parameter sweep → where the model breaks down.

ML presentation order: architecture → forward pass with concrete data → loss → gradient / training signal → update.

## 6. Rigor and research artifacts (Gate 1 templates)

```markdown
## Claims ledger
| # | Claim (as stated on the slide) | Source | Status | Caveat |
|---|---|---|---|---|
| C1 | FNO error 1.1% rel-L2 on Navier–Stokes ν=1e-4 | Tab. 1 | empirical, 1 seed? | 64×64 train grid |

## Notation
| Symbol | Meaning | Space / shape | Units | Paper's convention |

## Assumptions used on slides
| Where used (slide) | Assumption | Stated on slide? |
```

Rigor rules:
- Every on-slide number appears in the ledger. Round consistently, and do not round in a way that changes a comparison.
- Distinguish **theorem / empirical / conjecture / author's claim / my interpretation** on the slide where it matters ("Thm 2 (under A1–A3)", "empirically", "we conjecture").
- A theorem is presented with its hypotheses, in a footnote-size line if necessary.
- Name the metric exactly (relative L² over which grid and time horizon; MSE on normalized or raw data).
- Baselines: note when tuning budgets differ or when results are copied from other papers.
- Visuals computed from the actual math (the real ODE, the real function) are labeled with what they compute. Hand-drawn illustrations are labeled "schematic."

## 7. Slide-plan template (Gate 3)

```markdown
## S07: "Why does spectral truncation make it resolution-invariant?" (~2 min)
Question:        What does the Fourier layer do to a function?
Representation:  what-it-looks-like → (S08 will do why-it-works)
Template:        TOP_PERSISTENT_BOTTOM (pipeline breadcrumb top, spectrum panel below)
Anchor visual:   input field v(x) and its spectrum
Click beats:
  0  field v(x) on 64-grid, spectrum below
  1  FFT arrow, keep lowest k_max modes (others dim to --op-dim)
  2  multiply by R (role label "learned per-mode weights")
  3  iFFT; same operation on 256-grid → identical output (resolution-invariance)
Equations:       $(\mathcal{K}v)(x)=\mathcal{F}^{-1}\big(R_\phi\cdot(\mathcal{F}v)\big)(x)$  [checked in KaTeX]
Entity colors:   v → --c-field, R → --c-learned, k_max cut → --c-focus
Data:            synthetic 1D field (labeled "schematic"); claim C3 from Tab. 2
Question frame:  "If I double the grid, what changes in R?" (before click 3)
Speaker notes:   draft with [click] markers
Variation vs neighbors: template differs from S06 (FULL_CENTER) and S08 (DUAL_PANEL)
```
