# Pedagogy: deciding what to explain, and when an explanation is finished

Sources: ` vendor/3brown1blue/src/three_b1b/skill/rules/explanation-design.md` (Grant Sanderson, "Designing Math", Config 2026), `pedagogy-checklist.md` (JMM 2023 lecture and the SoME rubric), `visual-design-principles.md`, `animation-design-thinking.md`, and `audiences/graduate.md`. This file adapts them for live research talks.

## 1. The core move: one object, several representations, one question each

A single mathematical object can be drawn many ways, and each drawing answers a different question. The design decision is to pick the representation that fits the question this slide is answering. Do not force one picture to do every job.

| Question the slide answers | Representation | Example (SciML) |
|---|---|---|
| What does it look like? | Find the picture of the abstract claim | A neural operator drawn as a map from a whole input field to a whole output field, not as a stack of layers |
| Why does it *want* to be true? | Give each part a job. Set up the rule and the initial state, then run time forward | Hamiltonian NN: the learned scalar H, its symplectic gradient drawn as a vector field, and the orbits that follow from it |
| How is it used? | Show a global or transform view tied to an application | The same operator applied zero-shot at 4× resolution |

When a later slide asks a different question about the same object, **switch representation**. Pairing a "what" view with a "why" view gives the audience a puzzle and then its resolution. Design the pair, not just one picture.

## 2. Three principles for designing an explanation

1. **Ask "what does it look like?"** Give each symbol a picture before you combine the symbols. This costs almost nothing and usually pays off. Not everything has to be visual, but always ask.
2. **Give every character a motivation.** For each symbol or clause, write a one-line *reason for existence* and show it on the equation (role-labeled terms; see `math-visualization.md` §2). Build belief before proof: "why does it want to be true?" comes before "why is it true?"
3. **Open with the most surprising application this audience will find credible.** Motivation comes before definition. Match the application to the room first, then push past the obvious choice.

Craft moves that go with these:
- **One deep example beats a survey.** Pick one rich example and keep returning to it.
- **Assume maximal curiosity.** Do not water the idea down. Explain the real thing.
- **Separate discovery from definition.** Say aloud when something is a proven fact and when it is a chosen convention or an extension by definition.
- **Give a glimpse and set the scope honestly.** "The full proof takes 40 minutes. Here is the shape of it," and point to the reference.
- **Credit sources on the slide**, not just in the bibliography.
- **Let the visual carry the meta-point.** Keep the example on screen while you state the lesson. Do not cut to a bullet slide titled "Principle 1."

## 3. Order of presentation

- **Concrete before abstract.** Fill the audience's head with data from one level of abstraction *below* the target before stating the target. Experts think top-down, so an abstraction-first slide feels natural to write and is wrong for newcomers.
- **Problem before instruction.** Pose a question and give the room a real moment to think. In a live talk this is an actual question to the audience, which works better than the pause a video can offer. Learning research reports that this helps conceptual understanding and transfer.
- **Rediscoverable derivations.** Each step should feel like the next thing the audience was about to try. If a step looks arbitrary, add *discovery fiction*: a plausible chain of naive idea → flaw → fix that leads to the construction. Label it as a motivating story, not as history.
- **Known → domain-standard → novel.** For equations and methods, start from what the audience knows and finish with the contribution.
- **Cognitive load.** About 3 new ideas, then consolidate: a recap visual, a "where are we" breadcrumb, or putting all three on screen together before adding more.
- **Physics: phenomenon first.** Show the system behaving before any variable is named. **ML: forward pass before loss.** A loss means nothing until data has flowed through the model.

## 4. Audience calibration (live seminar, AI-for-physics)

Do not assume the audience has read this paper, knows its notation, or knows the specific sub-problem. Do assume they are smart and impatient with padding.

The room is usually split in two:
- Physicists may not know: inductive bias as a design term, the distinction between train/val/test, what an ablation shows, attention, scaling laws.
- ML researchers may not know: weak forms, boundary-condition types, conservation and symmetry as constraints, stiffness, CFL, why nondimensionalization matters.

**Lower the floor on both sides without slowing down.** Give a one-picture gloss for the other half's basics (about 15 s each), then move on. Done well, lowering the floor raises the ceiling: the clear picture often exposes the real research question.

Graduate-level rules that carry over:
- Start from *the delta*: what is new, what was wrong before, and what this changes. Background only as far as the method needs.
- State a new definition formally first, then give a one-line geometric or mechanistic gloss.
- Use the paper's notation. Flag non-standard notation once.
- Mark analogies explicitly as analogies, never as the mechanism.
- **Misconception step (required for expert rooms).** State the plausible expert belief, show where it predicts wrongly, identify the assumption that breaks, then give the corrected framing. Place it where an expert would be tempted to take the shortcut, not at the very start.
- Take a critical stance. Use "the paper claims" vs "the paper shows". Name weaknesses. End on what remains open, not on "and that's how it works."
- Avoid "clearly", "obviously", "it is easy to show", "basically", and "essentially" when the statement is only approximately true.

## 5. The pedagogy checklist (a second "done" test alongside rigor)

Rigor has a clean completion test: every term is defined and every claim is justified. Pedagogy does not, so it is easy to stop at "rigorous." Check these before calling a slide or talk finished:

1. Does each definition have a motivating example *before* it?
2. Do the derivations feel rediscoverable rather than handed down?
3. Does it feel personal: a presenter with a point of view, not a neutral readout?
4. Is each core idea given a diagram? (Drawing it often improves *your* understanding. A sketch is enough for the first draft.)
5. Do concrete examples come before abstractions?
6. Is there a motivating question before the instruction, with at least one real audience question every ~10 minutes?
7. Is there a compelling reason to care by the end of the intro?

SoME rubric as a second lens:
- **Motivation**: is it clear early why this matters?
- **Clarity**: is jargon explained, and are the goals easy to follow?
- **Novelty**: is the presentation fresh?
- **Memorability**: what will the audience remember months later?

Weight novelty and memorability. Other checklists rarely test them.

Process:
- **Test on a real person before polishing.** A five-minute sample explanation to one colleague will show where people light up or get lost.
- **Visual-first authoring is allowed.** Playing with a visualization can give you the framing. The narrative structure (Gate 3) is still written before the final build.
- **"How would you draw this?" inside out.** For the one or two formulas that deserve it, unpack from the innermost term outward and demand a picture for each piece. It is too slow to do for every formula.
- **Honest hand-waving.** Teach the truth and nothing but the truth, though not the whole truth. Flag each simplification when you make it (a "convenient lie vs truth" split, or a note on the slide).
- **Length is not the enemy; verbosity is.** A longer path of rediscovery can stick better.
