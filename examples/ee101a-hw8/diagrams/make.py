"""Diagrams for the HW8 guide. Run from the guide folder: python3 diagrams/make.py [png]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts"))
from schematic import elm, steps

OUT = os.path.dirname(os.path.abspath(__file__))
EXT = "png" if "png" in sys.argv[1:] else "svg"


def S(build, name, states):
    steps(build, f"{OUT}/{name}", states, ext=EXT)


# ---------- small helpers (explicit coordinates keep layouts predictable) ----------
def W(d, s, a, b, *t):
    d += s(elm.Line().endpoints(a, b), *t)

def R(d, s, a, b, lab, *t, loc="bot"):
    d += s(elm.Resistor().endpoints(a, b).label(lab, loc=loc), *t)

def C(d, s, a, b, lab, *t, loc="top"):
    d += s(elm.Capacitor().endpoints(a, b).label(lab, loc=loc), *t)

def G(d, s, p, *t):
    d += s(elm.Ground().at(p), *t)

def DOT(d, s, p, *t, lab=None, side="right", open_=False):
    e = elm.Dot(open=open_).at(p)
    if lab:
        e.label(lab, side)
    d += s(e, *t)

def TXT(d, s, p, text, *t, size=None):
    e = elm.Label().at(p).label(text)
    d += s(e, *t)

def GM(d, s, top, bot, lab="$g_m v_{gs}$", *t, loc="top"):
    """dependent current source, arrow from top to bottom (drain -> source)"""
    d += s(elm.SourceControlledI().endpoints(top, bot).label(lab, loc=loc), *t)

def VS(d, s, bot, top, lab, *t, loc="top"):
    """voltage source, + at top"""
    d += s(elm.SourceV().endpoints(bot, top).label(lab, loc=loc), *t)

def IS(d, s, a, b, lab, *t, loc="bot"):
    """current source, arrow from a to b"""
    d += s(elm.SourceI().endpoints(a, b).label(lab, loc=loc), *t)

def GAP(d, s, top, bot, lab, *t, loc="bot"):
    d += s(elm.Gap().endpoints(top, bot).label(("+", lab, "−"), loc=loc), *t)


# =================================== Q1 ===================================
def p1_circuit(d, s):
    m = s(elm.PFet(bulk=False).theta(0).reverse().at((4, 6)), "q1", "dc")       # source top, drain below
    d += m
    TXT(d, s, (4.9, 5.25), "$Q_1$", "q1")
    W(d, s, (4, 6), (4, 7), "rail", "dc")
    d += s(elm.Vdd().at((4, 7)).label("+10 V"), "rail", "dc")
    W(d, s, (4, 4.5), (4, 3), "dn", "dc")
    W(d, s, m.gate, (1.5, m.gate[1]), "gw")
    W(d, s, (1.5, m.gate[1]), (1.5, 3), "gw")
    R(d, s, (1.5, 3), (4, 3), "$R_G$ = 3 M$\\Omega$", "rg", loc="top")
    DOT(d, s, (4, 3), "dn", "dc")
    DOT(d, s, (1.5, 3), "gw")
    C(d, s, (0, 3), (1.5, 3), "$\\infty$", "cin")
    W(d, s, (-1, 3), (0, 3), "in")
    DOT(d, s, (-1, 3), "in", lab="$v_i$", side="left", open_=True)
    IS(d, s, (4, 3), (4, 0.6), "5 mA", "cs", "dc")
    G(d, s, (4, 0.6), "cs", "dc")
    W(d, s, (4, 3), (5, 3), "cout")
    C(d, s, (5, 3), (6.4, 3), "$\\infty$", "cout")
    W(d, s, (6.4, 3), (7.5, 3), "out")
    DOT(d, s, (7.5, 3), "out")
    R(d, s, (7.5, 3), (7.5, 0.6), "$R_L$ = 12 k$\\Omega$", "rl")
    G(d, s, (7.5, 0.6), "rl")
    W(d, s, (7.5, 3), (8.6, 3), "out")
    DOT(d, s, (8.6, 3), "out", lab="$v_o$", open_=True)


S(p1_circuit, "p1", {
    "circuit": [],
    "dc": ["dc"],                       # DC current path: rail -> Q1 -> 5 mA source
    "gate": ["gw", "rg", "dn"],         # no DC current in R_G, so V_G = V_D
    "ac": ["cin", "cout", "cs", "rail"],  # what changes for small signals
})


def p1_ss_build(mode):
    def b(d, s):
        y, x_rl = 2.5, 7.6
        if mode == "rout":
            W(d, s, (0, 0), (0, y), "in")                     # v_i = 0: a short
            TXT(d, s, (-0.9, 1.25), "$v_i=0$", "in")
        else:
            VS(d, s, (0, 0), (0, y), "$v_i$", "in")
        W(d, s, (0, y), (1.5, y), "in")
        DOT(d, s, (1.5, y), "in", lab="G", side="top", open_=True)
        GAP(d, s, (1.5, y - 0.3), (1.5, 0.3), "$v_{gs}$", "vgs")
        R(d, s, (1.5, y), (4, y), "$R_G$", "rg", loc="top")
        DOT(d, s, (4, y), "dn", lab="D", side="top")
        W(d, s, (4, y), (x_rl, y), "dn")
        GM(d, s, (4, y), (4, 0), "$g_m v_{gs}$", "gm")
        R(d, s, (5.8, y), (5.8, 0), "$r_o$", "ro")
        DOT(d, s, (5.8, y), "dn")
        if mode == "rout":
            VS(d, s, (x_rl, 0), (x_rl, y), "$v_x$", "test", loc="bot")
            TXT(d, s, (x_rl + 0.5, y + 0.4), "$i_x \\leftarrow$", "test")
        else:
            R(d, s, (x_rl, y), (x_rl, 0), "$R_L$", "rl")
            W(d, s, (x_rl, y), (9, y), "out")
            DOT(d, s, (9, y), "out", lab="$v_o$", open_=True)
        W(d, s, (0, 0), (x_rl, 0), "gnd")
        DOT(d, s, (1.5, 0), "gnd", lab="S", side="bot", open_=True)
        G(d, s, (3, 0), "gnd")
    return b


S(p1_ss_build("normal"), "p1_ss", {
    "model": [],
    "vgs": ["in", "vgs", "gnd"],        # v_gs = v_i because S is grounded
    "kcl": ["rg", "gm", "ro", "rl", "dn"],  # KCL at the drain
    "rg": ["rg", "in", "out"],          # current through R_G = (v_i - v_o)/R_G
    "gain": ["gm", "ro", "rl", "out", "rg"],
})
S(p1_ss_build("rout"), "p1_ro", {
    "setup": ["in", "test"],
    "paths": ["rg", "ro", "test", "in"],
})


# =================================== Q2 ===================================
def p2_model(d, s):
    t = 2.5
    IS(d, s, (0, 0), (0, t), "$i_s$", "is", "in", loc="top")
    R(d, s, (1.5, t), (1.5, 0), "$R_s$", "rs", "in")
    W(d, s, (0, t), (4.5, t), "in")
    DOT(d, s, (3, t), "in", open_=True)
    DOT(d, s, (3, 0), "in", open_=True)
    R(d, s, (4.5, t), (4.5, 0), "$R_i$", "ri", "in")
    TXT(d, s, (3.75, 1.25), "$i_i\\downarrow$", "ri", "in")
    d += s(elm.SourceControlledI().endpoints((7.4, 0), (7.4, t)).label("$A_{is} i_i$", loc="top"), "ais", "out")
    W(d, s, (7.4, t), (11.7, t), "out")
    R(d, s, (8.9, t), (8.9, 0), "$R_o$", "ro", "out")
    DOT(d, s, (10.4, t), "out", open_=True)
    DOT(d, s, (10.4, 0), "out", open_=True)
    R(d, s, (11.7, t), (11.7, 0), "$R_L$", "rl", "out")
    TXT(d, s, (11.05, 1.25), "$i_o\\downarrow$", "rl", "out")
    W(d, s, (0, 0), (4.5, 0), "gnd")
    W(d, s, (7.4, 0), (11.7, 0), "gnd")
    TXT(d, s, (2.2, -0.6), "source", "is")
    TXT(d, s, (6.6, -0.6), "amplifier", "ais")
    TXT(d, s, (11.7, -0.6), "load", "rl")


S(p2_model, "p2", {
    "model": [],
    "input": ["in"],                 # current divider R_s vs R_i
    "output": ["out"],               # current divider R_o vs R_L
    "load": ["ro", "rl"],            # constraint II: R_L doubles
    "gain": ["ais", "ri", "ro"],     # the three amplifier parameters
})


# =================================== Q3 ===================================
def p3_circuit(d, s):
    m = s(elm.NFet(bulk=False).theta(0).reverse().at((4, 5.5)), "m")
    d += m
    W(d, s, (4, 5.5), (4, 6.5), "m")
    d += s(elm.Vdd().at((4, 6.5)).label("$V_{DD}$"), "m")
    W(d, s, m.gate, (2.2, m.gate[1]), "in")
    C(d, s, (0.8, m.gate[1]), (2.2, m.gate[1]), "$C_{C1}$", "in")
    DOT(d, s, (0.8, m.gate[1]), "in", lab="$v_i$", side="left", open_=True)
    W(d, s, (4, 4), (4, 3), "m", "src")
    DOT(d, s, (4, 3), "src")
    IS(d, s, (4, 3), (4, 0.8), "$I$", "cs")
    d += s(elm.Vss().at((4, 0.8)).label("$-V_{SS}$", loc="bottom"), "cs")
    C(d, s, (4, 3), (5.8, 3), "$C_{C2}$", "src")
    W(d, s, (5.8, 3), (7, 3), "src")
    DOT(d, s, (7, 3), "src")
    R(d, s, (7, 3), (7, 0.8), "$R_L$", "rl")
    G(d, s, (7, 0.8), "rl")
    W(d, s, (7, 3), (8, 3), "src")
    DOT(d, s, (8, 3), "src", lab="$v_o$", open_=True)


S(p3_circuit, "p3", {"circuit": [], "load": ["rl"]})


def p3_ss(d, s):
    VS(d, s, (0, 0), (0, 3), "$v_i$", "in")
    W(d, s, (0, 3), (1.8, 3), "in")
    DOT(d, s, (1.8, 3), "in", lab="G", side="top", open_=True)
    TXT(d, s, (2.3, 2.2), "$v_{gs}=v_i-v_o$", "in")
    W(d, s, (3.5, 4.5), (7, 4.5), "dr")
    DOT(d, s, (3.5, 4.5), "dr", lab="D", side="left", open_=True)
    G(d, s, (7, 4.5), "dr")
    GM(d, s, (4.5, 4.5), (4.5, 1.5), "$g_m v_{gs}$", "gm")
    R(d, s, (6, 4.5), (6, 1.5), "$r_o$", "ro")
    W(d, s, (3.5, 1.5), (9, 1.5), "src")
    DOT(d, s, (3.5, 1.5), "src", lab="S", side="left", open_=True)
    R(d, s, (7.8, 1.5), (7.8, -1), "$R_L$", "rl")
    G(d, s, (7.8, -1), "rl")
    DOT(d, s, (9, 1.5), "src", lab="$v_o$", open_=True)
    G(d, s, (0, 0), "in")


S(p3_ss, "p3_ss", {"model": [], "open": ["gm", "ro", "src"], "load": ["rl", "src"]})


def p3_thev(d, s):
    VS(d, s, (0, 0), (0, 2.5), "$A_{vo} v_i$", "src")
    R(d, s, (0, 2.5), (3, 2.5), "$R_o$", "ro", loc="top")
    DOT(d, s, (3, 2.5), "out")
    R(d, s, (3, 2.5), (3, 0), "$R_L$", "rl")
    W(d, s, (3, 2.5), (4.3, 2.5), "out")
    DOT(d, s, (4.3, 2.5), "out", lab="$v_o$", open_=True)
    W(d, s, (0, 0), (3, 0), "gnd")
    G(d, s, (1.5, 0), "gnd")


S(p3_thev, "p3_th", {"model": [], "divider": ["ro", "rl", "out"]})


# =================================== Q4 ===================================
def p4_circuit(d, s):
    q1 = s(elm.NFet(bulk=False).theta(0).reverse().at((3, 3)), "q1")
    d += q1
    TXT(d, s, (3.8, 2.25), "$Q_1$", "q1")
    W(d, s, q1.gate, (0.8, q1.gate[1]), "in")
    DOT(d, s, (0.8, q1.gate[1]), "in", lab="$v_i$ (3 mV)", side="left", open_=True)
    G(d, s, (3, 1.5), "q1")
    W(d, s, (3, 3), (3, 4.2), "d1", "id")
    DOT(d, s, (3, 4.2), "d1", "id")
    W(d, s, (3, 4.2), (2, 4.2), "d1")
    DOT(d, s, (2, 4.2), "d1", lab="$v_{d1}$", side="left", open_=True)
    d += s(elm.Coax(length=3.5).at((3, 4.2)).right().label("50-$\\Omega$ cable", loc="top"), "cable", "id")
    W(d, s, (6.5, 4.2), (8, 4.2), "cable", "id")
    W(d, s, (8, 4.2), (8, 4.5), "q2s", "id")
    TXT(d, s, (7.2, 3.6), "$R_{i2}=50\\,\\Omega\\rightarrow$", "q2s")
    q2 = s(elm.NFet(bulk=False).theta(0).at((8, 6)), "q2", "id")
    d += q2
    TXT(d, s, (7.2, 5.25), "$Q_2$", "q2")
    W(d, s, q2.gate, (10, q2.gate[1]), "g2")
    G(d, s, (10, q2.gate[1]), "g2")
    W(d, s, (8, 6), (8, 6.6), "d2", "id")
    DOT(d, s, (8, 6.6), "d2", "id")
    R(d, s, (8, 6.6), (8, 9), "$R_D$", "rd", "id", loc="top")
    d += s(elm.Vdd().at((8, 9)).label("$V_{DD}$"), "rd")
    W(d, s, (8, 6.6), (9.3, 6.6), "out")
    DOT(d, s, (9.3, 6.6), "out", lab="$v_o$", open_=True)


S(p4_circuit, "p4", {
    "circuit": [],
    "cs": ["q1", "in", "d1"],        # Q1: input gate, output drain, source grounded
    "cg": ["q2", "q2s", "g2", "d2"],  # Q2: input source, output drain, gate grounded
    "rin": ["cable", "q2s", "q2"],    # Q2's input resistance terminates the cable
    "id": ["id"],                     # the same signal current through Q1, cable, Q2, R_D
    "vd1": ["d1", "cable", "q2s"],    # v_d1 = i_d * 50 ohm
    "rd": ["rd", "d2", "out"],
})


# =================================== Q5 ===================================
def p5_circuit(d, s):
    # (a) CD
    m = s(elm.NFet(bulk=False).theta(0).reverse().at((2, 4)), "cd")
    d += m
    W(d, s, (2, 4), (2, 5), "cd")
    d += s(elm.Vdd().at((2, 5)), "cd")
    W(d, s, m.gate, (0, m.gate[1]), "cd")
    DOT(d, s, (0, m.gate[1]), "cd", lab="$v_i$", side="left", open_=True)
    W(d, s, (2, 2.5), (2, 1.8), "cd")
    DOT(d, s, (2, 1.8), "cd")
    R(d, s, (2, 1.8), (2, -0.6), "3 k$\\Omega$", "cd", "rs1", loc="top")
    d += s(elm.Vss().at((2, -0.6)), "cd")
    C(d, s, (2, 1.8), (3.4, 1.8), "$\\infty$", "cd")
    DOT(d, s, (3.4, 1.8), "cd", lab="$v_{o1}$", open_=True)
    TXT(d, s, (1.5, -2.0), "(a) CD", "cd")
    # (b) CG
    x = 8
    q = s(elm.NFet(bulk=False).theta(0).at((x, 4)), "cg")
    d += q
    W(d, s, q.gate, (x + 2, q.gate[1]), "cg")
    G(d, s, (x + 2, q.gate[1]), "cg")
    W(d, s, (x, 2.5), (x, 1.8), "cg")
    DOT(d, s, (x, 1.8), "cg")
    W(d, s, (x, 1.8), (x - 1.2, 1.8), "cg")
    DOT(d, s, (x - 1.2, 1.8), "cg", lab="$v_{i2}$", side="left", open_=True)
    R(d, s, (x, 1.8), (x, -0.6), "10 k$\\Omega$", "cg", loc="top")
    d += s(elm.Vss().at((x, -0.6)), "cg")
    W(d, s, (x, 4), (x, 4.7), "cg")
    DOT(d, s, (x, 4.7), "cg")
    R(d, s, (x, 4.7), (x, 7.1), "20 k$\\Omega$", "cg", loc="top")
    d += s(elm.Vdd().at((x, 7.1)), "cg")
    C(d, s, (x, 4.7), (x + 1.4, 4.7), "$\\infty$", "cg")
    W(d, s, (x + 1.4, 4.7), (x + 2.5, 4.7), "cg")
    DOT(d, s, (x + 2.5, 4.7), "cg")
    R(d, s, (x + 2.5, 4.7), (x + 2.5, 2.5), "11 k$\\Omega$", "cg", "rl")
    G(d, s, (x + 2.5, 2.5), "cg", "rl")
    W(d, s, (x + 2.5, 4.7), (x + 3.4, 4.7), "cg")
    DOT(d, s, (x + 3.4, 4.7), "cg", lab="$v_o$", open_=True)
    TXT(d, s, (x + 0.5, -2.0), "(b) CG", "cg")


S(p5_circuit, "p5", {"circuit": [], "cd": ["cd"], "cg": ["cg"]})


def p5_cd_build(mode):
    def b(d, s):
        if mode == "ro":
            W(d, s, (0, 0), (0, 3.5), "in")
            TXT(d, s, (-0.9, 1.75), "$v_i=0$", "in")
        else:
            VS(d, s, (0, 0), (0, 3.5), "$v_i$", "in")
        G(d, s, (0, 0), "in")
        W(d, s, (0, 3.5), (2, 3.5), "in")
        DOT(d, s, (2, 3.5), "in", lab="G", side="top", open_=True)
        GAP(d, s, (2, 3.3), (2, 1.7), "$v_{gs}$", "vgs")
        DOT(d, s, (2, 1.5), "src", lab="S", side="left", open_=True)
        W(d, s, (2, 1.5), (7, 1.5), "src")
        W(d, s, (4, 4.8), (5.2, 4.8), "dr")
        G(d, s, (5.2, 4.8), "dr")
        TXT(d, s, (3.4, 5.2), "D (AC gnd)", "dr")
        GM(d, s, (4, 4.8), (4, 1.5), "$g_m v_{gs}$", "gm")
        R(d, s, (5.5, 1.5), (5.5, -1), "$R_S$ = 3 k$\\Omega$", "rs")
        G(d, s, (5.5, -1), "rs")
        if mode == "ro":
            W(d, s, (7, 1.5), (8.8, 1.5), "src")
            VS(d, s, (8.8, -1), (8.8, 1.5), "$v_x$", "test", loc="bot")
            G(d, s, (8.8, -1), "test")
            TXT(d, s, (9.4, 2.0), "$\\leftarrow i_x$", "test")
        else:
            DOT(d, s, (7, 1.5), "src", lab="$v_{o1}$", open_=True)
    return b


S(p5_cd_build("normal"), "p5_cd", {
    "model": [], "vgs": ["in", "vgs", "src"], "out": ["gm", "rs", "src"]})
S(p5_cd_build("ro"), "p5_cdro", {"setup": ["in", "test"], "kcl": ["gm", "rs", "test", "src"]})


def p5_cg_build(mode):
    def b(d, s):
        # gate grounded on the left
        W(d, s, (1, 3.5), (2, 3.5), "gate")
        W(d, s, (1, 3.5), (1, 2.0), "gate")
        G(d, s, (1, 2.0), "gate")
        DOT(d, s, (2, 3.5), "gate", lab="G", side="top", open_=True)
        GAP(d, s, (2, 3.3), (2, 1.7), "$v_{gs}$", "vgs")
        DOT(d, s, (2, 1.5), "src", lab="S", side="left", open_=True)
        W(d, s, (2, 1.5), (5.5, 1.5), "src")
        if mode == "ro":
            W(d, s, (3, 1.5), (3, -1), "in")
            G(d, s, (3, -1), "in")
            TXT(d, s, (2.2, -0.2), "$v_{i2}=0$", "in")
        else:
            VS(d, s, (3, -1), (3, 1.5), "$v_{i2}$" if mode != "ri" else "$v_x$", "in", loc="top")
            G(d, s, (3, -1), "in")
            if mode == "ri":
                TXT(d, s, (3.5, 1.95), "$i_x\\uparrow$", "in")
        R(d, s, (4.3, 1.5), (4.3, -1), "$R_S$ = 10 k", "rs")
        G(d, s, (4.3, -1), "rs")
        GM(d, s, (5.5, 4.8), (5.5, 1.5), "$g_m v_{gs}$", "gm")
        xr = 10.6 if mode == "ro" else (9.6 if mode == "oc" else 12.0)
        W(d, s, (5.5, 4.8), (xr, 4.8), "dn")
        DOT(d, s, (5.5, 4.8), "dn", lab="D", side="top")
        R(d, s, (7.4, 4.8), (7.4, 2.3), "$R_D$ = 20 k", "rd")
        G(d, s, (7.4, 2.3), "rd")
        if mode in ("normal", "ri"):
            R(d, s, (10.4, 4.8), (10.4, 2.3), "$R_L$ = 11 k", "rl")
            G(d, s, (10.4, 2.3), "rl")
        if mode == "ro":
            VS(d, s, (xr, 2.3), (xr, 4.8), "$v_x$", "test", loc="bot")
            G(d, s, (xr, 2.3), "test")
            TXT(d, s, (xr - 0.5, 5.3), "$i_x\\leftarrow$", "test")
        else:
            DOT(d, s, (xr, 4.8), "dn", lab="$v_o$", open_=True)
    return b


S(p5_cg_build("normal"), "p5_cg", {
    "model": [], "vgs": ["gate", "vgs", "in", "src"], "out": ["gm", "rd", "rl", "dn"]})
S(p5_cg_build("oc"), "p5_cgoc", {"avo": ["gm", "rd", "dn"]})
S(p5_cg_build("ri"), "p5_cgri", {"ri": ["in", "rs", "gm", "src"]})
S(p5_cg_build("ro"), "p5_cgro", {"ro": ["rd", "test", "in", "vgs"]})


def chain(stages, tail):
    """Cascade of voltage-amplifier models.
    stages: list of (source label, series R label or None, shunt R label, node label, tag)."""
    def b(d, s):
        x = 0
        for src, rser, rsh, node, tag in stages:
            VS(d, s, (x, 0), (x, 2.5), src, tag + "src", tag, loc="top")
            G(d, s, (x, 0), tag + "src", tag)
            if rser:
                R(d, s, (x, 2.5), (x + 2.6, 2.5), rser, tag + "ser", tag, loc="top")
            else:
                W(d, s, (x, 2.5), (x + 2.6, 2.5), tag)
            R(d, s, (x + 2.6, 2.5), (x + 2.6, 0), rsh, tag + "sh", tag)
            G(d, s, (x + 2.6, 0), tag + "sh", tag)
            TXT(d, s, (x + 1.9, 1.25), node, tag + "sh", tag)
            x += 8.0
        if tail:
            tail(d, s, x)
    return b


p5_chain = chain([
    ("$0.9375\\,v_i$", "$R_{o1}$=188 $\\Omega$", "$R_{i2}$=196 $\\Omega$", "$v_{i2}$", "a"),
    ("$100\\,v_{i2}$", "$R_{o2}$=20 k", "$R_L$=11 k", "$v_o$", "b"),
], None)
S(p5_chain, "p5_cas", {"model": [], "div1": ["aser", "ash"], "div2": ["bser", "bsh"], "all": ["a", "b"]})


# =================================== Q6 ===================================
def p6_circuit(d, s):
    top, bot, gy = 8, 2, 5.25
    xa, xm2, xl = 6.6, 9.4, 12.6        # stage-2 divider, M2, R_L columns
    W(d, s, (0, top), (xl, top), "rail")
    d += s(elm.Vdd().at((1.3, top)).label("10 V"), "rail")
    R(d, s, (0, top), (0, gy), "10 k", "s1", "div1", "pdiv1", loc="top")
    R(d, s, (0, gy), (0, bot), "10 k", "s1", "div1", "pdiv1", loc="top")
    DOT(d, s, (0, gy), "s1", "in")
    W(d, s, (-1.3, gy), (0, gy), "in")
    DOT(d, s, (-1.3, gy), "in", lab="$v_i$", side="left", open_=True)
    m1 = s(elm.NFet(bulk=False).theta(0).reverse().at((2.5, 6)), "s1", "m1", "dc1")
    d += m1
    TXT(d, s, (3.2, 5.0), "M1", "s1", "m1")
    W(d, s, (0, gy), m1.gate, "s1")
    IS(d, s, (2.5, top), (2.5, 6.6), "2 mA", "s1", "cs1", "dc1", loc="bot")
    W(d, s, (2.5, 6.6), (2.5, 6), "s1", "dc1")
    DOT(d, s, (2.5, 6.6), "s1")
    W(d, s, (2.5, 4.5), (2.5, 4), "s1", "dc1")
    DOT(d, s, (2.5, 4), "s1")
    R(d, s, (2.5, 4), (2.5, bot), "R", "s1", "r", "dc1", loc="top")
    W(d, s, (2.5, 4), (3.7, 4), "s1", "cb1")
    C(d, s, (3.7, 4), (3.7, bot), "C", "s1", "cb1", loc="bot")
    W(d, s, (2.5, 6.6), (3.6, 6.6), "cc1")
    C(d, s, (3.6, 6.6), (4.8, 6.6), "C", "cc1", loc="bot")
    W(d, s, (4.8, 6.6), (5.5, 6.6), "cc1")
    W(d, s, (5.5, 6.6), (5.5, gy), "cc1")
    W(d, s, (5.5, gy), (xa, gy), "cc1")
    R(d, s, (xa, top), (xa, gy), "100 k", "s2", "div2", "pdiv2", loc="bot")
    R(d, s, (xa, gy), (xa, bot), "100 k", "s2", "div2", "pdiv2", loc="bot")
    DOT(d, s, (xa, gy), "s2")
    m2 = s(elm.NFet(bulk=False).theta(0).reverse().at((xm2, 6)), "s2", "m2", "dc2")
    d += m2
    TXT(d, s, (xm2 + 0.7, 5.0), "M2", "s2", "m2")
    W(d, s, (xa, gy), m2.gate, "s2")
    R(d, s, (xm2, top), (xm2, 6.6), "$R_D$ 100 $\\Omega$", "s2", "rd", "dc2", loc="top")
    W(d, s, (xm2, 6.6), (xm2, 6), "s2", "dc2")
    DOT(d, s, (xm2, 6.6), "s2")
    W(d, s, (xm2, 6.6), (xm2 + 1.2, 6.6), "s2", "cb2")
    C(d, s, (xm2 + 1.2, 6.6), (xm2 + 1.2, top), "C", "s2", "cb2", loc="bot")
    W(d, s, (xm2, 4.5), (xm2, 4), "s2", "dc2")
    DOT(d, s, (xm2, 4), "s2")
    IS(d, s, (xm2, 4), (xm2, bot), "14 mA", "s2", "cs2", "dc2", loc="bot")
    W(d, s, (xm2, 4), (xm2 + 1.2, 4), "cc2")
    C(d, s, (xm2 + 1.2, 4), (xm2 + 2.4, 4), "C", "cc2", loc="bot")
    W(d, s, (xm2 + 2.4, 4), (xl, 4), "cc2", "outn")
    R(d, s, (xl, top), (xl, 4), "$R_L$ 100 $\\Omega$", "rl", loc="bot")
    DOT(d, s, (xl, 4), "outn")
    W(d, s, (xl, 4), (xl + 1, 4), "outn")
    DOT(d, s, (xl + 1, 4), "outn", lab="$v_o$", open_=True)
    W(d, s, (0, bot), (xm2, bot), "gnd")
    G(d, s, (4.6, bot), "gnd")


S(p6_circuit, "p6", {
    "circuit": [],
    "s1": ["s1"],
    "ac1": ["cb1", "cs1", "r", "rail"],     # bypass C shorts R; current source opens
    "s2": ["s2"],
    "ac2": ["cb2", "rd", "cs2", "rail"],     # bypass C makes the drain AC ground
    "load": ["rl", "cc2", "outn", "rail"],
    "dc": ["dc1", "dc2", "pdiv1", "pdiv2", "rail"],  # the four DC branches
})


def _p6_front(d, s, rlab, short):
    if short:
        W(d, s, (0, 0), (0, 3), "in")
        TXT(d, s, (-0.9, 1.5), "$v_i=0$", "in")
    else:
        VS(d, s, (0, 0), (0, 3), "$v_i$", "in")
    G(d, s, (0, 0), "in")
    W(d, s, (0, 3), (5.2, 3), "in")
    R(d, s, (1.2, 3), (1.2, 0.5), rlab, "rin")
    G(d, s, (1.2, 0.5), "rin")
    R(d, s, (2.9, 3), (2.9, 0.5), rlab, "rin")
    G(d, s, (2.9, 0.5), "rin")
    DOT(d, s, (5.2, 3), "in", lab="G", side="top", open_=True)
    GAP(d, s, (5.2, 2.8), (5.2, 1.0), "$v_{gs}$", "vgs")


def p6_st1(d, s):
    _p6_front(d, s, "10 k", False)
    DOT(d, s, (5.2, 0.8), "gnd", lab="S", side="left", open_=True)
    W(d, s, (5.2, 0.8), (6.6, 0.8), "gnd")
    G(d, s, (6.6, 0.8), "gnd")
    GM(d, s, (6.6, 3.8), (6.6, 0.8), "$g_{m1} v_{gs}$", "gm", loc="bot")
    W(d, s, (6.6, 3.8), (10.2, 3.8), "dn")
    R(d, s, (9, 3.8), (9, 0.8), "$r_{o1}$", "ro")
    G(d, s, (9, 0.8), "ro")
    DOT(d, s, (10.2, 3.8), "dn", lab="$v_{o1}$", open_=True)


S(p6_st1, "p6_s1", {"model": [], "gain": ["gm", "ro", "dn"], "rin": ["rin", "in"], "rout": ["ro", "dn"]})


def p6_st2_build(mode):
    def b(d, s):
        _p6_front(d, s, "100 k", mode == "ro")
        DOT(d, s, (5.2, 0.8), "src", lab="S", side="left", open_=True)
        W(d, s, (5.2, 0.8), (10.2, 0.8), "src")
        W(d, s, (6.6, 3.8), (10, 3.8), "dr")
        G(d, s, (10, 3.8), "dr")
        TXT(d, s, (8, 4.3), "D (AC gnd)", "dr")
        GM(d, s, (6.6, 3.8), (6.6, 0.8), "$g_{m2} v_{gs}$", "gm", loc="bot")
        R(d, s, (9, 3.8), (9, 0.8), "$r_{o2}$", "ro")
        if mode == "ro":
            VS(d, s, (10.2, -1.5), (10.2, 0.8), "$v_x$", "test", loc="bot")
            G(d, s, (10.2, -1.5), "test")
            TXT(d, s, (10.8, 1.3), "$\\leftarrow i_x$", "test")
        else:
            DOT(d, s, (10.2, 0.8), "src", lab="$v_o$", open_=True)
    return b


S(p6_st2_build("normal"), "p6_s2", {
    "model": [], "vgs": ["in", "vgs", "src"], "out": ["gm", "ro", "src"], "rin": ["rin", "in"]})
S(p6_st2_build("ro"), "p6_s2ro", {"ro": ["gm", "ro", "test", "src", "in"]})


def p6_tail(d, s, x):
    pass


p6_chain = chain([
    ("$v_i$", None, "$R_{i1}$=5 k", "$v_{i1}$", "a"),
    ("$-100\\,v_{i1}$", "$R_{o1}$=50 k", "$R_{i2}$=50 k", "$v_{i2}$", "b"),
    ("$0.985\\,v_{i2}$", "$R_{o2}$=107 $\\Omega$", "$R_L$=100 $\\Omega$", "$v_o$", "c"),
], None)
S(p6_chain, "p6_cas", {"model": [], "in": ["a"], "div1": ["bser", "bsh"], "div2": ["cser", "csh"]})
print("done", EXT)
