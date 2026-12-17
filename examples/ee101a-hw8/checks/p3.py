"""Q3: source follower measurement. Units: V, mA, kOhm, mS."""
Avo, RLhalf = 0.88, 2.0
Ro = RLhalf                                # RL/(RL+Ro) = 1/2  ->  Ro = RL
gm = Avo/Ro; print(f"Ro = {Ro} k, gm = {gm:.3f} mS")
ro = Ro/(1-Ro*gm); print(f"1 - Ro*gm = {1-Ro*gm:.3f}, ro = {ro:.3f} k")
print(f"check: gm*ro = {gm*ro:.3f}, Avo = {gm*ro/(1+gm*ro):.4f}, Ro = {ro/(1+gm*ro):.4f} k")
