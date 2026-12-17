#! title: EE101A HW8, step by step
#! solutions: official
#! refs: notes/hw-problems.md

=== p1 | Q1 · PMOS amplifier with gate resistor | solution=solutions/p1.md | files=checks/p1.py | sub=Small-signal model, R_in and R_o with a feedback resistor, and the gain
---
@diagram diagrams/p1_circuit.svg "The circuit as given: PMOS $Q_1$, 5 mA source on the drain, $R_G$ from gate to drain"
@ref notes/hw-problems.md "## Question 1"
A PMOS common-source stage with a twist: the 3 MΩ resistor $R_G$ connects the **gate to the drain**. It sets the DC gate voltage, but it also feeds the output back to the input, which is why $R_{in}$ is not just "infinite" here. The plan: get $g_m$ and $r_o$ from the bias, draw the small-signal model, then KCL at the drain for everything else.
---
@diagram diagrams/p1_ac.svg "What changes for small signals: the two ∞ capacitors, the 5 mA source and the +10 V rail (orange)"
@sol p1.md "Building the model"
Before using the sheet's model, see where it comes from. The orange parts are the ones that change. The ∞ capacitors become wires. The +10 V rail doesn't wiggle, so it becomes AC ground, which puts $Q_1$'s source at ground. The ideal 5 mA source has infinite resistance, so it becomes an **open**.
---
@diagram diagrams/p1_ss_model.svg "The small-signal model: $R_G$ from G to D, $g_m v_{gs}$ and $r_o$ from D to S (ground), $R_L$ on the output"
@sol p1.md "Small-signal model:"
That gives the model on the sheet. Note that a PMOS has the **same** small-signal model as an NMOS: $g_m v_{gs}$ from drain to source. The PMOS-ness only matters for the DC bias. $R_G$ is the only connection between input and output.
---
@diagram diagrams/p1_gate.svg "No DC current can flow in $R_G$ (gate on one side, capacitor beyond it), so $V_G = V_D$"
@sol p1.md "Gate voltage:"
@mark "V_G = V_D"
Now the numbers for $g_m$. The orange path is $R_G$ plus the gate wire. At DC the gate draws no current and the input capacitor is open, so nothing flows through $R_G$. No current means no voltage drop, so $V_G = V_D = 5$ V.
---
@sol p1.md "Overdrive:"
With the source at 10 V and the gate at 5 V, $V_{SG} = 5$ V. Subtract the threshold magnitude: $|V_{OV}| = 4.4$ V. (For a PMOS, work with magnitudes, $V_{SG}$ and $|V_{tp}|$, to keep the signs simple.)
---
@diagram diagrams/p1_dc.svg "The DC current path: +10 V → $Q_1$ → 5 mA source → ground"
@sol p1.md "Saturation check"
@mark "saturation"
The sheet uses $g_m = 2I_D/|V_{OV}|$, which assumes saturation, but never checks it. $V_{SD} = 5$ V is at least $|V_{OV}| = 4.4$ V, so the assumption holds. Since $V_G = V_D$, the transistor is diode-connected at DC, which always gives saturation.
---
@sol p1.md "Value of gm:"
@code p1.py "gm = 2*ID/VOV"
@mark "2.27"
All 5 mA flows down the orange path, so $I_D = 5$ mA: $g_m = 10/4.4 = 2.27$ mS. Keep the unrounded 2.273 in your calculator. Part (c) needs it.
---
@sol p1.md "Output resistance ro:"
$r_o = |V_A|/I_D = 100/5 = 20$ kΩ. The problem says channel-length modulation doesn't affect the *bias*, but $r_o$ still belongs in the small-signal model.
---
@answer $g_m = 2.27$ mS, $r_o = 20$ kΩ
@sol p1.md "Answer (a)"
Part (a) done: the model plus its two parameters.
---
@diagram diagrams/p1_ss_kcl.svg "KCL at the drain node D: $i_i$ arrives through $R_G$, leaves through $g_m v_{gs}$, $r_o$ and $R_L$"
@sol p1.md "KCL at the drain:"
@ref notes/hw-problems.md "(b) What is the input resistance"
Part (b). The input current $i_i$ can't stop at the gate, so it all goes through $R_G$ to the drain node (orange). There it splits three ways: into $g_m v_{gs}$, and into $r_o$ and $R_L$, which are in parallel because both go from D to ground.
---
@diagram diagrams/p1_ss_vgs.svg "S is grounded and G is driven by $v_i$, so $v_{gs} = v_i$"
@sol p1.md "Why $v_{gs} = v_i$"
The orange loop shows why the sheet can swap $v_{gs}$ for $v_i$: the source terminal is the ground line, and the gate is wired straight to $v_i$.
---
@diagram diagrams/p1_ss_rg.svg "Ohm's law across $R_G$: the voltage across it is $v_i - v_o$"
@sol p1.md "Current through RG:"
The second equation is just Ohm's law on $R_G$: left end at $v_i$, right end at $v_o$. Now there are two equations for $i_i$ with two unknowns, $v_o$ and $i_i$, in terms of $v_i$.
---
@sol p1.md "Substitute vo:"
To get $R_{in} = v_i/i_i$, eliminate $v_o$. Rearrange the Ohm's-law equation, $v_o = v_i - i_i R_G$, and substitute it into the KCL equation.
---
@sol p1.md "Collect the $i_i$ terms"
@sol p1.md "Grouped terms:"
This is the algebra the sheet skips (dashed box): split the fraction, then move every $i_i$ term to the left and every $v_i$ term to the right.
---
@sol p1.md "Rin formula:"
@mark "R_{in}"
Divide both sides: $v_i/i_i$ is the bracket on the left over the bracket on the right. Multiply the top and bottom by $r_o\parallel R_L$ to get the cleaner second form.
---
@sol p1.md "Parallel combination first:"
@code p1.py "Rp = ro*RL"
Evaluate the pieces before plugging in: $r_o \parallel R_L = 7.5$ kΩ, and $g_m (r_o\parallel R_L) = 17.05$. Notice that 17.05 is the CS gain magnitude, which shows up again in (c).
---
@sol p1.md "Rin value:"
@sol p1.md "Sanity check:"
@code p1.py "Rin = "
$R_{in} \approx 167$ kΩ, about 18 times smaller than $R_G$. That is the **Miller effect**: the drain moves about 17 times as much as the gate, in the opposite direction, so $R_G$ carries far more current than its 3 MΩ alone would suggest.
---
@diagram diagrams/p1_ro_setup.svg "Finding $R_o$: set $v_i = 0$ (a wire), remove $R_L$, drive the output with a test source $v_x$"
@sol p1.md "Output resistance setup:"
Now $R_o$, using the standard recipe: zero the input, remove the load, and look into the output. With $v_i = 0$ the gate is grounded, so $v_{gs} = 0$ and the $g_m v_{gs}$ source carries nothing.
---
@diagram diagrams/p1_ro_paths.svg "With $g_m v_{gs}$ off, the test source sees $R_G$ (to the grounded gate) in parallel with $r_o$"
@sol p1.md "What remains at the drain:"
@sol p1.md "Ro value:"
Follow the orange paths from $v_x$: one goes through $r_o$ to ground, the other through $R_G$ to the grounded gate. Both go from D to ground, so they're in **parallel**: $R_o = R_G \parallel r_o \approx r_o$, because 3 MΩ is so large.
---
@answer $R_{in} \approx 167$ kΩ, $R_o \approx 19.9$ kΩ
@sol p1.md "Note: $60000"
@code p1.py "Ro = RG*ro"
One small correction: $60000/3020 = 19.87$, so 19.9 kΩ (the sheet says 19.8). Not worth losing sleep over, but your own answer of 19.9 would be right.
---
@diagram diagrams/p1_ss_gain.svg "Gain: the same KCL at D, now solved for $v_o/v_i$"
@sol p1.md "Equate the two currents:"
@ref notes/hw-problems.md "(c) What is the voltage gain"
Part (c) reuses the same two equations, but this time it eliminates $i_i$ instead of $v_o$: set the two expressions for $i_i$ equal.
---
@sol p1.md "Separate vi and vo:"
@sol p1.md "Note: the sheet prints"
Collect the $v_i$ terms on the left and the $v_o$ terms on the right. The sheet has a typo here: it prints "$v_o + (\dots)$" where it means $v_o$ *times* the bracket.
---
@sol p1.md "Av formula:"
@sol p1.md "Where the second form"
Divide to get $A_v$, then multiply the top and bottom by $R_G (r_o\parallel R_L)$ to clear the small fractions.
---
@sol p1.md "Av value:"
@sol p1.md "The big number:"
@code p1.py "Av = "
@mark "-17.00"
The numerator is dominated by $-g_m R_G (r_o\parallel R_L) \approx -51{,}136$ kΩ. Divide by 3007.5 kΩ to get $A_v = -17.00$. If you round $g_m$ to 2.27 too early you get $-16.98$, so carry the digits.
---
@sol p1.md "RG to infinity:"
@sol p1.md "Why the limit works:"
Letting $R_G \to \infty$ removes the feedback path, and the familiar CS result $-g_m (r_o\parallel R_L)$ is left. That's a good check: the general formula has to reduce to the plain CS gain.
---
@answer $A_v = -17.00$ V/V ($-17.05$ with $R_G\to\infty$, a 0.26% change)
@sol p1.md "Percent change:"
@sol p1.md "Answer (c)"
The difference is tiny because $R_G$ is huge: the feedforward current through $R_G$ is negligible next to $g_m v_i$. $R_G$ matters a lot for $R_{in}$ (3 MΩ → 167 kΩ), but almost not at all for the gain.

=== p2 | Q2 · Current amplifier design | solution=solutions/p2.md | files=checks/p2.py | sub=Turn three design constraints into limits on R_i, R_o and A_is
---
@diagram diagrams/p2_model.svg "The current-amplifier model between a Norton source ($i_s$, $R_s$) and a load $R_L$"
@ref notes/hw-problems.md "## Question 2"
No transistors here, just the **current-amplifier model**: input resistance $R_i$, and a Norton output $A_{is} i_i$ with $R_o$ in parallel. Each design constraint becomes an inequality on one of these. Current amplifiers want a *small* $R_i$ and a *large* $R_o$, the opposite of voltage amplifiers.
---
@diagram diagrams/p2_input.svg "Input side: $i_s$ splits between $R_s$ and $R_i$"
@sol p2.md "Input divider:"
@sol p2.md "Why a current divider:"
At the input (orange), $R_s$ and $R_i$ are in parallel across the source, so $i_s$ splits between them. A current divider gives the branch you want the **other** resistor over the sum. That's the opposite of the voltage divider, and an easy sign to flip by mistake.
---
@diagram diagrams/p2_output.svg "Output side: $A_{is} i_i$ splits between $R_o$ and $R_L$"
@sol p2.md "Output divider:"
Same idea at the output: the controlled source pushes $A_{is} i_i$, and it splits between $R_o$ and $R_L$. The share reaching the load is $R_o/(R_o + R_L)$.
---
@diagram diagrams/p2_model.svg "Overall: input divider × $A_{is}$ × output divider"
@sol p2.md "Overall gain:"
@sol p2.md "Attenuation terms:"
Chain them together: $A_i$ = (input divider) × $A_{is}$ × (output divider). The two dividers are always ≤ 1, and they are the losses the constraints limit.
---
@diagram diagrams/p2_input.svg "Constraint I lives here: at least 83% of $i_s$ must reach $R_i$"
@sol p2.md "Reading constraint I:"
@sol p2.md "Constraint I:"
"Loss at most 17%" turns into "the input factor is ≥ 0.83". That needs $R_i$ to be small compared with $R_s$.
---
@sol p2.md "The algebra:"
@code p2.py "k_i = "
@mark "0.205"
Clear the fraction and solve: $R_i \le 0.17/0.83 \cdot R_s = 0.205\,R_s$.
---
@diagram diagrams/p2_load.svg "Constraint II: double $R_L$ and compare the two output currents"
@sol p2.md "Constraint II ratio:"
@sol p2.md "Where the ratio comes from:"
For constraint II, compare $i_o$ at $2R_L$ with $i_o$ at $R_L$. Everything except the output divider is the same for both, so it cancels. Doubling the load can only *lower* $i_o$, so the ratio must be ≥ 0.83.
---
@sol p2.md "Constraint II solved:"
@code p2.py "k_o = "
@mark "3.88"
Cancel $R_o$, cross-multiply and collect: $R_o \ge 3.88\,R_L$. The output resistance has to be big compared with the load, as expected for a current amplifier.
---
@diagram diagrams/p2_gain.svg "The three amplifier parameters: $R_i$, $A_{is}$, $R_o$"
@sol p2.md "Worst case:"
@sol p2.md "Why these are the worst case:"
Constraint III asks for $A_i \ge 17$ for *any* design that meets I and II. The worst allowed design has the largest $R_i$ and the smallest $R_o$, so size $A_{is}$ for that one.
---
@sol p2.md "Constraint III:"
Substitute $R_i = 0.205R_s$ and $R_o = 3.88R_L$. $R_s$ and $R_L$ cancel, leaving pure numbers: the two dividers multiply to 0.660.
---
@answer $A_{is,min} \approx 25.7$ (25.76)
@sol p2.md "Ais min:"
@sol p2.md "The division:"
@sol p2.md "Note: $17/0.660"
@code p2.py "Ais_min"
$17/0.660 = 25.76$. The sheet says 25.7, but a *minimum* should be rounded **up**: with exactly 25.7 the overall gain is 16.96, just short. On an exam, write 25.8 or "≈ 25.76".
---
@answer $R_i \le 20.5$ kΩ, $R_o \ge 3.88$ kΩ
@sol p2.md "Ri max:"
@sol p2.md "Ro min:"
@ref notes/hw-problems.md "(b) If $R_s = 100$"
Part (b) just plugs in the given $R_s = 100$ kΩ and $R_L = 1$ kΩ.
---
@diagram diagrams/p2_output.svg "Open the output: all of $A_{is} i_i$ flows through $R_o$"
@sol p2.md "Open-circuit output match:"
@sol p2.md "Where $A_{is} i_i R_o$"
Part (c): a current amplifier and a voltage amplifier are two views of the same box if they give the same **open-circuit output voltage**. Remove $R_L$ and the Norton current has nowhere to go but $R_o$, so $v_{oc} = A_{is} i_i R_o$. That's the Norton-to-Thévenin swap.
---
@sol p2.md "Substitute ii:"
The voltage amplifier's $v_{oc}$ is $A_{vo} v_i$. Write $i_i = v_i/R_i$ and the $v_i$ cancels: $A_{vo} = A_{is} R_o/R_i$.
---
@answer $A_{vo} \approx 4.86$ V/V
@sol p2.md "Avo value:"
@code p2.py "Avo = "
$25.7 \times 3.88/20.5 = 4.86$. It comes out small because $R_i$ is much bigger than $R_o$ here.

=== p3 | Q3 · Source follower measurement | solution=solutions/p3.md | files=checks/p3.py | sub=Work backwards from two measurements to g_m and r_o
---
@diagram diagrams/p3_circuit.svg "The source follower: input at the gate, output at the source, current-source bias"
@ref notes/hw-problems.md "## Question 3"
This problem runs backwards: instead of computing the gain from $g_m$ and $r_o$, you're given two **measurements** and have to find $g_m$ and $r_o$. Two unknowns need two equations: one from $A_{vo}$ and one from the load test.
---
@diagram diagrams/p3_ss_model.svg "Small-signal model: drain at AC ground, $g_m v_{gs}$ and $r_o$ both from D to the source node"
@sol p3.md "Small-signal picture:"
The sheet goes straight to formulas, so here is the picture behind them. The drain is at AC ground and the current source $I$ is an open, so the source node sees just $r_o$ and, when it's attached, $R_L$.
---
@diagram diagrams/p3_ss_open.svg "No load: all of $g_m v_{gs}$ flows through $r_o$"
@sol p3.md "Open-circuit gain:"
@mark "0.88"
With $R_L$ removed, $v_o = g_m v_{gs} r_o$ and $v_{gs} = v_i - v_o$. That gives the standard follower gain $g_m r_o/(1 + g_m r_o)$: just under 1, and 0.88 here.
---
@diagram diagrams/p3_th_model.svg "Any amplifier's output as a Thévenin model: $A_{vo} v_i$ behind $R_o$"
@sol p3.md "Loaded gain:"
Now the load test. Model the follower's output as a Thévenin source: $A_{vo} v_i$ in series with $R_o$. Attaching $R_L$ makes a voltage divider.
---
@diagram diagrams/p3_th_divider.svg "The divider $R_L/(R_L+R_o)$ is ½ exactly when $R_L = R_o$"
@sol p3.md "Halving means"
@sol p3.md "Why: halved"
This is the measurement trick: the gain drops to half when the divider is ½, and that happens exactly when $R_L = R_o$. So the $R_L$ that halves the gain *is* the output resistance, 2 kΩ.
---
@sol p3.md "CD output resistance:"
@sol p3.md "The ratio:"
Now there are two equations with the same denominator $1 + g_m r_o$. Divide $A_{vo}$ by $R_o$ and both the denominator and the $r_o$ cancel, leaving $g_m$.
---
@answer $g_m = 0.44$ mS
@sol p3.md "gm value:"
@code p3.py "gm = Avo/Ro"
$0.88 / 2000\ \Omega = 0.44$ mS.
---
@sol p3.md "Ro relationship:"
@sol p3.md "Solve for $r_o$:"
Part (b): go back to the $R_o$ formula and solve it for $r_o$. Multiply out, then collect the $r_o$ terms on one side.
---
@sol p3.md "ro value:"
@code p3.py "ro = Ro/"
$1 - (2000)(0.00044) = 0.12$, so $r_o = 2000/0.12 = 16.7$ kΩ.
---
@answer $g_m = 0.44$ mS, $r_o \approx 16.7$ kΩ
@sol p3.md "Check: $g_m r_o"
@sol p3.md "Rounding:"
Check both measurements: $g_m r_o = 7.33$ gives $A_{vo} = 0.88$ ✓ and $R_o = 2.0$ kΩ ✓. Because $g_m r_o$ is only 7.33, the follower falls noticeably short of unity gain.

=== p4 | Q4 · High-frequency pulse amplifier | solution=solutions/p4.md | files=checks/p4.py | sub=A CS stage drives a 50 Ω cable into a CG stage
---
@diagram diagrams/p4_circuit.svg "$Q_1$ drives a 50 Ω coax, which is terminated by $Q_2$'s source; $R_D$ sets the output"
@ref notes/hw-problems.md "## Question 4"
Two transistors with a cable between them. The key fact is in the problem statement: for no reflections, $Q_2$ must look like **50 Ω** to the cable. Everything else follows from that one number.
---
@diagram diagrams/p4_cs.svg "$Q_1$: gate in, drain out, source grounded → common source"
@sol p4.md "Q1 type:"
@sol p4.md "How to tell:"
To name a stage, find the terminal at AC ground. $Q_1$'s source is grounded, its input is the gate and its output is the drain: **common source**.
---
@diagram diagrams/p4_cg.svg "$Q_2$: source in, drain out, gate grounded → common gate"
@answer $Q_1$: CS, $Q_2$: CG
@sol p4.md "Q2 type:"
$Q_2$'s gate is grounded, the signal enters at its source from the cable, and it leaves at the drain: **common gate**. A CG input is low-resistance, which is what a 50 Ω cable needs.
---
@diagram diagrams/p4_rin.svg "Looking into $Q_2$'s source: $R_{in} = 1/g_{m2}$"
@answer $g_{m2} = 0.02$ S
@sol p4.md "CG input resistance:"
@sol p4.md "The arithmetic:"
@code p4.py "gm2 = 1/Ri2"
Looking into a source you see $1/g_m$ (with large $r_o$). Setting $1/g_{m2} = 50\ \Omega$ gives $g_{m2} = 20$ mS. The transistor has to be biased so that it terminates the cable.
---
@diagram diagrams/p4_id.svg "One signal current: through $Q_1$, the cable, $Q_2$ and $R_D$"
@sol p4.md "Same current:"
Part (c). The orange path is a single series loop: whatever current $Q_1$ sinks has to come through the cable from $Q_2$, which pulls it from $R_D$. So it's the **same $i_d$** everywhere along it.
---
@sol p4.md "Same gm:"
@sol p4.md "Why same bias"
Since $g_m = 2I_D/V_{OV}$, the same bias point means the same $g_m$: $g_{m1} = 0.02$ S too.
---
@answer $|i_d| = 0.06$ mA (negative pulses)
@sol p4.md "Current amplitude:"
@sol p4.md "Sign:"
@code p4.py "id1 = gm1*vi"
A CS transistor turns gate voltage into drain current: $i_d = g_{m1} v_i = 0.02 \times 3$ mV $= 60\ \mu$A. A positive input pulse *increases* the current pulled down out of the drain, so the drain voltage pulses go negative.
---
@diagram diagrams/p4_vd1.svg "$Q_1$'s drain is loaded by the terminated cable: 50 Ω"
@sol p4.md "What loads"
@sol p4.md "Drain voltage:"
Part (d). What resistance does $Q_1$'s drain current flow into? The matched cable, which looks like its 50 Ω termination. So $v_{d1} = i_d \times 50\ \Omega = 3$ mV.
---
@answer $|v_{d1}| = 3$ mV (gain of $-1$)
@sol p4.md "Sign (d):"
$Q_1$ has a gain of exactly $-1$ because $g_{m1} \cdot 50\ \Omega = 1$. It isn't there for voltage gain. It turns the input into a current that can travel down the matched cable.
---
@diagram diagrams/p4_rd.svg "The CG stage delivers $i_d$ into $R_D$: $v_o = i_d R_D$"
@sol p4.md "CG gain:"
@ref notes/hw-problems.md "(e) What value of"
Part (e). The CG voltage gain is $g_{m2} R_D$, applied to the 3 mV arriving at its source. Set the output to 1 V and solve for $R_D$.
---
@answer $R_D \approx 16.7$ kΩ
@sol p4.md "Same answer by following"
@sol p4.md "Rounding (e):"
@code p4.py "RD = 1/"
A faster way: the CG stage passes the same 60 µA from source to drain (it's a **current buffer**), so $R_D = 1\ \text{V} / 60\ \mu\text{A} = 16.7$ kΩ. All of the voltage gain, 333 overall, happens at $R_D$.

=== p5 | Q5 · Cascaded CD and CG stages | solution=solutions/p5.md | files=checks/p5.py | sub=Characterise each stage alone, then cascade with voltage dividers
---
@diagram diagrams/p5_circuit.svg "Two stages: (a) a CD with $R_S = 3$ kΩ, (b) a CG with $R_D = 20$ kΩ, $R_S = 10$ kΩ and an 11 kΩ load"
@ref notes/hw-problems.md "## Question 5"
The standard cascade recipe: find each stage's **open-circuit gain, $R_{in}$ and $R_{out}$** on its own, replace each stage with its two-port model, then multiply gains and dividers. Both stages have $g_m = 5$ mS, so $1/g_m = 200\ \Omega$ will keep coming up.
---
@diagram diagrams/p5_cd.svg "Stage (a): input at the gate, output at the source → common drain"
@sol p5.md "CD small-signal model:"
Start with stage (a), the CD (source follower).
---
@diagram diagrams/p5_cd_model.svg "CD small-signal model: drain at AC ground, $g_m v_{gs}$ feeding the source node, $R_S$ to ground"
@sol p5.md "Building the model:"
The supplies at both ends become AC grounds, $r_o$ is left out, and the ∞ capacitor passes the source voltage straight to $v_{o1}$.
---
@diagram diagrams/p5_cd_vgs.svg "$v_{gs}$ is measured between G (at $v_i$) and S (at $v_{o1}$)"
@sol p5.md "CD vgs:"
@sol p5.md "Why: the gate is at"
This is the step that makes a follower different: the source isn't grounded, it *is* the output. So $v_{gs} = v_i - v_{o1}$, which is smaller than $v_i$. That built-in negative feedback is why the gain stays below 1.
---
@diagram diagrams/p5_cd_out.svg "All of $g_m v_{gs}$ flows down through $R_S$, so $v_{o1} = g_m v_{gs} R_S$"
@sol p5.md "CD output node:"
@sol p5.md "Solve for $v_{o1}$"
Follow the orange path: the controlled current flows into the source node and out through $R_S$. Substitute $v_{gs}$, and $v_{o1}$ shows up on both sides. Collect the terms.
---
@answer $v_{o1}/v_i = 0.9375$
@sol p5.md "CD gain:"
@sol p5.md "Lecture form:"
@code p5.py "Av1 = "
$g_m R_S = 15$, so the gain is 15/16. It's the lecture's follower formula with $R_S$ in place of $r_o$, because $R_S \parallel r_o \to R_S$ when $r_o \to \infty$.
---
@diagram diagrams/p5_cdro_setup.svg "Output resistance: $v_i = 0$ (gate grounded), test source $v_x$ on the output"
@sol p5.md "CD Ro test setup:"
@sol p5.md "CD Ro vgs:"
For $R_{o1}$: zero the input (so the gate is grounded) and drive the output with $v_x$. Now $v_{gs} = 0 - v_x$. Unlike in Q1, the controlled source does **not** switch off here, because $v_x$ itself sets $v_{gs}$.
---
@diagram diagrams/p5_cdro_kcl.svg "KCL at the source node: $i_x$ and $g_m v_{gs}$ come in, $v_x/R_S$ goes out"
@sol p5.md "CD Ro KCL:"
@sol p5.md "Note: this line on the sheet"
@mark "sign slip"
KCL at the orange node. Into the node come $i_x$ and $g_m v_{gs}$ (the arrow points down into S). Out of it goes $v_x/R_S$. The sheet's middle line has the sign of $g_m v_x$ flipped. Its final answer is still right, but write the KCL correctly yourself.
---
@sol p5.md "Solve for $i_x$"
Since $v_{gs} = -v_x$, the term $-g_m v_{gs}$ becomes $+g_m v_x$. Both terms in $i_x$ are positive: the resistor and the transistor *both* help absorb the test current.
---
@answer $v_{o1}/v_i = 0.9375$, $R_{o1} = 188\ \Omega$
@sol p5.md "CD Ro value:"
@sol p5.md "Interpretation: $R_{o1}"
@code p5.py "Ro1 = "
$R_{o1} = 3\,\text{k}/16 = 188\ \Omega$. Better to remember it as $R_S \parallel 1/g_m = 3\text{k}\parallel 200$. A follower has a **low output resistance**, about $1/g_m$, which is why it's used as a buffer.
---
@diagram diagrams/p5_cg.svg "Stage (b): gate grounded, input at the source, output at the drain → common gate"
@sol p5.md "CG small-signal model:"
@ref notes/hw-problems.md "(b) Find the open-circuit voltage gain"
Stage (b), the CG.
---
@diagram diagrams/p5_cg_model.svg "CG model: $v_{i2}$ drives S, $R_S$ to ground, $g_m v_{gs}$ from D to S, $R_D$ and $R_L$ on the drain"
@sol p5.md "Building the model: the gate is grounded"
In the model, the gate is a ground and $v_{i2}$ drives the source node. Both supply rails become AC grounds, so $R_D$ and $R_S$ each go to ground.
---
@diagram diagrams/p5_cg_vgs.svg "Gate at 0, source at $v_{i2}$: $v_{gs} = -v_{i2}$"
@sol p5.md "CG vgs:"
With the gate at 0 and the source at $v_{i2}$, $v_{gs} = -v_{i2}$. Raising the input *lowers* $v_{gs}$.
---
@diagram diagrams/p5_cg_out.svg "$g_m v_{gs}$ is pulled down out of the drain node, through $R_D \parallel R_L$"
@sol p5.md "CG output:"
At the drain, the current $g_m v_{gs}$ leaves the node downward, so $v_o = -g_m v_{gs}(R_D\parallel R_L)$. Substitute $v_{gs} = -v_{i2}$ and the two minus signs cancel: **CG is non-inverting**.
---
@diagram diagrams/p5_cgoc_avo.svg "Open-circuit gain: remove $R_L$, only $R_D$ is left on the drain"
@sol p5.md "CG open circuit:"
@sol p5.md "CG Avo:"
@sol p5.md "Units: kΩ"
The question asks for the *open-circuit* gain, so drop $R_L$ (it comes back in (c) as a divider). $A_{vo} = g_m R_D = 5 \times 20 = 100$.
---
@diagram diagrams/p5_cgri_ri.svg "Input resistance: drive the source with $v_x$ and add up the current it supplies"
@sol p5.md "CG Ri current:"
@sol p5.md "KCL at the source node: the test"
KCL at the orange source node. The input supplies current to two things: $R_S$ ($v_{i2}/R_S$) and the transistor. Since $v_{gs} = -v_{i2}$, the $g_m$ source carries $g_m v_{i2}$ out of the node, upward, so the input has to supply that as well.
---
@answer $A_{vo2} = 100$, $R_{i2} = 196\ \Omega$
@sol p5.md "CG Ri value:"
@sol p5.md "Interpretation: $R_{i2}"
@code p5.py "Ri2 = "
$R_{i2} = R_S \parallel 1/g_m = 10\text{k} \parallel 200 = 196\ \Omega$. It's the same "$1/g_m$ looking into a source" as the CD output. A CG has a **low input resistance**.
---
@diagram diagrams/p5_cgro_ro.svg "Output resistance: $v_{i2} = 0$ grounds S, so $v_{gs} = 0$ and only $R_D$ is left"
@sol p5.md "CG Ro setup:"
@sol p5.md "CG Ro value:"
@sol p5.md "Why $v_{gs} = 0$"
For $R_{o2}$, short the input. Now both the gate and the source are grounded, so $v_{gs} = 0$ and the controlled source is off. Here it *does* switch off, unlike the CD case, because $v_x$ is on the drain and can't change $v_{gs}$. Only $R_D$ is left.
---
@answer $A_{vo2} = 100$, $R_{i2} = 196\ \Omega$, $R_{o2} = 20$ kΩ
@sol p5.md "Answer (b)"
Stage (b) done: big gain, tiny input resistance, large output resistance.
---
@diagram diagrams/p5_cas_model.svg "Each stage replaced by its two-port model: $A_{vo} v_{in}$ behind $R_{out}$, loaded by the next $R_{in}$"
@sol p5.md "Cascade model:"
@sol p5.md "Note: in this figure"
@ref notes/hw-problems.md "(c) Find the overall voltage gain"
Part (c): replace each stage with its model. One fix to the sheet's figure: the second stage's resistors are 20 **k**Ω and 11 **k**Ω. The divider ratio doesn't change.
---
@sol p5.md "Why the CD's gain"
0.9375 was computed with nothing on the CD output, so it's that stage's open-circuit gain. The loading by stage 2 goes in as a separate divider, which avoids counting it twice.
---
@diagram diagrams/p5_cas_div1.svg "Divider 1: $R_{o1} = 188\ \Omega$ into $R_{i2} = 196\ \Omega$, about half is lost"
@sol p5.md "Gv formula:"
@sol p5.md "The two dividers:"
Between the stages (orange), 188 Ω drives 196 Ω, so only 51% gets through. A follower's low $R_o$ isn't low enough for a CG's even lower $R_{in}$.
---
@diagram diagrams/p5_cas_div2.svg "Divider 2: $R_{o2} = 20$ kΩ into $R_L = 11$ kΩ, 35% reaches the load"
@sol p5.md "Gv value:"
@code p5.py "Gv exact"
At the load, 20 kΩ into 11 kΩ passes 35%. Multiply: $0.9375 \times 0.510 \times 100 \times 0.355$.
---
@answer $G_v \approx 17$ V/V
@diagram diagrams/p5_cas_all.svg "The whole chain: 0.9375 × 0.51 × 100 × 0.355 ≈ 17"
@sol p5.md "Answer (c)"
About 17. Of the CG's ×100, the two dividers eat roughly 80%: the price of mismatched impedances between the stages.

=== p6 | Q6 · Two-stage amplifier power analysis | solution=solutions/p6.md | files=checks/p6.py | sub=CS into CD: each stage's parameters, the cascade gain, and the power budget
---
@diagram diagrams/p6_circuit.svg "The two-stage amplifier: M1 (left) and M2 (right), every capacitor a short at AC"
@ref notes/hw-problems.md "## Question 6"
A full biased two-stage amplifier. Same recipe as Q5: characterise each stage, cascade the models, then a power budget. The first job is reading the circuit: which capacitor shorts what.
---
@diagram diagrams/p6_s1.svg "Stage 1 (orange): the 10 k divider, M1, the 2 mA source, R and its bypass C"
@sol p6.md "Stage 1 type:"
Stage 1 is everything around M1. The 10 k/10 k divider biases the gate, the 2 mA source feeds the drain, and $R$ with its capacitor sits under the source.
---
@diagram diagrams/p6_ac1.svg "At AC: the bypass C shorts $R$ (so M1's source is grounded), and the 2 mA source is an open"
@sol p6.md "Why common source:"
The capacitor across $R$ is a **bypass capacitor**. At AC it shorts $R$, which puts M1's source at ground. Gate in, drain out, source grounded: common source.
---
@diagram diagrams/p6_s1.svg "DC: the 2 mA source is the only way into M1's drain"
@sol p6.md "ID1:"
@sol p6.md "Why it is clear:"
The bias current needs no calculation: an ideal 2 mA source feeds M1's drain, and the coupling capacitor blocks every other DC path. So $I_{D1} = 2$ mA.
---
@sol p6.md "gm1:"
@sol p6.md "Where $\sqrt{2k_n I_D}$"
@code p6.py "gm1 = sqrt"
The sheet uses $g_m = \sqrt{2k_nI_D}$, the version for when you know $I_D$ but not $V_{OV}$. It comes from eliminating $V_{OV}$ between the square law and $g_m = k_nV_{OV}$. Result: 2 mS.
---
@sol p6.md "ro1:"
$r_{o1} = 1/(\lambda I_D) = 1/(0.01 \times 2\ \text{mA}) = 50$ kΩ. With $\lambda$ in V⁻¹ and $I_D$ in mA, the answer comes out in kΩ.
---
@diagram diagrams/p6_s1_model.svg "Stage 1 small-signal model: both 10 k to ground, $g_{m1} v_{gs}$ and $r_{o1}$ on the drain"
@sol p6.md "Stage 1 AC simplifications:"
@sol p6.md "Where the two 10"
Building the model: $R$ disappears (bypassed), the 2 mA source opens, and the upper 10 k now goes to the AC-grounded 10 V rail. So both 10 k resistors run from the gate to ground.
---
@diagram diagrams/p6_s1_gain.svg "The drain sees only $r_{o1}$: $v_{o1} = -g_{m1} v_{gs} r_{o1}$"
@sol p6.md "Av1:"
@sol p6.md "Why only $r_{o1}$"
With the current source open, $r_{o1}$ is the only resistance at the drain, so the gain is the **intrinsic gain** $-g_m r_o = -100$. That's the most a single transistor can give, and it's open-circuit. Stage 2 will load it.
---
@diagram diagrams/p6_s1_rin.svg "Input resistance: the gate draws nothing, so $R_{i1}$ is the two 10 k in parallel"
@sol p6.md "Ri1:"
@sol p6.md "Ro1:"
@answer $A_{v1} = -100$, $R_{i1} = 5$ kΩ, $R_{o1} = 50$ kΩ
The gate is an open, so the input sees just $10\text{k}\parallel10\text{k} = 5$ kΩ. Looking back into the drain with $v_i = 0$ you see only $r_{o1}$: $R_{o1} = 50$ kΩ.
---
@diagram diagrams/p6_s2.svg "Stage 2 (orange): the 100 k divider, M2, $R_D$ with its C, the 14 mA source"
@sol p6.md "Stage 2 type:"
@ref notes/hw-problems.md "(b) What is Stage 2"
Stage 2 is M2 and its bias parts.
---
@diagram diagrams/p6_ac2.svg "The C across $R_D$ shorts M2's drain to the 10 V rail (AC ground); the 14 mA source opens"
@sol p6.md "Why common drain:"
Look at the capacitor next to $R_D$: it connects M2's drain to the rail, so at AC the drain is grounded and $R_D$ drops out. Input at the gate, output at the source: **common drain**.
---
@sol p6.md "ID2:"
@sol p6.md "Why: the 14 mA"
@sol p6.md "gm2:"
@sol p6.md "ro2:"
@code p6.py "gm2 = sqrt"
As in stage 1, the current source fixes the bias: $I_{D2} = 14$ mA. Then $g_{m2} = \sqrt{2 \cdot 3 \cdot 14} = 9.165$ mS and $r_{o2} = 1/(0.01\cdot14) = 7.14$ kΩ.
---
@diagram diagrams/p6_s2_model.svg "Stage 2 model: both 100 k to ground, $g_{m2} v_{gs}$ and $r_{o2}$ from the grounded drain to the source node"
@sol p6.md "Stage 2 model:"
In the model, the drain is a ground and $g_{m2} v_{gs}$ and $r_{o2}$ both connect it to the source node. It's the Q3 follower again, with $r_{o2}$ as the only resistance at the source.
---
@diagram diagrams/p6_s2_vgs.svg "Follower again: $v_{gs} = v_i - v_o$"
@sol p6.md "Stage 2 vgs:"
The output is at the source, so $v_{gs} = v_i - v_o$, exactly as in Q5(a).
---
@diagram diagrams/p6_s2_out.svg "$g_{m2} v_{gs}$ flows into the source node and out through $r_{o2}$"
@sol p6.md "Stage 2 output node:"
@sol p6.md "Stage 2 collect:"
@sol p6.md "Moving terms:"
Ohm's law on $r_{o2}$ at the orange node, then move the $v_o$ terms to the left side.
---
@sol p6.md "Av2:"
@code p6.py "Av2 = "
$g_{m2} r_{o2} = 65.4$, so $A_{v2} = 65.4/66.4 = 0.985$. A much better follower than Q3's: a large bias current gives a large $g_m$.
---
@diagram diagrams/p6_s2_rin.svg "$R_{i2}$: the two 100 k resistors in parallel"
@sol p6.md "Ri2:"
Again the gate draws nothing: $R_{i2} = 100\text{k}\parallel100\text{k} = 50$ kΩ.
---
@diagram diagrams/p6_s2ro_ro.svg "$R_{o2}$: gate grounded, test source $v_x$ on the source node"
@sol p6.md "Ro2 setup:"
@sol p6.md "Ro2 KCL:"
The same test as Q5(a), and this time the sheet's KCL is right: $i_x$ and $g_{m2} v_{gs}$ flow in, $v_x/r_{o2}$ flows out. Substitute $v_{gs} = -v_x$.
---
@answer $A_{v2} = 0.985$, $R_{i2} = 50$ kΩ, $R_{o2} = 107.5\ \Omega$
@sol p6.md "Ro2 value:"
@sol p6.md "Interpretation: $R_{o2}"
@code p6.py "Ro2 = "
$R_{o2} = r_{o2}\parallel 1/g_{m2} = 7.14\text{k}\parallel109 = 107.5\ \Omega$. Once more, a follower's output resistance is about $1/g_m$.
---
@diagram diagrams/p6_cas_model.svg "The cascade: $v_i$ → $R_{i1}$; $-100v_{i1}$ behind 50 k into 50 k; $0.985v_{i2}$ behind 107 Ω into 100 Ω"
@sol p6.md "Cascade model:"
@ref notes/hw-problems.md "(c) Find the overall voltage gain"
Part (c): put the stage models in a chain, the same as in Q5.
---
@diagram diagrams/p6_cas_in.svg "The ideal source $v_i$ connects straight to $R_{i1}$: no divider"
@sol p6.md "vi1:"
@sol p6.md "Why no input divider"
No source resistance is given, so $v_i$ appears across $R_{i1}$ in full. The 5 kΩ doesn't matter for the gain here. It would if $v_i$ had a source resistance.
---
@diagram diagrams/p6_cas_div1.svg "Divider 1: $R_{o1} = 50$ k into $R_{i2} = 50$ k, exactly half"
@sol p6.md "vi2:"
50 k into 50 k is exactly ½, so stage 1's $-100$ becomes $-50$ once loaded. Because $R_{o1} = r_{o1}$ is so large, stage 2's 50 kΩ input loads it heavily.
---
@diagram diagrams/p6_cas_div2.svg "Divider 2: $R_{o2} = 107$ Ω into $R_L = 100$ Ω, about half again"
@sol p6.md "vo:"
@sol p6.md "Where the 100"
107 Ω into 100 Ω passes 48%. $R_L$ connects to the 10 V rail, but that rail is AC ground, so it's an ordinary load to ground.
---
@answer $A_v = -23.74$ V/V
@sol p6.md "Av total:"
@code p6.py "Av = -100"
Multiply: $(1)(-50)(0.4748) = -23.74$. Two halving dividers cost a factor of 4: the CD stage doesn't add gain, it lets a 100 Ω load be driven at all.
---
@diagram diagrams/p6_dc.svg "The four DC branches from 10 V to ground: M1 (2 mA), M2 (14 mA), and the two bias dividers"
@sol p6.md "DC branches:"
@sol p6.md "The four branches"
@ref notes/hw-problems.md "(d) Find the total DC power"
Part (d), power. At DC, every capacitor is open, so trace each path from the 10 V rail to ground (orange): two transistor branches and two resistor dividers. $R_L$ is behind a capacitor and carries no DC.
---
@answer $P_{DC} = 165.5$ mW
@sol p6.md "PDC:"
@code p6.py "P = (I1+I2)"
Each branch has the full 10 V across it, so $P = V \cdot I$ for the current-source branches and $V^2/R$ for the dividers: $160 + 5 + 0.5 = 165.5$ mW. The 14 mA follower branch dominates.
---
@diagram diagrams/p6_load.svg "The signal power ends up in $R_L$"
@sol p6.md "RMS of the output"
@sol p6.md "Po RMS:"
@code p6.py "vorms = "
A sine of peak $V_p$ has an RMS value of $V_p/\sqrt2$. Scale by $|A_v|$, square, and divide by $R_L$: $P_o = 0.282$ mW.
---
@answer $P_o = 0.282$ mW, ratio ≈ 0.17%
@sol p6.md "Power ratio:"
@sol p6.md "Answer (d)"
Only 0.17% of the supply power reaches the load as signal. Class-A small-signal amplifiers spend almost everything on keeping the transistors biased, which is why power amplifiers use other topologies.
