# Diagrams

The user learns visually. Every problem gets diagrams, and they change step by step with the
narration.

## Where diagrams go

| Where | How | Use for |
|---|---|---|
| Pinned above the solution sheet (default) | `@diagram diagrams/p1_bias.svg "caption"` in a beat | the main step-by-step picture. It stays until the next `@diagram` in the section, and swaps with a short fade. The solution step the beat anchors with `@sol` is highlighted and scrolled to sit right under it, so the circuit and its equation are seen together |
| Inside the solution or notes file | `![caption](diagrams/sol_p1_fig1.png)` on its own line | figures that belong to the sheet itself (cropped from the official PDF, or the solver's figures) |
| Inside one beat's text | `@fig diagrams/x.svg "caption"` | a one-off picture that doesn't need to stay pinned |

Captions take `$math$`. Write each caption to say what is highlighted, e.g. "The DC current path:
$V_{DD}$ → $R_D$ → $M_1$ → ground". Clicking the pinned diagram enlarges it.

## Circuits: `scripts/schematic.py`

Draw a circuit once, as a function, and tag each part. Then render one SVG per step with
different tags highlighted (orange) and the rest dimmed (grey). See the full working file in
`examples/demo/diagrams/make.py`.

```python
import sys, os
sys.path.insert(0, "<skill>/scripts")
from schematic import elm, steps

def cs_amp(d, s):
    d += s(elm.Vdd().label("$V_{DD}$"), "rail")
    d += s(elm.Resistor().down().label("$R_D$", loc="bot"), "rd", "bias")
    d += s(elm.Dot(), "out", "bias")
    d.push()
    d += s(elm.Line().right(1.4), "out")
    d += s(elm.Dot(open=True).label("$v_o$", "right"), "out")
    d.pop()
    d += (m := s(elm.NFet(bulk=False).theta(0).anchor("drain").reverse(), "m1", "bias"))
    d += s(elm.Ground().at(m.source), "bias")
    d += s(elm.Line().at(m.gate).left(1.4), "gate")
    d += s(elm.SourceV().down().label("$V_{GS}$", loc="top").reverse(), "gate")
    d += s(elm.Ground(), "gate")

steps(cs_amp, "diagrams/p1", {"circuit": [], "bias": ["bias"], "out": ["out", "m1"]})
```

`steps(build, prefix, {step: [tags]}, dim=True, ext="svg")` writes `prefix_step.svg`. Pass
`ext="png"` as well to get copies you can look at.

Diagrams that almost every circuits problem needs:

1. **The circuit as given.** Match the problem's figure: same layout, values and labels.
2. **The DC bias circuit:** capacitors open, AC sources set to zero. Highlight the bias current
   path, and the gate/base loop used to find $V_{GS}$ / $V_{BE}$.
3. **The small-signal model:** DC voltage sources become AC grounds, DC current sources open,
   capacitors short, and the transistor becomes its model ($g_m v_{gs}$, $r_o$, $r_\pi$). Draw it as
   its own diagram. When the change is the point of the step, show it in two beats: before, then
   after.
4. **The resistance seen into a node** ($R_{in}$, $R_{out}$): highlight what is in parallel or series,
   and draw a test source $v_x$ / $i_x$ if the solution uses one.
5. **Simplified or equivalent forms** (Thevenin, half-circuits, the cascade of stages), each as
   its own diagram.

schemdraw tips:

- Parts: `Resistor, Capacitor, Inductor, SourceV, SourceI, SourceControlledI` (for $g_m v_{gs}$),
  `NFet, PFet, Bjt NPN/PNP` (`elm.BjtNpn`), `Ground, Vdd, Dot, Line, Gap` (labels `("+", "$v$", "−")`
  across an open pair of terminals), `Opamp`.
- A transistor placed after a vertical part needs `.theta(0)` to stay upright, and
  `.anchor("drain")` to attach at its drain. `.reverse()` flips which side the gate is on.
- Label positions: `loc="top"` / `"bot"` (for vertical parts, these are left and right), or
  `"left"` / `"right"` for dots.
- `d.push()` / `d.pop()` to branch and come back. `.at(m.gate)` or `.at((x, y))` to start elsewhere.
- Current-source direction matters. `elm.SourceI().down()` points down; `.reverse()` flips it.
  For an NMOS model, $g_m v_{gs}$ flows from drain to source.

## Plots and other diagrams

- **Plots:** matplotlib, saved as SVG (`plt.savefig("diagrams/p2_vtc.svg", bbox_inches="tight")`).
  Mark the operating point, the region boundaries and the answer on the plot. For step versions,
  re-plot with a different element emphasized (thicker, orange `#e8590c`, others grey `#b5b5b5`).
- **Block diagrams, timing diagrams, state machines:** a small hand-written SVG with a white
  background, using the same orange/grey/black colors.

## Figures from PDFs (problem sheet, official solutions)

```
pdftoppm -r 200 -f 3 -l 3 -png solutions.pdf diagrams/sol_page   # one page as PNG
python3 -c "from PIL import Image; Image.open('diagrams/sol_page-3.png').crop((x0, y0, x1, y1)).save('diagrams/sol_p1_fig1.png')"
```

Open the page image first to find the crop box, then open the crop to check it. If `pdftoppm`
isn't available, use PyMuPDF (`fitz`) or the pdf skill.

## Check every diagram before using it

Render a PNG, open it with the Read tool, and check:

- values and labels match the problem
- current directions and voltage polarities are physically right (for example, $g_m v_{gs}$ flows
  drain → source, and the sign of the gain follows from it)
- every ground and supply is where it should be, and no wire is left dangling
- labels don't overlap parts or each other
- the highlighted part is exactly what the beat's text talks about

Fix and re-render until all of these pass. Then reference the SVG in guide.md.
