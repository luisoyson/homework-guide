#! title: Demo HW, step by step
#! solutions: generated
#! refs: notes/*.md

=== p1 | Problem 1 · Common-source gain | solution=solutions/p1.md | files=p1/gain.py p1/cs_amp.sp | sub=Find the bias current and the small-signal gain of a CS stage
---
@diagram diagrams/p1_circuit.svg "The circuit: an NMOS with $R_D$ to $V_{DD}$, gate biased at $V_{GS}$"
@ref notes/hw-problems.md "An NMOS common-source"
The problem gives one NMOS transistor with a resistor $R_D$ from its drain to $V_{DD}$, and asks two things: the DC current $I_D$, then the gain $A_v$. Always in that order: the gain depends on the bias.
---
@diagram diagrams/p1_gate.svg "Gate to source: the $V_{GS}$ source sets how hard $M_1$ is turned on"
@sol p1.md "Overdrive voltage" .. "V_{OV} = V_{GS}"
@mark "Overdrive voltage"
Start at the gate (orange). The source holds the gate 0.6 V above ground, and $M_1$'s source is at ground, so $V_{GS} = 0.6$ V. Subtract the threshold: the **overdrive voltage** is 0.2 V. Every square-law formula uses it.
---
@sol p1.md "Aspect ratio"
@mark "W/L"
The square law needs $W/L$ as a number, and a terse sheet would just write 11.1. It comes from the given $W/L = 2/0.18$ (bottom right): $2 \div 0.18 = 11.1$. The dashed box marks a step added to the original sheet.
---
@diagram diagrams/p1_bias.svg "The DC current path: $V_{DD}$ → $R_D$ → $M_1$ → ground"
@sol p1.md "I_D = \tfrac"
@ref notes/lecture07.md "Saturation"
Now the current. It flows down the orange path, through $R_D$ and $M_1$. Assume saturation and use the square law (lecture 7, bottom right): $I_D = 44.4\ \mu$A.
---
@sol p1.md "Drain voltage"
That same current drops $I_D R_D = 0.44$ V across $R_D$, so the drain sits at $1.8 - 0.44 = 1.36$ V.
---
@diagram diagrams/p1_out.svg "Saturation is decided at $M_1$: is $V_{DS}$ at least $V_{OV}$?"
@sol p1.md "Saturation check"
@mark "saturation"
The assumption has to be checked, not trusted. $M_1$'s drain is at 1.36 V and its source at 0 V, so $V_{DS} = 1.36$ V, well above $V_{OV} = 0.2$ V. The square law was the right model.
---
@answer $I_D = 44.4\ \mu$A, saturation
@sol p1.md "Answer (a)"
That closes part (a).
---
@diagram diagrams/p1_ss_model.svg "Small-signal model: DC sources become AC grounds, $M_1$ becomes $g_m v_{gs}$"
@sol p1.md "Small-signal model"
Part (b) asks about small wiggles, so redraw the circuit for signals only. $V_{DD}$ and the DC gate bias don't change, so they become **AC grounds**. $M_1$ becomes a current source $g_m v_{gs}$ pointing from drain to source.
---
@sol p1.md "Transconductance" .. "g_m ="
@code gain.py "gm = 2"
@mark "gm"
The model needs $g_m$, how much $I_D$ changes per volt at the gate: $2I_D/V_{OV} = 0.444$ mS. The check script (tab `gain.py`) does the same line.
---
@answer $A_v \approx -4.4$ V/V
@diagram diagrams/p1_ss_gain.svg "All of $g_m v_{gs}$ flows down through $R_D$, so $v_o = -g_m v_{gs} R_D$"
@sol p1.md "A_v = -g_m R_D"
Follow the orange loop: the current $g_m v_{gs}$ is pulled *down* out of the output node, and the only thing that can supply it is $R_D$. So $v_o = -g_m R_D\, v_{gs}$, and $A_v = -4.4$ V/V. The minus sign is that downward arrow: the output falls when the input rises.
