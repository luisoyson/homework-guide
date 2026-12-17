"""Q5: CD -> CG cascade. Units: V, mA, kOhm, mS."""
gm, RS1, RD, RS2, RL = 5, 3, 20, 10, 11
Av1 = gm*RS1/(1+gm*RS1); Ro1 = RS1/(1+gm*RS1)
print(f"gm*RS = {gm*RS1}, Av1 = {Av1:.4f}, Ro1 = {Ro1*1e3:.1f} ohm")
Avo2 = gm*RD; Ri2 = 1/(1/RS2+gm); Ro2 = RD
print(f"Avo2 = {Avo2}, Ri2 = {Ri2*1e3:.2f} ohm, Ro2 = {Ro2} k")
d_in = Ri2/(Ro1+Ri2); d_out = RL/(Ro2+RL)
print(f"input divider = {d_in:.4f}, output divider = {d_out:.4f}")
print(f"Gv exact = {Av1*d_in*Avo2*d_out:.3f}")
print(f"Gv rounded (196,188) = {0.9375*196/(196+188)*100*11/31:.3f}")
