# Mathematical visualization and animation rules

Sources: ` vendor/3brown1blue/src/three_b1b/skill/rules/visual-design-principles.md` (17 principles), `visual-design-catalog.md` (35 patterns), `equations.md`, `equation-derivations.md`, `animation-design-thinking.md`, `graphs-plots.md`, and `color-palettes.md`. Durations are converted from Manim seconds to click beats and CSS milliseconds. Implementation details are in `manim-to-web.md`.

## 1. Animate or show static?

- **Animate** when order matters: a sequence (algorithm, derivation, pipeline), a spatial change (transformation, deformation, flow), construction from parts, before/after or A/B comparison, or evolution in time (training, propagation, integration).
- **Show static** when the concept is a single labeled diagram, when motion would distract from the layout, when the audience must study the figure (dense table, reference chart), or when a well-labeled figure is already clear.
- Test 1: "Does the ORDER in which parts appear matter?" If not, show it static.
- Test 2: "Would someone seeing it for the first time understand the visual within ~3 seconds?" If not, choose a different visual or build up to it first. Do not open with a phase portrait or a strange coordinate map.
- Every sequence ends with a visual **"therefore"**: the punchline the setup was building toward.

## 2. Equations

**Geometry or phenomenon before algebra.** Show the shape or behavior first. The equation then formalizes what the audience already sees.

**Dim-and-reveal** (for any equation with ≥3 meaningful terms):
1. Show the full equation once so its shape is visible.
2. Dim everything to `--op-context`.
3. One click per term: raise the term to full opacity, box or underline it (`v-mark` or a term class), and attach a short label to it.
4. When the term has been explained, it keeps its entity color. The color marks it as done.
5. Final click: undim everything. The equation now reads as a color-coded sentence.

Term order: known → domain-standard → contribution last. Never explain a term that depends on one not yet explained. For expert rooms, move quickly through standard terms (one click each, a few seconds) and slow down only at the contribution.

**Role-labeled terms** (pattern 27): box each part in its semantic color and label what it *does* in plain words ("velocity", "rotate by 90°", "learned correction", "enforces BC"). This is "give every character a motivation" made visible. Use it for the one or two central equations.

**Interpretive labels** (pattern 21): put a piecewise or plain-language reading next to the formula ("≈ 1 if the field is smooth here, ≪ 1 at the shock").

**Derivations:**
- Write all the steps on paper first. Mark which terms persist between steps.
- Persistent terms keep their position and color. Only changed terms move or cross-fade. Identity is preserved by position, color, and a stable DOM key (`manim-to-web.md` §3).
- In Slidev, an `aligned` block with `$$ {1|2|3|all}` reveals line by line. Keep ≤4 visible lines and dim the earlier ones.
- Annotate every step with its **justification** ("integrate by parts; boundary term vanishes by periodic BC"). This is where rigor lives on a slide.
- Mark the step where an assumption enters ("← Gaussian assumption enters here"). That makes a good question-frame location.
- Final result: larger, boxed, and it stays on screen.

**North-star goal box** (pattern 34): during a long derivation, keep the destination identity boxed in a corner and update a live readout of where you are now.

**KaTeX correctness:**
- Check every string in Gate 3. KaTeX supports less than LaTeX: no `\begin{align}` (use `aligned`), and macros must go in `setup/katex.ts`.
- Use `\boldsymbol` or `\mathbf` consistently for vectors. Use `\mathrm{d}` or `d` consistently.
- Show complete equations, never simplified versions, unless labeled as a simplification.

## 3. Attention and layering

- **Opacity layers**: primary 1.0 (the thing explained *now*), context `--op-context` (introduced earlier and still relevant), and structural `--op-grid` (axes, grids, guides). Three or four layers can be visible without overload.
- **Dim beside, remove under**: dim elements that stay *beside* new content. Remove (fade out) elements that new content will sit *on top of*, because dimmed color still bleeds through text.
- **Persistent context**: when zooming into a part, keep the parent visible (scaled to 30–40%, dimmed), with a dashed leader line from the detail to its place in the whole.
- **Progressive complexity**: dim the previous layer and add the new one. Never wipe the stack. The audience can always trace back.
- **One moving thing at a time.** The audience can track 1–2 simultaneous motions. Stagger groups of reveals.
- **Glow dot for "now"**: a small solid dot with a faint larger halo marks the active point in any sweep.

## 4. Dynamic patterns (the core of "3b1b style")

- **Parameter manipulation** (principle 5, pattern 20): sweep a parameter and let the audience see the effect. In a live talk the sweep is a click-triggered tween to preset values, plus an optional slider for questions (`manim-to-web.md` §2).
- **Linked dual representations** (principle 4, pattern 24): two views of one object driven by one shared reactive parameter, such as real space and phase space, field and spectrum, or input and output of an operator.
- **Live values** (principle 13, pattern 23): numbers inside the diagram that recompute when an input changes, so the cascade propagates in front of the audience. Use tabular numerals and fixed decimals so numbers do not jitter.
- **Continuous morphing** (principle 6): transform A into B to say "A *is* B" (e.g., a rotation arc → a rotation matrix → $e^{i\theta}$). Use it sparingly; it is expensive to build.
- **Rule plus initial condition, then play time forward** (patterns 29, 35): draw the field defined by the rule, place a state, and integrate. The motion should feel inevitable.
- **Tracer lines through a transformation** (pattern 30): warp a *textured* grid and highlight 2–3 colored tracer lines so the eye can follow where they go.
- **Tip-to-tail walk** (pattern 28): draw a sum or series as arrows laid head to tail, so the partial sums trace a path.
- **Commutative-diagram grid** (pattern 33): lay out a multi-step recipe (e.g., encode → evolve in latent space → decode vs. evolve directly) with labeled directed edges. This is a natural fit for equivariance and operator-learning arguments.
- **Inverse two-panel** (pattern 32): forward and inverse maps drawn as one figure with arrows in both directions.

## 5. Plots and data

- Axes labeled with quantity and units. At least 3 tick labels. Log scales are explicitly marked.
- Chart width at least 40% of the slide width. Legend inside a corner of the plot that is empty, or use direct labels on the curves (preferred).
- Minimum visible sizes at the 980-px canvas: stroke ≥2 px for data lines, markers ≥6 px diameter, bars ≥12 px wide. Fill opacity ≥0.6 for data and ≥0.3 for containers.
- Colormaps: perceptually uniform for magnitudes. Diverging and **centered at 0** for signed quantities. Same scale and colorbar across compared panels. Never use rainbow/jet.
- **Concrete values beat placeholders** (principle 10): `[0.34, 0.16, 0.92]` instead of `[a₁, a₂, a₃]`, and real grid sizes and real error numbers.
- Heatmaps and matrices: sign coloring (pattern 2) or a sweep reveal for big grids (pattern 25).
- Running counters (pattern 3) for accumulating quantities: epochs, error, conserved-quantity drift.

## 6. Numerical honesty of visuals

- Visuals are computed from the actual mathematics: d3 scales plus JS functions or precomputed data. Do not draw curves by eye. If a curve is illustrative, label it "schematic."
- In-browser simulation uses a fixed time step and a seeded RNG, plus an integrator suited to the physics: RK4 for general ODEs, symplectic (leapfrog / Störmer–Verlet) for Hamiltonian systems. Otherwise your own visualization will show energy drift you are attributing to someone else's method.
- Heavy computation (PDE solves, model inference) is done **offline** in Python and shipped as compact JSON or binary in `public/data/`, with the generating script kept in the repo. Do not ship a live solver unless interactivity requires it.
- The numbers in an animation must match the numbers in the equations and the ledger. Do not mix a "nice" illustrative value with a real one without saying so.

## 7. Motion timing (live)

The presenter supplies the pauses, so there are no waits in code. Each click starts at most one beat.

| Beat | Duration | Easing |
|---|---|---|
| Fade / reveal element | 250–400 ms | ease-out |
| Highlight / mark a term | 300–500 ms | ease-out |
| Equation term move / cross-fade | 500–800 ms | ease-in-out |
| Diagram transform, camera (viewBox) move | 700–1000 ms | ease-in-out |
| Parameter sweep (click-triggered) | 1–3 s | ease-in-out, or **linear when the swept variable is time** |
| Continuous phenomenon loop | runs while the slide is active | linear time |

- Change tempo on purpose: go quickly through routine steps and slow down at the insight, giving the slide its own click and room for silence.
- About 3 new visual changes, then a consolidation beat (all three visible together) before adding more.
- No motion carries no meaning. Do not use decorative entrances, bouncing, or spinning.

## 8. 3D

Avoid 3D unless the third dimension *is* the point (e.g., a loss surface with a saddle, a 3D vortex). Prefer 2D projections, slices, and linked 2D views. If 3D is needed, use a fixed camera path triggered by clicks, precomputed and exportable. Do not use free orbit as the default view. A new dependency such as three.js needs justification (`SKILL.md` non-negotiable 10).
