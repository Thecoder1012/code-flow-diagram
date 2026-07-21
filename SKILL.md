---
name: code-flow-diagram
description: Turn source code into an interactive, illustrated flowchart that shows what actually executes and why, with drill-down sub-flowcharts per stage. Use this skill whenever the user asks to visualize, diagram, map, chart, or "show the flow of" code, a function, a pipeline, an operation, a CLI flag's code path, or a module — and also when they ask "what is happening inside X", "walk me through this code", "explain this pipeline visually", "how does this run end to end", or when reviewing an unfamiliar codebase where a picture would land faster than prose. Trigger it even when the user does not say the word "diagram", as long as they are asking to understand execution rather than to edit code.
---

# Code to flow diagram

Produce a diagram a researcher can read instead of the code, that does not lie about
what the code does.

The failure this skill exists to prevent: a diagram that is a **restatement** of the
source — boxes containing function names, subtitles containing line numbers, arrows
containing nothing. That artifact is a table of contents wearing a costume. It looks
thorough and teaches nothing, because the reader still has to open the file to learn
why any of it happens.

The output instead answers, for every stage: *what came in, what goes out, and what
breaks if this stage is deleted.*

## Non-negotiable order of work

**1. Read everything before drawing anything.**
Grep for the entry symbol, then open every file it reaches. Read the full function
bodies, not the neighbourhoods of the grep hits. Follow the call into helper modules
and read those in full too. If a branch depends on a CLI flag or config key, read the
argument definition and its default — defaults decide which path is the *normal* path,
and the normal path is what the diagram should foreground.

Never draw from a filename, a docstring, or an assumption about what a well-named
function probably does. Docstrings drift; the diagram must describe the code that runs.
If a docstring and the code disagree, the code wins and the disagreement is worth
reporting to the user.

**2. Write the artifact chain before writing any node.**
List, in order, the concrete things that pass between stages. Not "the data" — the
actual object: *a coloured image*, *a segmentation mask*, *a packed latent*, *a token
sequence with four labelled regions*, *an additive bias matrix*, *a saved PNG plus a
CSV row*. If two consecutive stages cannot be joined by naming the object crossing
between them, the stage boundary is in the wrong place. Move it and try again.

This chain is the skeleton. Every stage's sub-diagram opens with the previous stage's
output and closes with its own.

**3. Find the loop boundary.**
Almost every real code path has one: a per-item loop, a retry, a denoising step, a
recursion. Determine exactly which stages are inside it and which run once. Draw that
boundary as a labelled container with the iteration count on it
("once per run" / "once per hop, 5 hops per shot" / "57 layers × every step").

The boundary is not decoration — it is usually the most contested design claim in the
code. Something being outside the loop means it is frozen while everything else moves.
Say so.

**4. Only now, draw.**

## Structure of the output

A single interactive widget with three levels:

- **Stage map** — 5 to 8 stages, clickable, with the loop container drawn around the
  repeating ones. Subtitles here are the stage's *purpose in four words*
  ("refuse bad configs", "who to look like", "the actual lever"), never its function
  name.
- **Stage detail** — clicking a stage renders its own flowchart: an `in` artifact chip,
  4 to 6 steps, an `out` artifact chip. Branches render as two side-by-side boxes that
  converge.
- **Why this stage exists** — a short prose block beneath the detail, in the widget so
  it changes with the selection. Two to four sentences on what problem the stage
  solves, what was tried and rejected, and what silently breaks without it.

Keep a shape legend visible. The reader should be able to decode the picture without
scrolling back.

## Shape vocabulary

Fix the vocabulary before drawing, keep it consistent across every stage, and let shape
carry type so colour is free to carry role.

| Shape | Means |
|---|---|
| Square with a figure on a coloured field | an image, in a scene |
| Square with a figure on flat grey | a cutout — subject isolated from background |
| Square, dark field, white figure | a mask or segmentation |
| Wide rectangle ruled into a grid | a latent / an array with spatial extent |
| Grid of small squares, some highlighted | discrete tokens or patches, with a labelled subset |
| Horizontal bar split into coloured segments | a sequence with named regions |
| Square with a shaded edge band | a matrix whose *structure* is the point (masks, biases, attention) |
| Stack of thin bars | repeated layers or workers |
| Slider with a filled portion | a scalar knob, a strength, a threshold |
| Dashed square with a slash | an inert / disabled / passthrough state |
| Page with ruled lines | a written artifact — log, CSV, config, receipt |

Extend the table when the domain needs it. Do not silently reuse a shape for two
meanings.

Colour rule: pick two or three ramps and bind them to *role*, not to sequence. A
workable default is neutral for guards and bookkeeping, one ramp for one-time setup,
another for per-iteration work, and a single distinct ramp reserved for the one stage
that constitutes the actual mechanism — the reader should be able to find that stage by
colour alone.

## Writing the node text

- Title = an **action with a subject**, in the reader's language, not the code's.
  "Separate character from scene", not `rmbg_mask()`. "Push the anchor's background out
  of reach", not `col[c0:] = NEG_BLOCK`.
- Subtitle = the consequence or the mechanism in one clause, under about fifty
  characters. It should add information, not restate the title.
- No line numbers in boxes. No function names in boxes. No file paths in boxes.
- Every node must survive the test: *if I delete this node, what goes wrong?* If the
  answer is "nothing, it's a helper call", merge it into its neighbour.
- Branch boxes get shorter text — roughly twenty-five characters per line.

If the user explicitly wants line references, put them in a separate collapsible layer
or in the prose reply. They are provenance, not explanation, and mixing the two produces
the failure mode at the top of this file.

## Scale honesty

Schematic shapes compress. A patch grid drawn as sixteen cells may represent fifteen
hundred; a stack of five bars may represent fifty-seven layers. Whenever the drawn
count differs from the real count by more than about an order of magnitude, say so in
the prose reply, and put the real number in the stage-map subtitle or the loop label.
A diagram that leaves the reader with the wrong sense of scale has failed even if every
arrow is correct.

## Report the disagreements

While reading, keep a list of places where the code's behaviour diverges from what a
reasonable reader would expect from the flags, the docstring, or the receipts it writes.
Typical finds: a fast path that silently changes semantics when a value is zero; an
option recorded in an output file but never read by the code that would apply it; a
cache whose capacity is smaller than the number of distinct entries it will be asked for;
cleanup that never runs.

Report these in the prose reply beneath the diagram, phrased as consequences for the
user's work ("this arm of your ablation is not the baseline you think it is"), not as
style notes. This is often the most valuable output of the whole exercise — the diagram
is what makes the divergences visible.

## Rendering notes

- One widget, JS-driven stage selection. Render sub-diagrams from a data structure with
  a small layout function rather than hand-placing coordinates seven times; hand
  placement is where overlapping boxes come from.
- Compute the viewBox height from the laid-out content, never guess it.
- Check text width against box width before committing: roughly 8px per character at
  14px, 7px at 12px.
- Every arrow must be checked against every box already placed. Route around with an
  L-bend rather than crossing.
- The loop's return arrow should be visually distinct (dashed) and labelled with what
  is being carried back.

## When not to use this

- The user wants the code *changed* — that is a review or an edit, not a diagram.
- The subject is a data schema or entity relationships — that is an ERD.
- The subject is one short function with no branches — prose is faster and the user
  should be told so.
