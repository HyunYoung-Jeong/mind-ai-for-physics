# Visual design and layout system

Sources: ` vendor/3brown1blue/src/three_b1b/skill/rules/visual-design-principles.md`, `production-quality.md`, `scene-planning.md`, `color-palettes.md`, and `visual-design-catalog.md`. Manim frame units (14.2 × 8) are converted to the Slidev canvas (980 × 551 px). Tokens live in `../assets/tokens.css`.

## 1. Canvas and regions

The Slidev canvas is 980 × 551 px (`canvasWidth: 980`, `aspectRatio: 16/9`). Every coordinate below is in canvas pixels. Slidev scales the canvas to the screen.

```
+--------------------------------------------------------------+
| margin 40px left/right, 28px top/bottom                      |
| TITLE BAND      y 28–84    topic label, ≤ 1 line             |
|--------------------------------------------------------------|
| MAIN            y 96–500   x 40–940   (900 × 404)            |
|   dual:  LEFT x 40–470 | gutter 40 | RIGHT x 510–940         |
|--------------------------------------------------------------|
| SOURCE BAND     y 508–536  citation · protocol · "schematic" |
+--------------------------------------------------------------+
```

- Nothing goes outside the margins. Labels are positioned relative to their target (flex/grid, or SVG coordinates within the component's own `viewBox`), never at magic absolute offsets on the slide.
- Inside SVG components, use a `viewBox` sized to the region the component occupies (e.g. `0 0 900 404` for MAIN) so that component coordinates equal canvas pixels.
- **Fill the frame**: visible content covers at least ~50% of MAIN. If it doesn't, scale up the anchor visual or add context.
- The Manim "caption zone" is replaced by **speaker notes**. The source band holds only provenance.

## 2. Layout templates

Each slide uses one template. The template is chosen in the Gate 3 plan.

| Template | Use for | Slidev realization |
|---|---|---|
| FULL_CENTER | One equation, one phenomenon, one diagram | `layout: center` or default with one component filling MAIN |
| DUAL_PANEL | Before/after, baseline vs ours, real space vs phase space, linked views | `grid grid-cols-2 gap-10`. Same scales on both sides. Divider optional |
| TOP_PERSISTENT_BOTTOM | Pipeline breadcrumb + zoomed-in stage | Breadcrumb component (scaled 0.5×, active stage highlighted) in the top ~90 px of MAIN, detail below. The breadcrumb component is the same on every slide of the method section |
| BUILD_UP | Equation or model assembled term by term | Elements accumulate by click. Summary equation forms in the lower third |
| CHART_FOCUS | Results, sweeps, convergence | Axes span ≥ 70% of MAIN width. Direct labels instead of a legend |
| GRID_CARDS | Ablations, attention heads, multiple test cases | `grid grid-cols-{2,3}`. Same scales across cards |
| SECTION | Act boundary | `layout: section`. One phrase or question, nothing else |
| STATEMENT | Takeaway, key result | `layout: statement` or `fact`. One sentence or one number plus its unit and protocol |

**Variation rule**: adjacent slides differ in at least 2 of: template, visual weight (left/right/top/centered), entry direction, and dominant visual technique. The vendor rule "vary the dominant color per scene" is **rejected** here because it conflicts with semantic color. Vary layout, not meaning.

## 3. Color

- **Semantic roles, fixed for the whole talk** (tokens): `--c-focus` (active / contribution), `--c-field` (inputs, fields, state), `--c-learned` (learned parts, θ), `--c-physics` (laws, constraints, reference truth), `--c-error` (residual, loss, failure), `--c-prior` (baselines, prior work, context).
- **Entity binding**: once a symbol has a color, its geometric avatar has the *same* color (e.g. $u_\theta$ and its predicted field both use `--c-learned`). Record the binding in the entity table in `plan.md`. Do not reassign colors mid-talk.
- At most 4–5 hues per slide, plus neutrals.
- **Never use color as the only cue.** Red and green appear together in the dark palette (`--c-error`, `--c-physics`), so every red/green distinction must also be shown by position, label, or line style. Grayscale test: if you desaturate the slide, the meaning should still be readable.
- Saturated colors go on strokes and text. Large fills use opacity 0.2–0.5.
- Do not put pure white on pure black over large areas. The tokens use off-white and off-black.
- Text contrast ≥ 4.5:1 against `--bg`, checked for both schemes. Yellow fails on light backgrounds, which is why light mode uses dark gold.
- **Venue**: dark (`colorSchema: dark`) for dim rooms and the 3b1b look. Light for bright rooms or a printed PDF. Washed-out projectors kill dim layers, so check the opacity tokens on the real projector. This is a calibration knob, not a constant.
- **Series theme overrides the default look.** When the talk belongs to a series with an established deck style (e.g. the MIND seminar, Weeks 1/5/7/9), match that style: its cover, title treatment, chrome colors, font, and source line. Keep the semantic entity roles, but retune their values for the series background (AA contrast on white). Chrome colors (navy/blue labels, rules, bands) are UI only and must not double as data colors. This project's series theme lives in `styles/index.css` and `layouts/` (cover, default, section), and its decisions are recorded in `talk/plan.md` Gate 4.

## 4. Typography and text

- Sizes (canvas px): title 30, body 22, labels ≥ 16, source/protocol line 12. Never put anything the audience must read below 16.
- Math is the same size as surrounding text. Display equations are 1.1–1.4× body. The final result in a derivation can be larger.
- **Titles are short topic labels** ("Fourier Neural Operator", "Simulation Cost"), not claims or questions. The slide's question goes in the narration or a question box (`.qframe`); its claim goes in the takeaway line. Slides that continue one topic may share a title.
- Text budget: about 25 words of prose per slide, outside labels, math, and the source line. No bullet walls. If something is said aloud, it belongs in the notes, not on the slide.
- Labels attach to their objects (principle 8, split-attention): directly adjacent, or with a short leader line. Labels are ≤ ~30 characters.
- Numbers that change use `.num` (tabular numerals) and fixed decimals.
- Proportional sans for text. Monospace only for code. (The vendor rule "monospace for all text" works around a Manim/Pango quirk and does not apply.)
- If the venue may be offline, set `fonts: { provider: none }` and rely on the local stack in the tokens. Korean text falls back to Apple SD Gothic Neo / Noto Sans KR.

## 5. Attention and density

- Opacity layers: primary 1, `--op-context`, `--op-dim`, `--op-grid` (classes `.is-context`, `.is-dim`, `.is-grid`).
- **One anchor visual per slide** that never leaves during the slide. Additions come and go around it.
- **Density ramp across the talk**: hook and opening 3–5 elements → background 6–10 → method/results peak 10–15+ → takeaway 3–5. Within a slide, start sparse and build. Never start a slide at maximum density.
- **Question frames**: at least 1 per ~3 content slides, placed at hard decision points. Pose the question on the slide in `--c-focus` near the relevant visual, ask the room, then answer visually on the next click.
- Bridges between sections: a SECTION slide with a question ("But what does 'resolution-invariant' actually require?") instead of an abrupt cut.

## 6. Recurring devices (catalog patterns that fit live talks)

| Device | Pattern # | When |
|---|---|---|
| Question frame | 15 | Before each key reveal |
| Truth vs convenient lie | 16 | Whenever the slide simplifies the paper's model |
| Cloud of unknown | 17 | Something not yet explained or not visualizable (e.g. a 10⁶-dim parameter space). Replace it piece by piece |
| Absurdist counterexample | 18 | After success, show the OOD failure |
| Strikethrough revision | 19 | Correcting a misconception. The old belief stays visible, struck through |
| Slider with live output | 20 | Parameter dependence. Click-driven presets, with an optional live slider |
| Section title card | 22 | Act boundaries |
| Concept decomposition | 14 | Unpacking a paper title or method name word by word |
| Four-quadrant summary | 13 | Recap of 4 related results. Use sparingly |
| Multi-scale zoom | 12 | Pipeline → stage → single tensor/field |
| Skip-connection arc | 7 | Residual paths, in `--c-focus` |

## 7. Provenance on every slide that shows research content

The source band shows the citation (Author et al., Venue Year, Fig/Tab/Eq), plus the protocol for results (dataset, metric, grid, seeds), and the `.schematic` badge for illustrative visuals. Credit visual ideas borrowed from others too.

## 8. Visual audit (Gate 6)

1. No text overlaps text or graphics, and nothing extends off-canvas, in any click state.
2. Labels are attached to their targets. No floating legends where direct labels fit.
3. Equations appear after their visual motivation.
4. Semantic colors match the entity table on every slide. Grayscale test passes.
5. Density ramp holds across the talk. Adjacent slides vary (§2).
6. At least 5 distinct visual techniques across the talk (e.g. live parameter, linked views, dim-and-reveal, heatmap/field, zoom with persistent context, chart). Not every slide animates.
7. There is at least one question frame per ~3 content slides, and the misconception slide is present (expert rooms).
8. Every research slide has a source band. Author names, years, and numbers match the ledger.
9. Projector check: dim layers are still visible but receded. Gold/yellow is readable.
