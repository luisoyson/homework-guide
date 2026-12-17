"""Diagrams for the demo guide: python3 diagrams/make.py (from the demo folder)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "scripts"))
from schematic import elm, steps

OUT = os.path.dirname(__file__)


def cs_amp(d, s):
    """The circuit as given: CS stage, resistive load, gate biased at V_GS."""
    d += s(elm.Vdd().label("$V_{DD} = 1.8$ V"), "rail")
    d += s(elm.Resistor().down().label("$R_D = 10\\,$k$\\Omega$", loc="bot"), "rd", "bias")
    d += s(elm.Dot(), "out", "bias")
    d.push()
    d += s(elm.Line().right(1.4), "out")
    d += s(elm.Dot(open=True).label("$v_o$", "right"), "out")
    d.pop()
    d += (m := s(elm.NFet(bulk=False).theta(0).anchor("drain").reverse(), "m1", "bias"))
    d += s(elm.Label().at(m.center).label("$M_1$", ofst=(0.85, 0.15)), "m1")
    d += s(elm.Ground().at(m.source), "bias")
    d += s(elm.Line().at(m.gate).left(1.4), "gate")
    d += s(elm.SourceV().down().label("$V_{GS} = 0.6$ V", loc="top").reverse(), "gate")
    d += s(elm.Ground(), "gate")


def small_signal(d, s):
    """Small-signal model: V_DD and the gate bias become AC grounds; M1 becomes g_m v_gs."""
    d += s(elm.Dot(open=True).label("$v_i$", "left"), "in")
    d += s(elm.Line().right(1.5), "in")
    d += s(elm.Dot(), "in")
    d += s(elm.Gap().down().label(("+", "$v_{gs}$", "−"), loc="bot"), "in")
    d += s(elm.Ground(), "in")
    d += s(elm.Line().at((4.5, 0)).right(3.2), "out")
    d += s(elm.Dot(open=True).label("$v_o$", "right"), "out")
    d += s(elm.SourceI().at((4.5, 0)).down().label("$g_m v_{gs}$", loc="top"), "gm")
    d += s(elm.Ground(), "gm")
    d += s(elm.Resistor().at((6.5, 0)).down().label("$R_D$", loc="bot"), "rd")
    d += s(elm.Ground(), "rd")


steps(cs_amp, f"{OUT}/p1", {"circuit": [], "gate": ["gate", "m1"], "bias": ["bias"], "out": ["out", "m1"]})
steps(small_signal, f"{OUT}/p1_ss", {"model": [], "gain": ["gm", "rd", "out"]})


