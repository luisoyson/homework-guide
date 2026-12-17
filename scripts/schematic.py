"""Step-by-step schematics for homework guides, on top of schemdraw (pip install schemdraw matplotlib).

One circuit is drawn several times, once per step, with a different set of parts highlighted
(and, optionally, the rest dimmed). Each drawing becomes one SVG that the guide shows with
`@diagram` in the narration pane.

    import sys; sys.path.insert(0, "<skill>/scripts")
    from schematic import elm, steps

    def cs_amp(d, s):                      # d: the Drawing, s: styles a part by its tags
        d += s(elm.Vdd().label("$V_{DD}$"), "rail")
        d += s(elm.Resistor().down().label("$R_D$"), "rd", "bias")
        d += s(elm.Dot(open=True).label("$v_o$", "right"), "out")
        d += s(elm.NFet(bulk=False).anchor("drain").reverse().label("$M_1$", "right"), "m1", "bias")
        ...

    steps(cs_amp, "diagrams/p1", {
        "circuit": [],                     # nothing highlighted
        "bias":    ["bias"],               # the DC current path
        "out":     ["out", "rd"],
    }, dim=True)
    # writes diagrams/p1_circuit.svg, diagrams/p1_bias.svg, diagrams/p1_out.svg

Tags are free-form strings. A part is highlighted when any of its tags is in the step's list.
With dim=True, parts that aren't highlighted are drawn grey whenever something is highlighted,
so the eye goes straight to the highlighted path.

Labels use matplotlib mathtext: "$R_D$", "$g_m v_{gs}$", "$r_o$", "$V_{OV}$".
"""
import os
import schemdraw
import schemdraw.elements as elm  # re-exported for the caller

schemdraw.use("matplotlib")

HL = "#e8590c"     # highlight: orange, readable on the white card in light and dark mode
DIM = "#b5b5b5"    # parts not involved in this step
INK = "#1c1c1a"
HL_LW, LW = 2.8, 1.6

__all__ = ["elm", "steps", "draw", "HL", "DIM"]


def _styler(hl, dim):
    hl = set(hl)

    def s(e, *tags):
        if hl & set(tags):
            e.color(HL).linewidth(HL_LW)
        elif dim and hl:
            e.color(DIM).linewidth(LW)
        else:
            e.color(INK).linewidth(LW)
        return e
    return s


def draw(build, path, hl=(), dim=False, unit=2.6, fontsize=14):
    """Draw one schematic to `path` (.svg or .png). build(d, s) adds the parts."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=unit, fontsize=fontsize, color=INK, lw=LW)
        build(d, _styler(hl, dim))
    d.save(path, transparent=False)
    return path


def steps(build, prefix, states, dim=True, ext="svg", **kw):
    """Draw one file per step: <prefix>_<name>.<ext>. states: {name: [tags to highlight]}."""
    return [draw(build, f"{prefix}_{name}.{ext}", hl, dim, **kw) for name, hl in states.items()]
