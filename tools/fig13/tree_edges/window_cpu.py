# Fig. 13 tree edges: a window of angles on one energy ring, same physics and parting test as ring_cpu.py (imported).
# Usage: python3 window_cpu.py E_J phi_lo_deg phi_hi_deg n out.npz
# Scaled like the scaled rings, but at HALF their step: step h*sqrt(600/E) (h = 0.05/120 s), watch 3000*sqrt(600/E) units
# (the same number of turns as 958 s at 600 J), momentum gap divided by sqrt(E/600). Starts at cell centres of the window.
import sys, math, time, json
import numpy as np
from ring_cpu import run, H0, UNIT
E = float(sys.argv[1]); lo = float(sys.argv[2]); hi = float(sys.argv[3]); n = int(sys.argv[4]); out = sys.argv[5]
f = math.sqrt(600 / E); h = H0 * f; nstep = int(math.ceil(3000 * f * UNIT / h)); ps = 1 / f
phi = np.radians(lo + (np.arange(n) + .5) * (hi - lo) / n)
X = math.sqrt(E) * np.cos(phi); Y = math.sqrt(E) * np.sin(phi)
P1 = (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)); P2 = (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
t = time.time(); TS, DR = run(P1, P2, nstep, h, np.array([0.01, 0.1]) ** 2, ps); secs = time.time() - t
np.savez(out, phi=phi, ts=TS, drift=DR, h=h, nstep=nstep, E=E, pscale=ps, lo=lo, hi=hi)
pt = TS[:, 1] >= 0; d = np.degrees(phi)
print(json.dumps(dict(E=E, window_deg=[lo, hi], starts=n, h_s=h, watch_s=nstep * h, parted=int(pt.sum()),
                      parted_deg=float(pt.sum() * (hi - lo) / n), first_deg=float(d[pt].min()) if pt.any() else None,
                      last_deg=float(d[pt].max()) if pt.any() else None, drift_max=float(DR.max()), seconds=round(secs, 1))), flush=True)
