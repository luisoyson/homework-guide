"""Q2: current-amplifier design constraints."""
a_in = 0.83                       # constraint I: input divider >= 0.83
k_i = (1-a_in)/a_in               # Ri <= k_i*Rs
k_o = (1.66-1)/(1-0.83)           # Ro >= k_o*RL  from 0.17Ro >= 0.66RL
print(f"Ri <= {k_i:.4f} Rs, Ro >= {k_o:.4f} RL")
out = k_o/(k_o+1); prod = a_in*out
print(f"input factor = {1/(1+k_i):.4f}, output factor = {out:.4f}, product = {prod:.4f}")
print(f"Ais_min = 17/{prod:.4f} = {17/prod:.3f}; with 0.660 -> {17/0.660:.3f}")
print(f"check Ai with Ais=25.7: {25.7*prod:.3f}")
Rs, RL = 100, 1
Ri, Ro = 0.205*Rs, 3.88*RL
print(f"Ri_max = {Ri:.2f} k, Ro_min = {Ro:.2f} k")
print(f"Avo = 25.7*{Ro}/{Ri} = {25.7*Ro/Ri:.3f}")
