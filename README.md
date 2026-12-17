# homework-guide

A [Claude Code](https://claude.com/claude-code) skill that turns a problem set into an
**interactive, diagram-first study guide**: a single self-contained HTML page you step
through with the arrow keys.

- **Left:** the worked solution, with the current step highlighted, and a pinned diagram
  above it. The part of the circuit or plot that the step is about is drawn in orange, and the
  rest is greyed out.
- **Right:** narration, one small step per key press, like a tutor explaining that line.
- **Bottom right:** references (problem statement, lecture notes), with the relevant line
  highlighted.
- Steps the official solution skipped are added in dashed boxes labelled
  "Added step · not on the original sheet".
- LaTeX math (KaTeX), code and check-script tabs, a jump menu, a progress bar, a
  "Result" box, resizable panes, and deep links (`guide.html#p2.5` opens problem 2, step 5).

It was built for a circuits class (MOSFET amplifiers, drawn with `schemdraw`), but the
builder works for any subject: plots, block diagrams and code walkthroughs work the same way.

Open [`examples/demo/guide.html`](examples/demo/guide.html) (small) or
[`examples/ee101a-hw8/guide.html`](examples/ee101a-hw8/guide.html) (a full 6-problem guide) in a
browser to see the result. GitHub shows HTML as source code, so download the file or clone the repo
and open it locally.

---

## Install

**Requirements:** Python 3 (the builder uses only the standard library). For circuit diagrams
and plots: `pip install schemdraw matplotlib`. Optional: Google Chrome, for headless screenshots.

### As a Claude Code skill (recommended)

```bash
git clone https://github.com/luisoyson/homework-guide ~/.claude/skills/homework-guide
```

Restart Claude Code, then ask for it in plain words or by name:

```
/homework-guide  hw3.pdf   (solutions: hw3_solutions.pdf)
```

Claude follows [`SKILL.md`](SKILL.md):

1. Transcribes the problems.
2. Transcribes the official solutions, or has a subagent solve them if none are released.
3. Fills in skipped steps.
4. Writes check scripts that recompute every number.
5. Draws one highlighted diagram per step.
6. Writes the narration, builds the page and opens it.

### Without Claude: use the builder directly

You can write the files by hand and build the page yourself:

```bash
python3 scripts/build_guide.py path/to/guide.md --out path/to/guide.html
```

The builder checks every anchor and file path, and exits with a list of errors if any are
broken. Rebuild until it prints a clean summary line.

---

## How a guide is laid out

Copy the demo's shape:

```
my-hw-guide/
  guide.md              the narration: sections (===), steps (---) and directives (@sol, @diagram, ...)
  solutions/p1.md       one solution file per problem, one step per paragraph, "Label:" at the start of each step
  checks/p1.py          optional: scripts that recompute the numbers (shown as tabs)
  diagrams/make.py      draws every diagram, one file per highlight state
  diagrams/*.svg|png    its output, plus figures cropped from PDFs
  notes/hw-problems.md  the problem statement as Markdown (shown in the references pane)
```

A minimal `guide.md`:

```markdown
#! title: HW3, step by step
#! solutions: official
#! refs: notes/hw-problems.md

=== p1 | Problem 1 · CS amplifier | solution=solutions/p1.md | files=checks/p1.py
---
@diagram diagrams/p1_circuit.svg "The circuit as given"
@ref notes/hw-problems.md "## Problem 1"
What the problem asks, in plain words.
---
@diagram diagrams/p1_bias.svg "The DC current path in orange"
@sol p1.md "Drain current"
@mark "I_D"
Why this step uses the square law, and what to notice in the diagram.
---
@answer $I_D = 44.4\ \mu$A
@sol p1.md "Answer (a)"
One line on why the answer makes sense.
```

The full directive reference is in [`references/format.md`](references/format.md):

| Directive | What it does |
|---|---|
| `@sol` | Highlights a solution paragraph |
| `@ref` | Highlights a line in a reference file |
| `@code` | Highlights lines in a code tab |
| `@diagram` | Pins a diagram above the solution |
| `@fig` | Puts an image inside one step's text only |
| `@mark` | Colours key symbols |
| `@answer` | Sets the text in the Result box |
| `@set` | Swaps a tab's file, animated as a diff |

**Diagrams.** [`scripts/schematic.py`](scripts/schematic.py) wraps `schemdraw`:

1. Draw a circuit once.
2. Tag each part with names like `"rd"` or `"bias"`.
3. Render one SVG per step. Each SVG highlights a different set of tags in orange and greys
   out the rest.

```python
from schematic import elm, steps
def amp(d, s):
    d += s(elm.Resistor().down().label("$R_D$"), "rd", "bias")
    ...
steps(amp, "diagrams/p1", {"circuit": [], "bias": ["bias"], "load": ["rd"]})
# -> p1_circuit.svg, p1_bias.svg, p1_load.svg
```

See [`references/diagrams.md`](references/diagrams.md) for the checklist: correct current
directions, no overlapping labels, and one picture per idea.

---

## Transferable files

| File | What it is | Reuse |
|---|---|---|
| `assets/template.html` | **The website design**: layout, colours (light and dark), panes, keyboard navigation, KaTeX setup. The builder inlines everything into it. | Restyle freely. Edit the CSS variables at the top to rebrand. |
| `scripts/build_guide.py` | Turns `guide.md` plus the source files into one self-contained HTML file, and checks every anchor. | Any subject. No dependencies. |
| `scripts/schematic.py` | Step-by-step highlighting on top of `schemdraw` (orange = focus, grey = dimmed). | Any circuits course. |
| `SKILL.md` | The instructions Claude follows (workflow, "no skipped steps", diagram on every step, writing style). | Edit the course examples, or the rules to suit your teaching style. |
| `references/format.md` | Full `guide.md` syntax. | Read it before writing a guide by hand. |
| `references/diagrams.md` | How to draw, render and check diagrams. | Any subject. |
| `references/solver-brief.md` | The prompt for the subagent that writes solutions when none are released. | Fill in the course name and paths. |
| `examples/demo/` | A complete small guide (CS amplifier): `guide.md`, solution with added steps, diagrams script, notes, code tabs, built `guide.html`. | **Start here:** copy the folder and replace the content. |
| `examples/ee101a-hw8/` | A full real guide: 6 MOSFET-amplifier problems, 114 steps, 68 highlighted schematics. It uses the official solution sheet, with 53 added steps and `> Note:` corrections, plus check scripts that recompute every number. Its `diagrams/make.py` has reusable helpers (resistors, sources, $g_m$ sources, cascade chains) and runs from the repo as-is. | A reference for scale and style: copy its `make.py` helpers and its `guide.md` pacing. |
| `extras/cheatsheet/` | A 3-page MOSFET-amplifier reviewer (HTML, printed to PDF with headless Chrome). | Fill in your own content and keep the layout. Print with the command below. |

Course-specific parts you will probably want to change: the "EE101A" examples in `SKILL.md`
and `references/`, and the `schemdraw` helpers if your course isn't circuits (use
matplotlib plots or hand-written SVG instead; the builder doesn't care what the images are).

Print the cheat sheet (or any HTML page) to PDF:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --virtual-time-budget=15000 --no-pdf-header-footer \
  --print-to-pdf=out.pdf "file://$PWD/extras/cheatsheet/mosfet_amplifiers_cheatsheet.html"
```

---

## Notes

- Guides are meant for studying after the work is submitted, not for doing the homework.
  Check your course's policy before sharing guides built from official solutions.
  `examples/ee101a-hw8/` is a submitted, graded homework, included as a full-size example.
- The math needs internet access when the page is opened, because KaTeX loads from a CDN.
  Offline, the page shows the raw TeX.
- Pane sizes are remembered per browser. Double-click a divider to reset it.
