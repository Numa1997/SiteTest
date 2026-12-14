#!/usr/bin/env python3
"""The family lines of closed orbits for a changed machine: one array per value of a parameter.
    python3 sweep.py OUT_DIR W H TMAX NAME=v0,v1,...        NAME one of g, m2, l2 (the others stay at the page's: equal rods, g = 9.8)
Same test as closed_map.py (which it imports): a strike from hanging still closes when both rods are straight together; for every
strike of the sheet and each of the first 12 times the upper rod passes straight it stores the lower rod's signed distance from
straight and the two turn numbers. Writes OUT_DIR/NAME-<value>.npz."""
import sys, time, pathlib, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
from chaos_map import coefficients, CONFIG
import closed_map as cm
J = int(__import__("os").environ.get("J", cm.J))            # how many passes of the upper rod through straight are kept
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
W, H, TMAX = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); name, vals = sys.argv[5].split('='); vals = [float(v) for v in vals.split(',')]
PW, PH = 20 * 16 / 9, 20.0
p1 = -PW + (np.arange(W) + .5) / W * 2 * PW; p2 = PH - (np.arange(H) + .5) / H * 2 * PH; P1, P2 = np.meshgrid(p1, p2); h = CONFIG['h']
for k, v in enumerate(vals):
    f = out / ('%s-%s.npz' % (name, ('%.4f' % v)))
    if f.exists(): continue
    c = dict(CONFIG); c[name] = v; A, B, C, U1, U2 = coefficients(c); t0 = time.time()
    S, M, N = cm.crossings(P1.ravel(), P2.ravel(), int(TMAX / h), h, J, A, B, C, U1, U2)
    np.savez_compressed(f, S=S.reshape(H, W, -1).astype(np.float32), M=M.reshape(H, W, -1).astype(np.int16), N=N.reshape(H, W, -1).astype(np.int16), value=v)
    print('%d/%d %s = %g: %.0f s' % (k + 1, len(vals), name, v, time.time() - t0), flush=True)
