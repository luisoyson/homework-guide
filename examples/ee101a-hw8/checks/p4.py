"""Q4: CS -> 50 ohm cable -> CG. Units: V, A, ohm, S."""
Ri2 = 50; gm2 = 1/Ri2; gm1 = gm2; vi = 3e-3
id1 = gm1*vi; vd1 = id1*Ri2; RD = 1/(gm2*vd1)
print(f"gm2 = {gm2} S, id = {id1*1e3:.3f} mA, vd1 = {vd1*1e3:.3f} mV, RD = {RD/1e3:.3f} k")
print(f"check vo = id*RD = {id1*RD:.3f} V")
