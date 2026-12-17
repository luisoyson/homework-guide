# Small-signal gain of the CS stage, by hand
kp, W, L = 200e-6, 2e-6, 0.18e-6
VGS, Vt, RD = 0.6, 0.4, 10e3

ID = 0.5 * kp * (W / L) * (VGS - Vt) ** 2   # saturation current
gm = 2 * ID / (VGS - Vt)                     # transconductance
Av = -gm * RD                                # voltage gain

print(f"ID = {ID*1e6:.1f} uA, gm = {gm*1e3:.2f} mS, Av = {Av:.1f} V/V")
