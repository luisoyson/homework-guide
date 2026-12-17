# EE101A HW8: Problems

## Question 1: PMOS Amplifier with Gate Resistor (18 pts)

In the circuit shown below, the PMOS transistor has $V_{tp} = -0.6$ V, $V_A = -100$ V, and operates with $V_D = 5$ V. Note the 3 MΩ gate resistor, which is another way to bias a CS stage, used here in addition to the current source. You may assume that any channel length modulation does not appreciably affect the DC biasing.

![Q1 circuit](diagrams/hw_p1_fig.png)

(a) Draw the small-signal equivalent circuit for this transistor amplifier. Label the input and output voltages and the source, gate and drain. Calculate all parameters/component values not given in the problem. (6 pts)

(b) What is the input resistance of the amplifier? What is the output resistance? (6 pts)

(c) What is the voltage gain $A_v = v_o/v_i$? How much does your calculation change if you assume $R_G \to \infty$? (6 pts)

## Question 2: Current Amplifier Design (15 pts)

The input of a current amplifier is to be connected to a current source with a source resistance $R_s$, and its output is connected to a load $R_L$, as shown below:

![Q2 current amplifier model](diagrams/hw_p2_fig.png)

Design constraints:
I. The attenuation loss at the amplifier input is at most 17%.
II. Doubling $R_L$ should not change the output current by more than 17%.
III. The overall current gain is at least 17.

(a) Find the minimum short-circuit current gain $A_{is}$. (10 pts)

(b) If $R_s = 100$ kΩ and $R_L = 1$ kΩ, find the maximum $R_i$ and the minimum $R_o$. (2 pts)

(c) If this amplifier were represented by an equivalent voltage amplifier (with identical values for the three parameters found in (a) and (b)), what would $A_{vo}$ be? (3 pts)

## Question 3: Source Follower Measurement (10 pts)

![Q3 source follower](diagrams/hw_p3_fig.png)

A source-follower circuit is shown. With $R_L$ removed, the open-circuit voltage gain $A_{vo} = v_o/v_i$ is measured to be 0.88. When $R_L$ is connected and varied, the gain is halved at $R_L = 2$ kΩ. If the amplifier remained linear during the measurement, what are $g_m$ and $r_o$?

(a) Find $g_m$. (5 pts)

(b) Find $r_o$. (5 pts)

## Question 4: High-Frequency Pulse Amplifier (13 pts)

The figure shows a scheme for coupling and amplifying a high-frequency pulse signal, using two MOSFETs whose details are not shown and a 50-Ω coaxial cable. For proper operation (no reflections back down the cable), $Q_2$ must present a 50-Ω resistance to the cable: the input resistance of $Q_2$ is 50 Ω. The input pulses are 3 mV.

![Q4 pulse amplifier](diagrams/hw_p4_fig.png)

(a) In what type of amplifier is $Q_1$ operating? $Q_2$? (2 pts)

(b) What is $g_{m2}$? (2 pts)

(c) If $Q_1$ and $Q_2$ are biased at the same point, what is the amplitude of the high-frequency current pulses in the drain of $Q_1$? (3 pts)

(d) What is the amplitude of the high-frequency voltage pulses at the drain of $Q_1$? (3 pts)

(e) What value of $R_D$ provides 1-volt pulses at the drain of $Q_2$? (3 pts)

## Question 5: Cascaded CD and CG Stages (14 pts)

Consider cascading a common-drain stage (a) and a common-gate stage (b), each with $g_m = 5$ mS and $r_o$ large enough to be ignored.

![Q5 CD stage (a) and CG stage (b)](diagrams/hw_p5_fig.png)

(a) Find the voltage gain $v_{o1}/v_i$ of the CD amplifier and its output resistance $R_{o1}$. (5 pts)

(b) Find the open-circuit voltage gain $v_o/v_{i2}$, the input resistance, and the output resistance of the CG amplifier. (6 pts)

(c) Find the overall voltage gain $v_o/v_i$ if the output of the CD stage is connected to the input of the CG stage. (3 pts)

## Question 6: Two-Stage Amplifier Power Analysis (18 pts)

Consider the two-stage amplifier shown. The coupling capacitors are "shorts" at the AC frequencies of interest. $V_t = 0.5$ V and $\lambda = 0.01\ \text{V}^{-1}$ for both transistors.

![Q6 two-stage amplifier](diagrams/hw_p6_fig.png)

(a) What is Stage 1? Assume M1 is in saturation and evaluate $A_{v1}$, $R_{i1}$ and $R_{o1}$ given $k_{n1} = 1\ \text{mA/V}^2$. (6 pts)

(b) What is Stage 2? Assume M2 is in saturation and evaluate $A_{v2}$, $R_{i2}$ and $R_{o2}$ given $k_{n2} = 3\ \text{mA/V}^2$. (6 pts)

(c) Find the overall voltage gain $v_o/v_i$. (3 pts)

(d) Find the total DC power dissipated in the amplifier and the RMS power in the 100 Ω load if $v_i(t) = 0.01 \sin\omega t$ V. What is the ratio of this RMS output power to the total DC power? (3 pts)
