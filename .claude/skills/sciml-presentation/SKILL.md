---
name: sciml-presentation
description: Plan, design, and build interactive, mathematically rigorous scientific-ML / AI-for-physics research talks in Slidev, using 3Blue1Brown-style visual storytelling (Vue + SVG/Canvas + KaTeX, click-driven animation). Use when the user wants to create or revise a research presentation, paper explanation, seminar talk, or a single explanatory slide/visual for this project, or mentions "3b1b style", "explain this paper", "animate this equation", or SciML topics (PINNs, neural operators, equivariance, surrogate models) in a slide context.
---

# SciML Research Presentations (Slidev × 3Blue1Brown)

Build live research talks where every slide answers one question with the picture made for that question. Rigor and pedagogy are separate checks, and a slide is finished only when it passes both.

This skill is project-specific. It adapts two sources:

- `.claude/skills/slidev/`: Slidev syntax and features. Load its references for any syntax question. It is not duplicated here.
- ` vendor/3brown1blue/` (the folder name starts with a **space**, so quote the path): the Manim video skill at `src/three_b1b/skill/`. This is **source material only**. Its ideas are distilled into `references/`. Do not run its scripts (they render video with manim/ffmpeg/TTS, which this project does not need). See `references/manim-to-web.md` §7.

Do not modify either source skill.

## Reference files (load only what the current step needs)

| File | Load when |
|------|-----------|
| [references/pedagogy.md](references/pedagogy.md) | Choosing what to explain, in what order, for whom (Gates 1–3) |
| [references/paper-talk.md](references/paper-talk.md) | Explaining a paper: talk skeletons, claims ledger, results, SciML vocabulary, plan templates (Gates 1–3) |
| [references/math-visualization.md](references/math-visualization.md) | Designing any equation, derivation, plot, field, or animation (Gates 3, 5) |
| [references/design-system.md](references/design-system.md) | Layout, color, typography, density, tokens (Gates 4–5) |
| [references/manim-to-web.md](references/manim-to-web.md) | Implementing visuals in Vue/SVG/Canvas/KaTeX. Click-state contract. What was dropped from the Manim skill and why (Gate 5) |
| [assets/tokens.css](assets/tokens.css) | Copy into the deck's `styles/` at Gate 4 |

## The workflow: six gates, in order

No slide code is written before Gate 3 passes. Without these gates, decks come out animation-driven (boxes plus text) instead of story-driven. Planning artifacts go in `talk/` at the project root, one subfolder per talk if there are several.

### Gate 0: Brief (ask only what you cannot infer)
Record in `talk/brief.md`:
- Audience mix: physicists, ML researchers, mathematicians, students. AI-for-physics rooms usually have **two half-audiences**, each missing the other's basics. Plan for that.
- Talk type: one paper, own work, survey, or tutorial. Duration, and how much of it is Q&A.
- Venue: projector or screen, how bright the room is, whether you will be online or offline at the venue, and whether a PDF must be sent afterwards.
- The **one sentence** the audience should remember.

### Gate 1: Research notes (`talk/research.md`)
- **Claims ledger**: each claim, where it appears (paper §/Eq/Fig/Table), and its status: *theorem / empirical / conjecture / author's claim / my interpretation*.
- **Notation table**: each symbol, its meaning, type/space, units, and the paper's convention.
- **Assumptions**: regularity, boundary/initial conditions, data distribution, discretization, compute.
- **Numbers**: every number that will appear on a slide, with its source. No number appears on a slide unless it is in the ledger.

Templates: `references/paper-talk.md` §6.

### Gate 2: Spine (`talk/plan.md`, top section)
- The takeaway sentence, the central question, and the narrative arc (discovery / problem→solution / comparison / build-up).
- The **one deep example** that the talk keeps coming back to, seen from several angles.
- The motivating application: lead with the most surprising one this audience will find credible.
- The expert misconception to correct, and the point in the talk where an expert would be tempted to take the shortcut.
- The time budget per section.

### Gate 3: Slide plan (`talk/plan.md`, per slide)
For every slide: the **question it answers**, the representation (*what it looks like / why it must be true / how it is used*), the layout template, the click beats, the visual device, KaTeX strings (checked), the data source, speaker-notes draft, and minutes. Template: `references/paper-talk.md` §7.
Then audit the whole plan against the checklists in `pedagogy.md` §5 and `design-system.md` §8.

### Gate 4: Design contract
- Copy `assets/tokens.css` into `styles/index.css` (or import it from there). Choose dark or light for the venue (`design-system.md` §3).
- Fill in the **entity color table** for this talk (each symbol and its picture share one color) at the top of `plan.md`. Once set, colors are fixed for the whole talk.
- Put project notation macros in `setup/katex.ts` (`manim-to-web.md` §4).
- Set the headmatter: `canvasWidth: 980`, `aspectRatio: 16/9`, local fonts if the venue may be offline, and `duration`.

### Gate 5: Build
1. Slides with static or nearly static content first (title, section cards, takeaway), so the full arc can be clicked through early.
2. Then the reusable visual components in `components/` (one concern per component, data passed as props, state as a pure function of the click step).
3. Then the hero visuals: the deep example and the key-insight slide.
4. Write speaker notes with `[click]` markers as you go, not at the end.

Follow the click-state contract in `manim-to-web.md` §2 exactly.

### Gate 6: Verify (all four passes, report results honestly)
1. **Rigor**: every equation, number, and claim matches the ledger. Assumptions are stated where they are used. "Schematic" visuals are labeled as schematic. Simplifications are flagged on the slide or in the notes.
2. **Pedagogy**: `pedagogy.md` §5 checklist.
3. **Visual**: run `pnpm dev`, step through every click of every slide (Slidev MCP or the browser tools when available). Check for overflow, overlap, contrast at projector brightness, density ramp, and that no two adjacent slides are the same template.
4. **Live run**: rehearse with the timer and the presenter view. Export with `slidev export --with-clicks` and confirm that every click state renders (no blank Canvas, no mid-tween frames).

## Non-negotiables (summary; details in the references)

1. **One question per slide, and one anchor visual that stays on screen for the whole slide.** The question is asked in the narration or an on-slide question box, and the answer lands in the takeaway line. **Titles are short topic labels**: the concept, method, or model the slide covers (e.g. "Continuous-Time PINN", "Simulation Cost"), not questions or claims. Consecutive slides on the same topic may share a title.
2. **Picture or phenomenon first, equation second.** Concrete before abstract. Pose the problem before the instruction.
3. **Every symbol earns its place.** It is introduced with its reason to exist and labeled on the object itself, in its entity color.
4. **Color is data.** One color means one thing for the whole talk. Use 4–5 colors at most per slide, and never rely on red versus green alone.
5. **Attention is directed by opacity, not by deleting things.** Dim content that sits *beside* new material. Remove content that new material sits *on top of*.
6. **The presenter controls time.** Each click is one visual beat. Animated state = f(click step, live params). It must be deterministic, synced to the presenter view, and exportable.
7. **Animate only when order matters.** Static, well-labeled figures are fine. Motion that carries no meaning is noise.
8. **Honesty is part of rigor.** Say "the paper claims" when that is the evidence level. Show the baseline, the protocol, and the metric. Include limitations. Credit sources on the slide.
9. **Density ramps up and then resolves.** Start sparse, peak at the method or results, end on one sentence.
10. **Reuse before you build.** Use Slidev built-ins (`v-click`, `v-mark`, `$$ {1|2|all}`, layouts) and the installed `d3`, `katex`, and `@vueuse/core`. Add a dependency only when a visual truly needs it, and say so.

## Out of scope for this skill
Generating the final deck in one shot without the gates. Video rendering, voiceover, and TTS. Running anything under ` vendor/`.
