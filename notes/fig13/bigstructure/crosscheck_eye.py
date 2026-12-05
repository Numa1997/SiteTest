# Fig. 13, big-space plots session (5 December 2026): the CPU ring preview against the stored GPU eye (runs v4 + t1, eye_t_3000.npy,
# R2 index notes/fig13/runs/r2/derived-deep.json, 3840 x 2160, centre (0, 0), 28.8 x 16.2 kg m^2/s, t* in s to 958 s, -1 = not parted).
# Every ring start with E below the largest energy whose ring lies whole inside the eye window (77.76 J) is compared with the eye pixel
# that contains its kick. The two kicks differ by at most half a pixel (0.00375 kg m^2/s), so on chaotic ground t* differs; the test is
# the verdict "parted by 95.8 s" and by 958 s, start by start, and the share parted per ring.
#   python3 crosscheck_eye.py RUNDIR EYE.npy OUT.json
import sys, json, math, numpy as np
RUN, EYE, OUT = sys.argv[1:4]
E = np.load(RUN + '/E.npy'); phi = np.load(RUN + '/phi.npy'); import os
T = np.load(RUN + '/tstar_s.npy') if os.path.exists(RUN + '/tstar_s.npy') else None
A = json.load(open(RUN + '/A.json')); TS = np.load(RUN + '/A_tsteps.npy'); TA = np.where(TS[..., 1] >= 0, TS[..., 1] * A['step_s'], -1.0)
eye = np.load(EYE); H, W = eye.shape; KW = 77.76
EE, PP = np.meshgrid(E, phi, indexing='ij'); X = np.sqrt(EE) * np.cos(PP); Y = np.sqrt(EE) * np.sin(PP)
p1 = (11 * X - math.sqrt(7) * Y) / (4 * math.sqrt(3)); p2 = (5 * X + math.sqrt(7) * Y) / (4 * math.sqrt(3))
col = np.floor((p1 + 14.4) / 28.8 * W).astype(int); row = np.floor((8.1 - p2) / 16.2 * H).astype(int)
ok = (EE < KW) & (col >= 0) & (col < W) & (row >= 0) & (row < H); te = np.full(EE.shape, np.nan); te[ok] = eye[row[ok], col[ok]]
W96 = 300 * math.sqrt(1 / 9.8) * (1 + 1e-9); W958 = 3000 * math.sqrt(1 / 9.8) * (1 + 1e-9)
def verdict(t, w): return (t >= 0) & (t <= w)
r = dict(starts_compared=int(ok.sum()), all_inside_window=bool(ok[EE < KW].all()))
r['same_verdict_95_8s'] = float((verdict(TA, W96) == verdict(te, W96))[ok].mean())
rings = E < KW
r['share_by_ring_95_8s'] = dict(E_J=E[rings].tolist(), rings=verdict(TA, W96)[rings].mean(1).tolist(), eye=[float(verdict(te[i], W96)[ok[i]].mean()) for i in np.flatnonzero(rings)])
if T is not None:
    r['same_verdict_958s'] = float((verdict(T, W958) == verdict(te, W958))[ok].mean())
    r['share_by_ring_958s'] = dict(rings=verdict(T, W958)[rings].mean(1).tolist(), eye=[float(verdict(te[i], W958)[ok[i]].mean()) for i in np.flatnonzero(rings)])
d = np.abs(np.array(r['share_by_ring_95_8s']['rings']) - np.array(r['share_by_ring_95_8s']['eye'])); r['share_95_8s_largest_ring_difference'] = float(d.max())
if T is not None: r['share_958s_largest_ring_difference'] = float(np.max(np.abs(np.array(r['share_by_ring_958s']['rings']) - np.array(r['share_by_ring_958s']['eye']))))
json.dump(r, open(OUT, 'w'), indent=1); print({k: v for k, v in r.items() if not k.startswith('share_by')})
