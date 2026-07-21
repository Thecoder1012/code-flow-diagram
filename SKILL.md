<h1 align="center">code-flow-diagram</h1>

<p align="center">
  A Claude skill that turns source code into an illustrated, drill-down flowchart —<br/>
  one that explains <em>why</em> each stage exists, not just which function it calls.
</p>

<p align="center">
  <a href="#install"><img alt="type: claude skill" src="https://img.shields.io/badge/type-claude%20skill-6b5bd6"></a>
  <a href="LICENSE"><img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-444"></a>
  <img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-4a8">
</p>

---

## The problem

Ask a model to diagram your code and you usually get a table of contents wearing a
costume: boxes containing function names, subtitles containing line numbers, arrows
containing nothing. It looks thorough. It teaches nothing, because the reader still has
to open the file to learn why any of it happens.

|  | Typical output | This skill |
|---|---|---|
| Box title | `make_derivatives()` | "Generate the next keyframe from the last one" |
| Subtitle | `lines 425–478` | "Reference advances; only the bias changes" |
| Between boxes | an arrow | the named object crossing the boundary |
| Loops | implied | drawn, labelled with its iteration count |
| Extra output | — | a list of places the code disagrees with its own flags |

## The procedure

The order is the method. Three of the four steps happen before anything is drawn.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/procedure-dark.svg">
  <img alt="Four steps: read every file, name the artifacts, find the loop, then draw and report" src="assets/procedure-light.svg">
</picture>

**Read every file.** Not the neighbourhoods of the grep hits — the full bodies, the
helper modules, the argument defaults. Defaults decide which branch is the *normal*
path, and the normal path is what the diagram should foreground. Docstrings drift; the
code wins.

**Name the artifacts.** List the concrete objects that pass between stages. Not "the
data" — *a coloured image*, *a segmentation mask*, *a packed latent*, *an additive bias
matrix*, *a saved file plus a CSV row*. If two consecutive stages can't be joined by
naming the thing crossing between them, the boundary is in the wrong place. This chain
is the skeleton; each stage's sub-diagram opens with the previous stage's output.

**Find the loop.** Determine exactly which stages repeat and which run once, then draw
that boundary with its iteration count on it. This is rarely cosmetic — being *outside*
the loop means being frozen while everything else moves, which is usually the most
contested design claim in the code.

**Draw, then report the divergences.** The diagram is the deliverable; the list of
places where the code's behaviour differs from what its flags and receipts imply is
often the more valuable one.

## The shape vocabulary

Shape carries type, so colour is free to carry role. The vocabulary is fixed before
drawing and stays consistent across every stage of the output.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/vocabulary-dark.svg">
  <img alt="Shape vocabulary: image, cutout, mask, latent, tokens, sequence, bias matrix, layers, knob, inert state, written artifact" src="assets/vocabulary-light.svg">
</picture>

Extend the table when a domain needs it. Never reuse one shape for two meanings.

## Output structure

```mermaid
flowchart TD
    A["Stage map<br/><i>5–8 stages, loop drawn as a container</i>"] --> B["Stage detail<br/><i>opens on the previous stage's output</i>"]
    B --> C["Why this stage exists<br/><i>what breaks without it</i>"]
    C -.->|select another stage| A
    B --> D["Shape legend<br/><i>always visible</i>"]
```

Every node in a stage detail must survive one test: *if I delete this, what goes wrong?*
If the answer is "nothing, it's a helper call", it gets merged into its neighbour.

## Install

**Claude Code** — clone into your skills directory:

```bash
# available in every project
git clone https://github.com/<you>/code-flow-diagram.git \
  ~/.claude/skills/code-flow-diagram

# or scoped to one repository
git clone https://github.com/<you>/code-flow-diagram.git \
  .claude/skills/code-flow-diagram
```

Restart Claude Code. Only `SKILL.md` is required — the rest of this repo is
documentation and the asset generator.

**Claude.ai / desktop** — add the folder through the Skills section in settings.

> Skill installation paths change as the product does. If the path above doesn't take,
> check the current Claude documentation rather than assuming this README is right.

## Use

It should trigger on its own. Phrases that reach it:

- "visualize the `train_step` path"
- "what is actually happening inside this pipeline"
- "walk me through what runs when I pass `--fast-mode`"
- "map this module before I refactor it"

To force it: *"use the code-flow-diagram skill on `pipeline.py`"*.

Point it at an operation, not a repository. "Diagram this 40k-line codebase" produces
mush; "diagram what happens when `--resume` is set" produces something you can hand to
a collaborator.

## Scale honesty

Schematic shapes compress. A patch grid drawn as sixteen cells may represent fifteen
hundred; a stack of five bars may stand for fifty-seven layers. Whenever the drawn count
differs from the real one by more than roughly an order of magnitude, the skill is
required to say so in prose and to put the real number on the stage map or the loop
label. A diagram that leaves you with the wrong sense of scale has failed even if every
arrow is correct.

## Known limitations

- **Assumes a discernible loop and a linear-ish artifact chain.** Good for pipeline
  stages, a training step, a request lifecycle. Poor for genuinely graph-shaped code —
  an event system with many independent handlers, or a wide class hierarchy — because
  there is no single chain to hang the stages on.
- **Reading cost scales with the call graph.** For a path that reaches thirty files, the
  read step dominates. That is the intended trade, not a bug, but it is a real cost.
- **No static analysis.** It reads like a careful human, so it inherits a careful
  human's blind spots: dynamic dispatch, monkeypatching, and reflection can hide edges.
  Call those out when you know they're present.
- **Rendering assumes an environment that can display inline HTML/SVG widgets.** In a
  plain terminal you get the structure and the prose, not the interactive drill-down.

## Repository layout

```
code-flow-diagram/
├── SKILL.md                  the skill itself — the only required file
├── README.md
├── LICENSE
├── assets/
│   ├── make_assets.py        regenerates the SVGs below
│   ├── procedure-{light,dark}.svg
│   └── vocabulary-{light,dark}.svg
└── examples/
    └── worked-example.md     a full walkthrough on a synthetic pipeline
```

Regenerate the artwork after editing `make_assets.py`:

```bash
python assets/make_assets.py
```

No dependencies beyond the standard library.

## Contributing

The most useful contributions are **new entries in the shape vocabulary** for domains
this doesn't cover yet — compilers, distributed systems, embedded, data engineering —
and **counter-examples**: code paths where the procedure produced a misleading diagram.
The second kind is more valuable than the first.

## License

MIT. See [LICENSE](LICENSE).
