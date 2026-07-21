<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="banner-dark.svg">
    <img alt="code-flow-diagram — source code into an illustrated, drill-down flowchart" src="banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="type: claude skill" src="https://img.shields.io/badge/type-claude_skill-534AB7?style=flat-square">
  <img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-1D9E75?style=flat-square">
  <img alt="files: 1 required" src="https://img.shields.io/badge/required_files-1-B4B2A9?style=flat-square">
  <img alt="output: interactive" src="https://img.shields.io/badge/output-interactive-D85A30?style=flat-square">
</p>

<p align="center">
  <a href="#the-problem">problem</a> &nbsp;·&nbsp;
  <a href="#the-procedure">procedure</a> &nbsp;·&nbsp;
  <a href="#the-shape-vocabulary">vocabulary</a> &nbsp;·&nbsp;
  <a href="#what-it-produces">output</a> &nbsp;·&nbsp;
  <a href="#install">install</a> &nbsp;·&nbsp;
  <a href="#limits">limits</a>
</p>

<br/>

## The problem

Ask a model to diagram your code and you usually get a table of contents wearing a
costume. Boxes containing function names. Subtitles containing line numbers. Arrows
containing nothing. It looks thorough, and it teaches nothing, because the reader still
has to open the file to learn why any of it happens.

<table>
<tr><th align="left" width="120"></th><th align="left">Typical output</th><th align="left">This skill</th></tr>
<tr><td><b>box title</b></td><td><code>make_derivatives()</code></td><td>Generate the next keyframe from the last one</td></tr>
<tr><td><b>subtitle</b></td><td><code>lines 425–478</code></td><td>Reference advances; only the bias changes</td></tr>
<tr><td><b>between boxes</b></td><td>an arrow</td><td>the named object crossing the boundary</td></tr>
<tr><td><b>loops</b></td><td>implied</td><td>drawn, labelled with its iteration count</td></tr>
<tr><td><b>also produces</b></td><td>—</td><td>a list of places the code contradicts its own flags</td></tr>
</table>

<br/>

## The procedure

The order **is** the method. Three of the four steps happen before anything is drawn.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="procedure-dark.svg">
    <img alt="Four steps: read every file, name the artifacts, find the loop, then draw and report" src="procedure-light.svg" width="100%">
  </picture>
</p>

<details open>
<summary><b>1 · Read every file</b></summary>
<br/>

Not the neighbourhoods of the grep hits — the full bodies, the helper modules, the
argument defaults. Defaults decide which branch is the *normal* path, and the normal
path is what the diagram should foreground. Docstrings drift; where a docstring and the
code disagree, the code wins and the disagreement gets reported.

</details>

<details open>
<summary><b>2 · Name the artifacts</b></summary>
<br/>

List the concrete objects that pass between stages. Not "the data" — *a coloured image*,
*a segmentation mask*, *a packed latent*, *an additive bias matrix*, *a saved file plus a
CSV row*. If two consecutive stages cannot be joined by naming the thing crossing between
them, the boundary is in the wrong place; move it and try again. This chain is the
skeleton, and each stage's sub-diagram opens with the previous stage's output.

</details>

<details open>
<summary><b>3 · Find the loop</b></summary>
<br/>

Determine exactly which stages repeat and which run once, then draw that boundary as a
container with its iteration count on it. This is rarely cosmetic. Being *outside* the
loop means being frozen while everything else moves, which is usually the most contested
design claim in the whole file.

</details>

<details open>
<summary><b>4 · Draw, then report the divergences</b></summary>
<br/>

The diagram is the deliverable. The list of places where behaviour differs from what the
flags, docstrings and receipt files imply is often the more valuable one — a fast path
that quietly changes semantics at zero, an option written to disk but never read, a cache
smaller than the number of entries it will be asked for, cleanup that never runs.

</details>

<br/>

## The shape vocabulary

Shape carries type, so colour is free to carry role. Fixed before drawing, consistent
across every stage of the output.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="vocabulary-dark.svg">
    <img alt="Shape vocabulary: image, cutout, mask, latent, tokens, sequence, bias matrix, layers, knob, inert state, written artifact" src="vocabulary-light.svg" width="100%">
  </picture>
</p>

Extend the table when a domain needs it. Never reuse one shape for two meanings.

<br/>

## What it produces

A stage map with the loop drawn as a container. Click any stage and it opens its own
flowchart, beginning with the artifact the previous stage handed it and ending with its
own. Beneath that, a short prose block on what breaks if the stage is removed.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="preview-dark.svg">
    <img alt="Preview: a stage map on the left with a dashed loop container, and an opened stage detail on the right showing in and out artifacts" src="preview-light.svg" width="100%">
  </picture>
</p>

Every node must survive one test — *if I delete this, what goes wrong?* If the answer is
"nothing, it's a helper call", it gets merged into its neighbour.

```mermaid
flowchart LR
    A["read the call graph<br/><i>in full</i>"] --> B["artifact chain<br/><i>what crosses each edge</i>"]
    B --> C["loop boundary<br/><i>frozen vs moving</i>"]
    C --> D["stage map"]
    D --> E["stage detail<br/><i>in → steps → out</i>"]
    E --> F["why this stage exists"]
    C --> G["divergence report"]
    F -.->|another stage| D
```

<br/>

## Install

**Claude Code** — the repository is flat, so it drops straight in:

```bash
git clone https://github.com/<you>/code-flow-diagram.git \
  ~/.claude/skills/code-flow-diagram          # every project

git clone https://github.com/<you>/code-flow-diagram.git \
  .claude/skills/code-flow-diagram            # this repository only
```

Restart Claude Code. `SKILL.md` is the only file that has to be there; everything else is
documentation and the artwork generator.

**Claude.ai / desktop** — add the folder through the Skills section in settings.

> [!NOTE]
> Skill installation paths change as the product does. If the path above doesn't take,
> check the current Claude documentation rather than trusting this README.

<br/>

## Use

It should fire on its own. Phrases that reach it:

```
visualize the train_step path
what is actually happening inside this pipeline
walk me through what runs when I pass --fast-mode
map this module before I refactor it
```

To force it: **"use the code-flow-diagram skill on `pipeline.py`"**.

Point it at an *operation*, not a repository. "Diagram this 40k-line codebase" produces
mush. "Diagram what happens when `--resume` is set" produces something you can hand to a
collaborator.

<br/>

## Scale honesty

Schematic shapes compress. A patch grid drawn as sixteen cells may stand for fifteen
hundred; five stacked bars may stand for fifty-seven layers. Whenever the drawn count
differs from the real one by more than roughly an order of magnitude, the skill is
required to say so in prose and put the real number on the stage map or the loop label.
A diagram that leaves you with the wrong sense of scale has failed even if every arrow is
correct.

<br/>

## Limits

<table>
<tr><td width="30"><b>▸</b></td><td><b>Assumes a discernible loop and a roughly linear artifact chain.</b><br/>Good for pipeline stages, a training step, a request lifecycle. Poor for genuinely graph-shaped code — an event system with many independent handlers, a wide class hierarchy — because there is no single chain to hang the stages on.</td></tr>
<tr><td><b>▸</b></td><td><b>Reading cost scales with the call graph.</b><br/>For a path reaching thirty files, the read step dominates. That is the intended trade, not a bug, but it is a real cost.</td></tr>
<tr><td><b>▸</b></td><td><b>No static analysis.</b><br/>It reads like a careful human and inherits a careful human's blind spots: dynamic dispatch, monkeypatching and reflection can hide edges. Say so when you know they're present.</td></tr>
<tr><td><b>▸</b></td><td><b>Needs a surface that renders inline HTML and SVG.</b><br/>In a plain terminal you get the structure and the prose, not the interactive drill-down.</td></tr>
</table>

<br/>

## Regenerating the artwork

Every SVG in this repository is generated. Edit `make_assets.py` and run it — standard
library only, no folders, output written flat beside the script.

```bash
python make_assets.py     # writes 8 files: {banner,procedure,vocabulary,preview}-{light,dark}.svg
```

Each figure ships in a light and a dark variant, paired with `<picture>` so GitHub swaps
them with the reader's theme.

<br/>

## Contributing

The two most useful contributions are **new entries in the shape vocabulary** for domains
this doesn't yet cover — compilers, distributed systems, embedded, data engineering — and
**counter-examples**: code paths where the procedure produced a misleading diagram. The
second kind is worth more than the first.
