"""Q6: CS (M1) -> CD (M2) two-stage amp. Units: V, mA, kOhm, mS."""
from math import sqrt
lam, kn1, kn2, I1, I2, VDD = 0.01, 1, 3, 2, 14, 10
gm1 = sqrt(2*kn1*I1); ro1 = 1/(lam*I1)
print(f"gm1 = {gm1:.3f} mS, ro1 = {ro1:.1f} k, Av1 = {-gm1*ro1:.1f}")
Ri1 = 10*10/20; Ro1 = ro1; print(f"Ri1 = {Ri1} k, Ro1 = {Ro1} k")
VOV1 = sqrt(2*I1/kn1); VOV2 = sqrt(2*I2/kn2)
print(f"VOV1 = {VOV1:.3f} V, VOV2 = {VOV2:.3f} V (from ID = kn VOV^2 / 2)")
gm2 = sqrt(2*kn2*I2); ro2 = 1/(lam*I2)
print(f"gm2 = {gm2:.4f} mS, ro2 = {ro2:.4f} k, gm2*ro2 = {gm2*ro2:.3f}")
Av2 = gm2*ro2/(1+gm2*ro2); Ro2 = ro2/(1+gm2*ro2)
print(f"Av2 = {Av2:.4f}, Ri2 = {100*100/200} k, Ro2 = {Ro2*1e3:.2f} ohm")
d1 = 50/(50+50); d2 = 0.1/(Ro2+0.1)
print(f"vi2/vi1 = {-100*d1:.1f}, 0.985*100/(107.47+100) = {0.985*100/207.47:.4f}")
Av = -100*d1*0.985*100/207.47; print(f"Av = {Av:.3f}")
P = (I1+I2)*VDD + VDD**2/20 + VDD**2/200
print(f"PDC = {I1+I2}*10 + {VDD**2/20} + {VDD**2/200} = {P:.2f} mW")
vorms = abs(Av)*0.01/sqrt(2); Po = vorms**2/100*1e3
print(f"vo,rms = {vorms*1e3:.2f} mV, Po = {Po:.4f} mW, ratio = {Po/P*100:.3f} %")
