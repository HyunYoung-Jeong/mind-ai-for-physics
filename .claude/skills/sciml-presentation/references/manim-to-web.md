# From Manim to Vue / SVG / Canvas / Slidev

The 3brown1blue skill targets **rendered video**: a fixed timeline, a narrator, and Python. A live talk is the opposite: **the presenter owns time**, the audience can ask to go back, the deck must export to PDF, and the same slide is shown in several windows (audience, presenter, overview). This file converts the Manim instructions to that setting.

## 1. The central translation: timeline → click-indexed state

| Manim | Live Slidev |
|---|---|
| `self.play(...)` | One click = one visual beat |
| `self.wait(t)` | Nothing in code. The presenter pauses. Timing guidance moves to speaker notes |
| `ValueTracker` + `always_redraw` | A reactive parameter (`ref`) + `computed` geometry |
| Scene file | One slide (or a short run of slides sharing one anchor component) |
| Narration script | Speaker notes with `[click]` markers |
| `style.py` contract | `styles/index.css` (tokens) + `setup/katex.ts` (macros) + shared components in `components/` |

**Interpolate the parameter, not the geometry.** Manim's `Transform` interpolates points. On the web, tween the underlying math parameter (t, θ, k_max, a resolution index) and let `computed` regenerate the SVG path. Shapes always stay mathematically correct mid-tween, and no morphing library is needed.

## 2. Click-state contract (every animated component must satisfy it)

1. **State = f(step, params).** Visual state is a pure function of the slide's click count (`useSlideContext().$clicks`) plus explicit parameters. No hidden timers decide what is shown.
2. **Deterministic.** Use seeded RNGs, a fixed dt, and precomputed data. The same step gives the same picture in every window and every run.
3. **Exportable.** When `useNav().isPrintMode` is true, set tween durations to 0, do not run rAF loops, and render the settled state for each click (`slidev export --with-clicks` captures each one).
4. **Reversible.** Stepping backwards produces exactly the previous state. This follows from rule 1, so never accumulate state across clicks.
5. **Lifecycle.** Start continuous loops in `onSlideEnter` and stop them in `onSlideLeave`. Do not drive animation from `onMounted`, because Slidev keeps slide instances alive. One-time static drawing on mount plus a `watch` is fine.
6. **Declare clicks.** If a component consumes clicks without `v-click` children, set `clicks: N` in that slide's frontmatter.
7. **Live sliders are extras.** Slidev syncs navigation, clicks, and drawings between windows, *not* component state. A slider moved in one window does not move in the others. The narrative must work from click presets alone. Sliders are for mirrored-screen demos and Q&A.
8. **Reduced motion.** Respect `prefers-reduced-motion` (the tokens set durations to 0).

Skeleton:

```vue
<!-- components/SpectralCut.vue : click 0 field, 1 spectrum cut, 2 resolution swap -->
<script setup lang="ts">
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'
import { useTransition, TransitionPresets } from '@vueuse/core'
import * as d3 from 'd3'

const props = defineProps<{ kmax: number }>()
const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()

const target = computed(() => ($clicks.value >= 1 ? props.kmax : 64))   // preset per step
const kShown = useTransition(target, {
  duration: 900,
  easing: TransitionPresets.easeInOutCubic,
  disabled: isPrintMode,              // export: jump straight to the settled state
})
const x = d3.scaleLinear([0, 1], [0, 900])
// sampleTruncated(k): your real math — returns [s, v] samples of the field keeping modes ≤ k
const path = computed(() => d3.line()(sampleTruncated(kShown.value).map(([s, v]) => [x(s), 200 - 80 * v])))
</script>

<template>
  <svg viewBox="0 0 900 404" class="w-full">
    <path :d="path" fill="none" stroke="var(--c-field)" stroke-width="2.5" />
    <g :class="$clicks >= 1 ? '' : 'is-dim'" class="layer"><!-- spectrum panel --></g>
  </svg>
</template>
```

## 3. Construct mapping

| Manim construct | Web equivalent | Notes |
|---|---|---|
| `Mobject`, `VGroup` | SVG element / `<g>`, Vue component | Group by role so a whole layer can be dimmed with one class |
| `Text` (font Menlo) | HTML text, proportional sans | Use `.num` for live numbers |
| `MathTex`, `Tex` | KaTeX (`$…$`, `$$…$$`) | Macros in `setup/katex.ts` |
| `{{ }}` term groups, `get_part_by_tex` | `\htmlClass{t-name}{…}` inside one KaTeX expression | Keeps correct TeX spacing (splitting into separate renders breaks operator spacing). Needs the `trust` setting in §4 |
| `TransformMatchingTex` | Same term classes across steps. Persistent terms keep their position, changed terms cross-fade (`--t-med`). Or line-by-line `$$ {1\|2\|all}` for derivations | Do not try to fly glyphs. Identity is carried by color and position |
| `Write` / `Create` | Fade-in (`v-click`). For strokes: `stroke-dasharray` draw-on via CSS | Draw-on only for curves whose *drawing order* means something (a trajectory, a time series) |
| `FadeIn(shift=…)` | `v-click` + `v-motion` (`:initial`/`:enter`) | Shift ≤ 20 px |
| `Transform`, `ReplacementTransform` | Tween the parameter + `computed` path (§1). Or `<Transition>` between keyed elements | |
| `LaggedStart` | Per-item `transition-delay` (index × 40–80 ms) | Keep the total under ~1 s |
| `Indicate`, `Circumscribe` | `v-mark` (circle, underline, box, highlight) | Built in, uses rough-notation |
| `SurroundingRectangle`, `Brace` | `v-mark.box`, a KaTeX `\underbrace{}_{\text{label}}`, or an SVG rect/path from `getBBox()` | Labels attach to the target |
| `Arrow`, `DashedLine`, `CurvedArrow` | SVG `<path>` + `<marker>` | One shared marker per color |
| `Axes`, `c2p`, `NumberPlane` | `d3.scaleLinear` / `scaleLog`, `d3.axisBottom` or hand-drawn ticks | Axis and grid use `.is-grid` |
| `axes.plot`, `ParametricFunction` | `d3.line()` over sampled points from the real function | Sample densely enough for curvature (≥ 200 pts) |
| `ArrowVectorField` | SVG arrows on a sample grid from the field function | ≤ ~400 arrows in SVG |
| `StreamLines` / particle systems | Canvas 2D particle advection with a fixed dt (rAF) | Canvas once particles exceed ~1–2k |
| Heatmap (`interpolate_color` grid) | Canvas `ImageData` or SVG rects (≤ ~2k cells) + `d3.interpolateViridis` / diverging maps | Always with a colorbar |
| `DecimalNumber`, `Integer`, `Variable` | Text bound to a reactive value, `d3.format` | Fixed decimals, `.num` |
| `add_updater(dt)` | `useRafFn` (vueuse), started and stopped by slide hooks | Not in print mode |
| `MovingCameraScene` zoom/pan | Tween the SVG `viewBox` | Keep the parent visible and dimmed (persistent context) |
| `ThreeDScene` | Avoid. A 2D projection or slices, or a precomputed camera path | `math-visualization.md` §8 |
| `rate_func=smooth` / `linear` | `--ease` / `linear` (linear when the swept variable is time) | |
| `fade_all()` at scene end | Slide boundary + `transition: fade` | |
| Bridge text between scenes | A SECTION slide with a question | |
| Caption zone (bottom 20%) | Speaker notes. The bottom band holds provenance only | |
| Section title card | `layout: section` | |

## 4. KaTeX setup for term-level control

```ts
// setup/katex.ts
import { defineKatexSetup } from '@slidev/types'

export default defineKatexSetup(() => ({
  trust: (ctx: { command: string }) => ctx.command === '\\htmlClass',  // only this, nothing else
  strict: false,
  macros: {
    '\\R': '\\mathbb{R}',
    '\\L': '\\mathcal{L}',
    '\\G': '\\mathcal{G}',
    '\\dd': '\\mathrm{d}',
  },
}))
```

Driving dim-and-reveal from clicks with no component:

```md
---
clicks: 3
---
<div :class="`eq-step-${$clicks}`">

$$ \htmlClass{t-v}{v_{t+1}} = \htmlClass{t-sig}{\sigma}\big(\htmlClass{t-W}{W v_t} + \htmlClass{t-K}{\mathcal{K}_\phi v_t}\big) $$

</div>

<style>
/* step 0: whole equation · 1: dim all · 2: reveal K (learned) · 3: undim, K keeps its color */
[class^="eq-step-"] :deep([class^="t-"]) { transition: opacity var(--t-fast), color var(--t-fast); }
.eq-step-1 :deep([class^="t-"]),
.eq-step-2 :deep([class^="t-"]:not(.t-K)) { opacity: var(--op-context); }
.eq-step-2 :deep(.t-K), .eq-step-3 :deep(.t-K) { color: var(--c-learned); }
</style>
```

KaTeX color commands accept only literal colors, not `var(--…)`. Use `\htmlClass` with CSS for semantic colors, so dark and light schemes both work.

## 5. SVG vs Canvas vs HTML

- **SVG (default)**: diagrams, plots, arrows, fewer than ~2k elements. Crisp at any scale, styled with tokens, exports cleanly to PDF.
- **Canvas 2D**: dense fields, particles, large heatmaps, per-frame simulation. Size the backing store to CSS size × `devicePixelRatio` (and account for Slidev's slide scale) to avoid blur. Draw synchronously whenever step or parameters change, not only inside rAF, so export captures a frame.
- **HTML/KaTeX overlay**: math and labels on top of SVG/Canvas, absolutely positioned in the same coordinate frame. Prefer this to `<foreignObject>`, which has export and scaling quirks.
- **WebGL/three.js**: only with justification. It is not installed.

## 6. Instructions from the 3brown1blue skill that do not apply to live research talks

| Vendor instruction | Why unsuitable live | Replacement here |
|---|---|---|
| Narration script with timestamps (Gate 1), voiceover backends, TTS, `compose_voiceover`, beat-aware audio | There is a live speaker. Fixed timing fights questions and pacing | Speaker notes with `[click]` markers, rehearsal with the timer |
| `self.wait()` durations, hold-time tables in seconds, "animation starts 0.3–0.5 s before narration" | The presenter controls pauses | Click beats + the CSS duration table (`math-visualization.md` §7). The see-then-hear idea survives: click first, then speak |
| Graduate pacing: 165–185 wpm, 0.5 s reveals, 10–12 scenes in 12–18 min | Video density. Live talks need slower delivery and fewer, richer slides | ~1–2 min per content slide, time budget per section (`paper-talk.md` §1) |
| Caption zone: bottom 20% reserved for subtitles | Wastes a fifth of the canvas | Notes. Bottom band for provenance |
| Monospace for all text (Menlo) | Workaround for Manim/Pango kerning | Proportional sans. Tabular numerals for numbers |
| Vary the dominant color every scene | Breaks semantic color binding | Vary template, weight, and technique instead |
| Every scene must use ValueTracker/camera/heatmap; "visual variety minimums" per scene | Pushes toward decorative motion. Research slides can be static | ≥ 5 techniques across the talk. Animate only when order matters |
| Emotional anchoring with charged verdicts ("Utter trash") | Tone mismatch in a research seminar | Precise, honest verdicts ("diverges after t ≈ 2", "fails OOD"). Personality comes from the presenter |
| "Show the punchline / accuracy number" without protocol | Rigor gap | Result + dataset/metric/grid/seeds in the source band |
| Parallel per-scene agents, agent prompt structure, post-generation fix cycle | Built for 15 separate render files. A deck shares one design contract and narrative | Single-threaded build following the plan. Delegate at most isolated heavy components |
| `browser-use` CLI for research | Not installed. Third-party tool | Paper PDFs and the tools available in the session |
| Render, quality, ffmpeg, `concat_scenes`, frame audit, 720p minimums | Video pipeline | `slidev dev`, click-through audit, `slidev export --with-clicks` |
| `fade_all()` at the end of every scene; `frozen_frame=False`; Manim crash gotchas | Manim-specific | Slide transitions. The click-state contract |
| Remotion integration | Video composition | Not needed |
| Absolute frame units and coordinate budgets (x ≤ 5.5, y ≤ 3.2) | Manim frame geometry | Canvas regions in px (`design-system.md` §1) |
| DIM opacity "0.1, never 0.3" vs principles' 0.4/0.15 (conflict in the source) | Depends on display | Tokens per scheme, calibrated on the real projector |

## 7. Third-party code in ` vendor/3brown1blue/`: inspection status

Inspected (read, **not executed**):
- `skill/scripts/render_scene.sh`: runs `manim` on a scene file. `concat_scenes.sh`: ffmpeg concatenation of rendered MP4s. `audit_video.sh`: extracts frames from rendered MP4s. All of these are video-only and irrelevant here.
- `skill/scripts/safe_manim.py`: Manim wrapper helpers for known crash gotchas. Irrelevant.
- `skill/templates/style.py`: Manim palette and helpers. Its ideas (entity colors, role annotation, glow dot) are adapted into the tokens and the math-visualization rules.

Not inspected and not needed: the Python package under `src/three_b1b/*.py` (CLI, generation, voiceover, TTS bridges) and `videos/*`. **Do not run, install, or import any of it.** If a future need arises, read the specific file fully first and report what it does before executing anything.
