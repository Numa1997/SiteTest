# Fig. 13, eye watch, the 1024 fill on GitHub runners: one shard of the new lattice points, run with the 512 run's own C kernel
# (dp_kernel.c through phys.advance, the same flags, step, energy projection and gap marks as engine.py).
#   python3 fill_shard.py SETUP512 CPU_CKPT STOP_STEP OUT_DIR --shard I --of N     points new[I::N] of the lattice (fill.py), to STOP_STEP
#   python3 fill_shard.py SETUP512 CPU_CKPT STOP_STEP OUT_DIR --test 500 [--test-step 4800000]
#        test: 500 points the 512 run already has (same choice as kaggle_fill.py), from the start, compared with the stored CPU results
# A shard writes OUT_DIR/shard-<I>-k<step>.npz at every 500 s and at STOP_STEP (idx, k, S, TS, T1, T2, E0, E0t, dEmax: the fields the
# gather needs to rebuild the engine's checkpoint), and OUT_DIR/shard-<I>.json (timing). The run stops if the energy error passes 1e-8.
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys, fill
ap = argparse.ArgumentParser(); ap.add_argument('setup512'); ap.add_argument('cpu_ckpt'); ap.add_argument('stop', type=int); ap.add_argument('out')
ap.add_argument('--shard', type=int); ap.add_argument('--of', type=int); ap.add_argument('--test', type=int); ap.add_argument('--test-step', type=int, default=4800000)
ap.add_argument('--steps', default='120000,240000,1200000', help='CHUNK,MARK,UPLOAD (rehearsal only)')
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
CHUNK, MARK, UPLOAD = (int(x) for x in a.steps.split(',')); H = phys.HRUN; E_TOL = 1e-8; T0 = time.time()
G = dict(np.load(a.setup512)); CP = dict(np.load(a.cpu_ckpt)); L = phys.kernel('fast')
assert float(G['h']) == H and float(G['thr']) == phys.THR and float(G['twin']) == phys.TWIN

def advance(S, TS, T1, T2, E0, E0t, k, nst):
    """Advance the points still together by nst steps from step k (compacted, padded to whole lanes, as engine.step_active)."""
    act = np.flatnonzero(TS < 0)
    if not act.size: return 0
    m = -(-act.size // phys.LANE) * phys.LANE
    sub = np.zeros((8, m)); sub[:, :act.size] = S[:, act]; ts = np.zeros(m, np.int64); ts[:act.size] = -1
    t1 = np.zeros(m, np.int64); t1[:act.size] = T1[act]; t2 = np.zeros(m, np.int64); t2[:act.size] = T2[act]
    e0 = np.zeros(2 * m); e0[:act.size] = E0[act]; e0[m:m + act.size] = E0t[act]
    phys.advance(L, sub, ts, k, nst, h=H, T1=t1, T2=t2, E0=e0)
    S[:, act] = sub[:, :act.size]; TS[act] = ts[:act.size]; T1[act] = t1[:act.size]; T2[act] = t2[:act.size]
    return act.size

def classes(T1, T2, TS):
    r = phys.growth_ratio(T1, T2, TS); c = np.zeros(TS.size, np.int8); p = TS >= 0
    c[p] = 4; c[p & (r <= phys.CHAOS_R)] = 1; c[p & (r >= phys.SHEAR_R)] = 2; c[p & (r > phys.CHAOS_R) & (r < phys.SHEAR_R)] = 3
    return c, r

if a.test:
    TEST_STEP = min(a.test_step, a.stop); rng = np.random.default_rng(9); win = (CP['TS'] >= 0) & (CP['TS'] <= TEST_STEP)
    pick = np.unique(np.concatenate([rng.choice(np.flatnonzero(win), min(a.test // 2, int(win.sum())), replace=False), rng.choice(win.size, a.test - a.test // 2, replace=False)]))
    while pick.size < a.test: pick = np.unique(np.concatenate([pick, rng.choice(win.size, a.test - pick.size, replace=False)]))
    n = pick.size; S = phys.start_state(G['p1'][pick], G['p2'][pick]); TS, T1, T2 = (np.full(n, -1, np.int64) for _ in range(3)); k = 0
    while k < TEST_STEP:
        nst = min(CHUNK, TEST_STEP - k); advance(S, TS, T1, T2, CP['E0'][pick], CP['E0t'][pick], k, nst); k += nst
    clip = lambda x: np.where((x >= 0) & (x <= TEST_STEP), x, -1)
    cts, ct1, ct2 = clip(CP['TS'][pick]), clip(CP['T1'][pick]), clip(CP['T2'][pick]); cg, _ = classes(T1, T2, TS); cc, _ = classes(ct1, ct2, cts)
    both = (TS >= 0) & (cts >= 0); d = np.abs(TS - cts)[both] * H
    TOL = dict(same_step=0.95, within_1s=0.99, same_class=0.98, same_verdict=0.99)
    rep = dict(points=int(n), test_step=TEST_STEP, test_s=TEST_STEP * H, parted_cpu=int((cts >= 0).sum()), parted_now=int((TS >= 0).sum()),
               same_step=float((TS == cts).mean()), within_1s=float(((TS == cts) | (both & (np.abs(TS - cts) * H <= 1.0))).mean()),
               same_class=float((cg == cc).mean()), same_verdict=float(((TS >= 0) == (cts >= 0)).mean()), same_T1=float((T1 == ct1).mean()),
               same_T2=float((T2 == ct2).mean()), max_abs_diff_s=float(d.max()) if d.size else 0.0, wall_s=time.time() - T0, tolerance=TOL,
               machine=os.popen("lscpu | grep -m1 'Model name'").read().strip())
    diff = np.flatnonzero((TS != cts) | (cg != cc))
    rep['differing'] = [dict(sel=int(G['sel'][pick[i]]), X=float(G['X'][pick[i]]), Y=float(G['Y'][pick[i]]), ts_cpu=int(cts[i]), ts_now=int(TS[i]),
                             cls_cpu=int(cc[i]), cls_now=int(cg[i])) for i in diff]
    rep['passed'] = all(rep[x] >= v for x, v in TOL.items())
    json.dump(rep, open(f'{a.out}/test.json', 'w'), indent=1); print(json.dumps({x: v for x, v in rep.items() if x != 'differing'}), flush=True)
    raise SystemExit(0 if rep['passed'] else 4)

LT = fill.lattice(); new = np.flatnonzero(~LT['old'])[a.shard::a.of]; idx = LT['idx'][new]; n = new.size
S = phys.start_state(LT['p1'][new], LT['p2'][new]); E0 = phys.energy(*S[:4]); E0t = phys.energy(*S[4:])
TS, T1, T2 = (np.full(n, -1, np.int64) for _ in range(3)); dEmax = np.zeros(n, np.float32); k = 0; rates = []
print(f'shard {a.shard}/{a.of}: {n} points to step {a.stop} ({a.stop * H:.0f} s); {os.popen("lscpu | grep -m1 Model.name").read().strip()}', flush=True)
while k < a.stop:
    t = time.time(); nst = min(CHUNK, a.stop - k); nact = advance(S, TS, T1, T2, E0, E0t, k, nst); k += nst
    if k % MARK and k != a.stop: continue
    rest = fill.rest_fix(S, LT['p1'][new], LT['p2'][new])
    act = TS < 0; E = phys.energy(*S[:4]); Et = phys.energy(*S[4:]); rel = np.maximum(np.abs(E - E0), np.abs(Et - E0t)) / np.maximum(np.where(rest, E0t, E0), 1e-12)
    dEmax = np.maximum(dEmax, np.where(act, rel, 0).astype(np.float32)); rates.append([k, nact, time.time() - T0])
    print(f't = {k * H:7.1f} s: together {act.sum()}/{n}; max rel. energy error {rel[act & ~rest].max() if (act & ~rest).any() else 0:.2e}; wall {time.time() - T0:.0f} s', flush=True)
    if k % UPLOAD == 0 or k == a.stop:
        np.savez(f'{a.out}/shard-{a.shard:03d}-k{k:010d}.npz', idx=idx, k=np.int64(k), S=S, TS=TS, T1=T1, T2=T2, E0=E0, E0t=E0t, dEmax=dEmax)
    chk = act & ~rest                  # the resting centre is left out: its twin holds 7e-8 J, so float64 rounding alone (1e-15 J) reads as 1.6e-8
    if chk.any() and rel[chk].max() > E_TOL: raise SystemExit(f'STOP: energy error {rel[chk].max():.2e} above {E_TOL:g}')
json.dump(dict(shard=a.shard, of=a.of, points=int(n), stop=a.stop, wall_s=time.time() - T0, marks=rates), open(f'{a.out}/shard-{a.shard:03d}.json', 'w'))
