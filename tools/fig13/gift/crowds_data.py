# Fig. 13 film "Two crowds at the same energy" (5 December 2026, big-space plots session): the data the film page reads.
# Two crowds of kicks on the 40 J energy ring of the CPU ring preview (notes/fig13/bigstructure/rings_cpu.py; arrays in R2,
# index notes/fig13/bigstructure/rings-preview-r2-index.json):
#   calm crowd: around phi = 80.86 deg (grid angle nearest 81.2), the middle of the black island 71.0 ... 91.4 deg (not parted within 958 s);
#   chaotic crowd: around phi = 21.1 deg, where the stored t* is 3.36 s and every start within 8 grid points parted.
# Each crowd: N kicks in a disc of radius R (sqrt J) on the spin/fold plane around its spot (golden-angle spiral, so the disc is
# filled evenly and reproducibly). Every kick is checked here with the same RK4 kernel as the ring preview (numba, step 2h, twin
# theta1 + 1e-4, gap 0.1, watch 300 units): the calm crowd must not part, the chaotic crowd must part.
# The film integrates the crowds itself (same equations, same step) and checks its own energies; this file gives it the starts,
# the 40 J ring's stored t* (for the picture of the ring) and the verdicts.
#   python3 tools/fig13/gift/crowds_data.py RUNDIR
import sys, os, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'notes', 'fig13', 'bigstructure'))
import rings_cpu as K
RUN = sys.argv[1]; E0 = 40.0; N = 240; R = 0.012
T = np.load(os.path.join(RUN, 'tstar_s.npy')); Eg = np.load(os.path.join(RUN, 'E.npy')); phig = np.load(os.path.join(RUN, 'phi.npy'))
i40 = int(np.argmin(abs(Eg - E0))); assert abs(Eg[i40] - E0) < 1e-12
ring = T[i40]
def spiral(phi_rad):
    X0 = math.sqrt(E0) * math.cos(phi_rad); Y0 = math.sqrt(E0) * math.sin(phi_rad); k = np.arange(N)
    rr = R * np.sqrt((k + 0.5) / N); aa = k * math.pi * (3 - math.sqrt(5))
    X = X0 + rr * np.cos(aa); Y = Y0 + rr * np.sin(aa); p1, p2 = K.kicks(X ** 2 + Y ** 2, np.arctan2(Y, X)); return X, Y, p1, p2
out = dict(E_J=E0, N=N, R_sqrtJ=R, step_s=K.STEP, physics=dict(A=K.A, B=K.B, C=K.C, U1=K.U1, U2=K.U2), ring_phi_deg=np.degrees(phig).tolist(),
           ring_tstar_s=[round(float(v), 4) for v in ring], ring_watch_s=958.315, crowds={})
cps = np.array([K.nsteps(u) for u in (10, 30, 100, 300)], np.int64)
for name, ph in (('calm', 81.2109375), ('chaos', 21.09375)):
    j = int(np.argmin(abs(np.degrees(phig) - ph))); X, Y, p1, p2 = spiral(phig[j])
    Q = K.startQ(p1, p2); TS = -np.ones((N, 2), np.int32); GX = np.zeros(N); GM = np.zeros((N, 4), np.float32)
    K.run(Q, TS, GX, GM, 0, int(cps[-1]), K.STEP, K.THR2, cps); t = np.where(TS[:, 1] >= 0, TS[:, 1] * K.STEP, -1.0)
    Kk = K.Kenergy(p1, p2)
    out['crowds'][name] = dict(phi_deg=float(np.degrees(phig[j])), stored_tstar_s=float(ring[j]), p1=p1.tolist(), p2=p2.tolist(), K_J=Kk.tolist(),
                              tstar_s=[round(float(v), 4) for v in t], parted_share=float((t >= 0).mean()),
                              tstar_median_s=float(np.median(t[t >= 0])) if (t >= 0).any() else None)
    print(name, 'phi', round(float(np.degrees(phig[j])), 3), 'stored t*', ring[j], 'K range', round(Kk.min(), 4), round(Kk.max(), 4),
          'parted share', out['crowds'][name]['parted_share'], 'median t*', out['crowds'][name]['tstar_median_s'])
json.dump(out, open(os.path.join(HERE, 'crowds.json'), 'w'))
print('wrote', os.path.join(HERE, 'crowds.json'), os.path.getsize(os.path.join(HERE, 'crowds.json')))
