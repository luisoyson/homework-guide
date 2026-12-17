"""Q1: PMOS CS with 3 MOhm gate-drain resistor. Units: V, mA, kOhm, mS."""
ID, VS, VD, Vtp, VA, RG, RL = 5, 10, 5, -0.6, -100, 3000, 12
VG = VD                                  # no DC current in RG
VSG = VS - VG; VOV = VSG - abs(Vtp); VSD = VS - VD
print(f"VSG = {VSG} V, |VOV| = {VOV:.2f} V, VSD = {VSD} V, sat: {VSD >= VOV}")
gm = 2*ID/VOV; ro = abs(VA)/ID
print(f"gm = {gm:.4f} mS, ro = {ro:.1f} k")
Rp = ro*RL/(ro+RL); print(f"ro||RL = {Rp:.3f} k, gm*(ro||RL) = {gm*Rp:.3f}")
Rin = (Rp+RG)/(gm*Rp+1); print(f"Rin num = {Rp+RG:.1f} k, den = {gm*Rp+1:.3f}, Rin = {Rin:.1f} k")
Ro = RG*ro/(RG+ro); print(f"Ro = RG||ro = {Ro:.2f} k")
Av = (Rp - gm*RG*Rp)/(Rp+RG); Avinf = -gm*Rp
print(f"Av = {Av:.3f}, Av(RG->inf) = {Avinf:.3f}, change = {abs(Avinf-Av)/abs(Avinf)*100:.3f} %")
