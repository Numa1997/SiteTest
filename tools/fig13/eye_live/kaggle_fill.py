# Fig. 13, eye watch: the 1024 fill on a Kaggle GPU (Numa, 9 Dec 2026: "Only the points that were not made"; the output must slot exactly
# into the 512 data; nothing is computed before the CPU run has landed, and the fill ends at the pendulum time that run reached).
# A Kaggle script kernel, built by fill_launch.py, which fills in the @@...@@ fields. It
#   1. refuses any card that is slow in 64-bit arithmetic: it runs only on P100, V100, A100 or H100 (compute capability 6.0, 7.0, 8.0,
#      9.0); a T4, L4 or other card stops the job before any work;
#   2. clones this repository at a pinned commit (tools/fig13/eye_live only) and downloads from R2 the 512 run's setup and its last
#      checkpoint (the step STOP_STEP), each checked against its SHA-256;
#   3. checks that the 512 run's points are the even (row, column) points of the shared 1024 lattice, bit for bit (fill.py);
#   4. test: integrates TEST_N points the 512 run already has, from the start, on the GPU, to TEST_STEP, and compares parting steps,
#      the gap marks T1, T2 and the classes with the stored CPU results; stops if they do not agree within the tolerance below;
#   5. integrates every new point of the lattice (odd row or odd column, 617,579 points) to STOP_STEP, the same integrator as the 512 run
#      (fill.py = dp_kernel.c), retiring parted points; a checkpoint every 100 s of pendulum time with the engine's fields;
#   6. merges the 512 run's checkpoint and the fill's last one into one 1024 eye (fill_merge.py; also run dry on the landed CPU files
#      before anything is computed) and writes land.json (transit.py kaggle stores the files in R2 under .../eye-live/v1/fill1024/).
# Rehearsal on a processor: EYE_SIM=1 (numba njit instead of CUDA), EYE_BASE, EYE_LOCAL_R2, EYE_TEST_N, EYE_TEST_STEP, EYE_STOP_STEP, EYE_SUBSET.
import glob, hashlib, json, math, os, shutil, subprocess, sys, time, urllib.request
COMMIT = '@@COMMIT@@'; CPU_CKPT = '@@CPU_CKPT@@'; CPU_CKPT_SHA = '@@CPU_CKPT_SHA@@'; SETUP_SHA = '@@SETUP_SHA@@'; TAG = '@@TAG@@'
CARDS = '@@CARDS@@'                                                   # 'strong64': P100/V100/A100/H100 only; 'any': any CUDA card (T4 too: exact float64, slower)
RESUME = '@@RESUME@@'; RESUME_SHA = '@@RESUME_SHA@@'                 # '' = start at the kick; else a landed fill checkpoint to go on from
STOP_STEP = int(os.environ.get('EYE_STOP_STEP', int(CPU_CKPT[1:-4]) if CPU_CKPT[1:-4].isdigit() else 0))
SIM = os.environ.get('EYE_SIM') == '1'
TEST_N = int(os.environ.get('EYE_TEST_N', 500)); TEST_STEP = int(os.environ.get('EYE_TEST_STEP', min(STOP_STEP, 4800000)))   # 2000 s
SUBSET = int(os.environ.get('EYE_SUBSET', 0))                        # rehearsal only: fill this many new points
WALL_LIMIT_S = float(os.environ.get('EYE_WALL_S', 11.0 * 3600))     # Kaggle sessions end at 12 h; stop after the first checkpoint past 11 h
BASE = os.environ.get('EYE_BASE', '/kaggle'); WORK = f'{BASE}/working'; RUN = f'{WORK}/fill'; CODE = f'{BASE}/tmp/SiteTest'
LOCAL = os.environ.get('EYE_LOCAL_R2'); SITE = 'https://phyeinusul.com/r2/'; PFX = 'data/fig13/fractal-time/eye-live/v1/'
CHUNK, MARK, UPLOAD = (int(x) for x in os.environ.get('EYE_STEPS', '120000,240000,1200000').split(','))   # EYE_STEPS: rehearsal only          # steps: 50 s per GPU call, a checkpoint every 100 s, kept for R2 every 500 s (as the engine)
E_TOL = 1e-8
# Agreement of the test with the stored CPU run. The two machines round the last bit differently (CUDA's sin and cos against glibc's),
# so a point whose twin gap creeps up to a mark very slowly can cross it a few steps apart; chaos cannot amplify a difference of 1e-16
# into a different parting before the gap itself has grown (both grow at the same rate). Required: the same parting step for at least
# 95 % of the test points, within 1 s for at least 99 %, the same class for at least 98 %, and the same verdict parted / not parted by
# TEST_STEP for at least 99 %.
TOL = dict(same_step=0.95, within_1s=0.99, same_class=0.98, same_verdict=0.99)
T0 = time.time(); os.makedirs(f'{RUN}/ckpt', exist_ok=True); os.makedirs(f'{BASE}/tmp', exist_ok=True)
def log(m):
    line = time.strftime('%Y-%m-%d %H:%M:%S UTC ') + m; print(line, flush=True)
    open(f'{RUN}/run.log', 'a').write(line + '\n')
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def fetch(key, dst, want):
    if LOCAL: shutil.copyfile(os.path.join(LOCAL, key.replace('/', '__')), dst)
    else:
        req = urllib.request.Request(SITE + key, headers={'User-Agent': 'phyein-usul-kaggle'})
        for i in range(4):
            try:
                with urllib.request.urlopen(req, timeout=300) as r, open(dst, 'wb') as f: shutil.copyfileobj(r, f); break
            except Exception as ex: log(f'fetch {key}: {ex!r}'); time.sleep(10 * (i + 1))
    got = sha(dst); assert got == want, f'{key}: SHA-256 {got} is not {want}'; log(f'fetched {key} ({os.path.getsize(dst)} bytes, SHA-256 checked)')
def save_readonly(path, **arrays):
    tmp = path + '.part'
    with open(tmp, 'wb') as f: np.savez(f, **arrays); f.flush(); os.fsync(f.fileno())
    os.rename(tmp, path); os.chmod(path, 0o444); s = sha(path); open(path[:-4] + '.sha256', 'w').write(s + '\n'); return s

# ---- 1. the card
STRONG64 = {(6, 0): 'P100', (7, 0): 'V100', (8, 0): 'A100', (9, 0): 'H100'}
if SIM: card = dict(name='processor rehearsal (numba njit)', cc=None, strong64=True)
else:
    from numba import cuda
    if os.environ.get('NUMBA_ENABLE_CUDASIM') == '1': card = dict(name='numba CUDA simulator (rehearsal)', cc=None, count=1, strong64=False)
    else:
        d = cuda.get_current_device(); cc = tuple(d.compute_capability); nm = d.name.decode() if isinstance(d.name, bytes) else str(d.name)
        card = dict(name=nm, cc=list(cc), count=len(cuda.gpus), strong64=cc in STRONG64)
log(f'card: {json.dumps(card)}')
json.dump(card, open(f'{WORK}/card.json', 'w'))
if not card['strong64'] and CARDS != 'any': log('STOP: this card is slow in 64-bit arithmetic (needs P100, V100, A100 or H100); nothing computed'); raise SystemExit(3)
# ---- 2. code and inputs
if not os.path.exists(f'{CODE}/.git'):
    subprocess.run(['git', 'clone', '-q', '--filter=blob:none', '--no-checkout', 'https://github.com/Numa1997/SiteTest.git', CODE], check=True)
    subprocess.run(['git', 'sparse-checkout', 'set', '--no-cone', '/tools/fig13/eye_live/'], cwd=CODE, check=True)
    subprocess.run(['git', 'checkout', '-q', COMMIT], cwd=CODE, check=True)
sys.path.insert(0, f'{CODE}/tools/fig13/eye_live'); os.environ.setdefault('EYELIVE_BUILD', f'{BASE}/tmp')
import numpy as np, phys, fill
log(f'code at {COMMIT}')
fetch(PFX + 'setup/setup.npz', f'{BASE}/tmp/setup512.npz', SETUP_SHA)
fetch(PFX + 'state/' + CPU_CKPT, f'{BASE}/tmp/cpu-{CPU_CKPT}', CPU_CKPT_SHA)
G = dict(np.load(f'{BASE}/tmp/setup512.npz')); CP = dict(np.load(f'{BASE}/tmp/cpu-{CPU_CKPT}'))
assert int(CP['k']) == STOP_STEP or os.environ.get('EYE_STOP_STEP'), 'the CPU checkpoint is not at STOP_STEP'
H = phys.HRUN; THR2, A2, B2 = phys.THR ** 2, phys.THR_A ** 2, phys.THR_B ** 2
assert float(G['h']) == H and float(G['thr']) == phys.THR and float(G['twin']) == phys.TWIN and np.array_equal(G['consts'], [phys.A, phys.B, phys.C, phys.U1, phys.U2])
# ---- 3. the lattice, and the old points on it
LT = fill.lattice(); old = LT['old']; m512 = fill.old_to_512(LT['row'][old], LT['col'][old]); pos = np.searchsorted(G['sel'], m512)
lat_ok = bool(np.array_equal(np.sort(m512), G['sel']) and all(np.array_equal(G[k][pos], LT[k][old]) for k in ('X', 'Y', 'p1', 'p2')))
log(f"lattice 1024: {LT['idx'].size} disc points, {old.sum()} of them the 512 run's (bit for bit: {lat_ok}), {(~old).sum()} new")
if not lat_ok: raise SystemExit('the 512 points are not the even lattice points: stop')
# the merge, dry, on the landed CPU files (a stand-in fill of unmoved points): it must pass before anything is computed
MG = f'{CODE}/tools/fig13/eye_live/fill_merge.py'
r = subprocess.run([sys.executable, MG, f'{BASE}/tmp/setup512.npz', f'{BASE}/tmp/cpu-{CPU_CKPT}', '--dry', f'{BASE}/tmp/dry1024.npz'], capture_output=True, text=True)
log('dry merge on the landed CPU files: ' + (r.stdout + r.stderr).strip()[-600:])
if r.returncode: raise SystemExit('the dry merge failed: stop before computing')
os.remove(f'{BASE}/tmp/dry1024.npz')
new = np.flatnonzero(~old)
if SUBSET: new = new[np.random.default_rng(3).choice(new.size, SUBSET, replace=False)]; new.sort()
FS = f'{RUN}/setup-fill1024.npz'
if not os.path.exists(FS):
    save_readonly(FS, idx=LT['idx'][new], row=LT['row'][new], col=LT['col'][new], X=LT['X'][new], Y=LT['Y'][new], p1=LT['p1'][new], p2=LT['p2'][new],
                  N=np.int64(fill.N2), Kmax=np.float64(600.0), h=np.float64(H), twin=np.float64(phys.TWIN), thr=np.float64(phys.THR),
                  consts=np.array([phys.A, phys.B, phys.C, phys.U1, phys.U2]), stop_step=np.int64(STOP_STEP))
# ---- the machine: the same advance on GPU or processor
if SIM:
    _adv = fill.cpu_advance(); dev = lambda x: np.ascontiguousarray(x); host = lambda x: x.copy()
    def advance(S, TS, T1, T2, E0, E0t, act, k0, n): _adv(S, TS, T1, T2, E0, E0t, act, k0, n, H, THR2, A2, B2)
else:
    _adv = fill.gpu_advance(); dev = lambda x: cuda.to_device(np.ascontiguousarray(x)); host = lambda x: x.copy_to_host()
    def advance(S, TS, T1, T2, E0, E0t, act, k0, n): _adv(S, TS, T1, T2, E0, E0t, act, k0, n, H, THR2, A2, B2)
def classes(T1, T2, TS):
    r = phys.growth_ratio(T1, T2, TS); c = np.zeros(TS.size, np.int8); p = TS >= 0
    c[p] = 4; c[p & (r <= phys.CHAOS_R)] = 1; c[p & (r >= phys.SHEAR_R)] = 2; c[p & (r > phys.CHAOS_R) & (r < phys.SHEAR_R)] = 3
    return c, r
import contextlib, threading
NG = int(os.environ.get('EYE_SIM_NG', 1)) if SIM else len(cuda.gpus)          # every card of the machine; the points are shared out between them
ctx = (lambda g: contextlib.nullcontext()) if SIM else (lambda g: cuda.gpus[g])
def run(S, TS, T1, T2, E0, E0t, k0, k1, mark=None):
    """Advance from k0 to k1 in CHUNK pieces, only points still together; mark(k, S, TS, T1, T2) after every piece ending on a MARK.
    The points are split into NG interleaved groups, one per card; the cards step in lockstep, one CHUNK at a time."""
    parts = [np.arange(g, TS.size, NG) for g in range(NG)]; D = []; k = k0; ts = TS.copy()
    for g, ix in enumerate(parts):
        with ctx(g): D.append([dev(x[..., ix]) for x in (S, TS, T1, T2, E0, E0t)])
    def gather(j):
        out = np.empty((8, TS.size)) if j == 0 else np.empty(TS.size, TS.dtype)
        for g, ix in enumerate(parts):
            with ctx(g): out[..., ix] = host(D[g][j])
        return out
    while k < k1:
        nst = min(CHUNK, k1 - k); nact = [0] * NG; err = []
        def work(g):
            try:
                with ctx(g):
                    a = np.flatnonzero(ts[parts[g]] < 0).astype(np.int64); nact[g] = a.size
                    if a.size: advance(*D[g], dev(a), k, nst)
            except Exception as ex: err.append(repr(ex))
        th = [threading.Thread(target=work, args=(g,)) for g in range(NG)]
        for x in th: x.start()
        for x in th: x.join()
        if err: raise RuntimeError(err[0])
        k += nst; ts = gather(1)
        if mark and k % MARK == 0:
            if mark(k, gather(0), ts, gather(2), gather(3), sum(nact), nst): break
    return k, gather(0), ts, gather(2), gather(3)
# ---- 4. the test: TEST_N old points from the start to TEST_STEP, against the stored CPU results
rng = np.random.default_rng(9); win = (CP['TS'] >= 0) & (CP['TS'] <= TEST_STEP)
pick = np.unique(np.concatenate([rng.choice(np.flatnonzero(win), min(TEST_N // 2, int(win.sum())), replace=False), rng.choice(win.size, TEST_N - TEST_N // 2, replace=False)]))
while pick.size < TEST_N: pick = np.unique(np.concatenate([pick, rng.choice(win.size, TEST_N - pick.size, replace=False)]))
S0 = phys.start_state(G['p1'][pick], G['p2'][pick]); n0 = pick.size; neg = lambda: np.full(n0, -1, np.int64)
t = time.time(); _, _, ts, t1, t2 = run(S0, neg(), neg(), neg(), CP['E0'][pick], CP['E0t'][pick], 0, TEST_STEP); test_s = time.time() - t
clip = lambda x: np.where((x >= 0) & (x <= TEST_STEP), x, -1)
cts, ct1, ct2 = clip(CP['TS'][pick]), clip(CP['T1'][pick]), clip(CP['T2'][pick])
cg, _ = classes(t1, t2, ts); cc_, _ = classes(ct1, ct2, cts)
both = (ts >= 0) & (cts >= 0); d = np.abs(ts - cts)[both] * H
rep = dict(points=int(n0), test_step=TEST_STEP, test_s=TEST_STEP * H, parted_cpu=int((cts >= 0).sum()), parted_gpu=int((ts >= 0).sum()),
           same_step=float((ts == cts).mean()), within_1s=float(((ts == cts) | (both & (np.abs(ts - cts) * H <= 1.0))).mean()),
           same_class=float((cg == cc_).mean()), same_verdict=float(((ts >= 0) == (cts >= 0)).mean()), same_T1=float((t1 == ct1).mean()), same_T2=float((t2 == ct2).mean()),
           max_abs_diff_s=float(d.max()) if d.size else 0.0, wall_s=test_s, tolerance=TOL, card=card)
diff = np.flatnonzero((ts != cts) | (cg != cc_))
rep['differing'] = [dict(sel=int(G['sel'][pick[i]]), X=float(G['X'][pick[i]]), Y=float(G['Y'][pick[i]]), K=float(G['X'][pick[i]] ** 2 + G['Y'][pick[i]] ** 2),
                         ts_cpu=int(cts[i]), ts_gpu=int(ts[i]), cls_cpu=int(cc_[i]), cls_gpu=int(cg[i])) for i in diff]
rep['passed'] = all(rep[k] >= v for k, v in TOL.items())
json.dump(rep, open(f'{RUN}/test-{TAG}.json', 'w'), indent=1)
log(f"test: {json.dumps({k: v for k, v in rep.items() if k not in ('differing', 'card')})}")
if not rep['passed']: log('STOP: the GPU does not agree with the stored CPU run; nothing filled')
# ---- 5. the fill
state = None
if rep['passed'] and RESUME:
    p = f'{RUN}/ckpt/{RESUME}'; fetch(PFX + 'fill1024/state/' + RESUME, p, RESUME_SHA); state = dict(np.load(p)); assert np.array_equal(state['idx'], LT['idx'][new])
    log(f'resume from {RESUME}')
F = dict(np.load(FS)); n = new.size; tm = dict(rate=[])
if rep['passed']:
    if state is None:
        S = phys.start_state(F['p1'], F['p2']); E0 = phys.energy(*S[:4]); E0t = phys.energy(*S[4:])
        state = dict(k=np.int64(0), S=S, TS=np.full(n, -1, np.int64), T1=np.full(n, -1, np.int64), T2=np.full(n, -1, np.int64), E0=E0, E0t=E0t,
                     dEmax=np.zeros(n, np.float32))
    k0 = int(state['k']); E0, E0t, dEmax = state['E0'], state['E0t'], state['dEmax'].copy(); tw = [time.time()]
    log(f'fill on {NG} card(s): {n} points from step {k0} ({k0 * H:.1f} s) to {STOP_STEP} ({STOP_STEP * H:.1f} s)')
    def mark(k, S, TS, T1, T2, nact, nst):
        global dEmax
        rest = fill.rest_fix(S, F['p1'], F['p2'])        # the lattice centre starts at rest (fill.rest_fix)
        act = TS < 0; E = phys.energy(*S[:4]); Et = phys.energy(*S[4:]); rel = np.maximum(np.abs(E - E0), np.abs(Et - E0t)) / np.maximum(np.where(rest, E0t, E0), 1e-12)
        dEmax = np.maximum(dEmax, np.where(act, rel, 0).astype(np.float32))
        gap = np.where(act, np.log10(np.maximum(np.sqrt(((S[:4] - S[4:]) ** 2).sum(0)), 1e-300)), np.log10(phys.THR)).astype(np.float32)
        cls, ratio = classes(T1, T2, TS); e = np.zeros(0)
        s = save_readonly(f'{RUN}/ckpt/fill-k{k:010d}.npz', k=np.int64(k), idx=F['idx'], S=S, TS=TS, T1=T1, T2=T2, cls=cls, ratio=ratio.astype(np.float32),
                          E0=E0, E0t=E0t, lyS=np.zeros((8, 0)), lysum=e, gap=gap, dEmax=dEmax, lam=e)
        pk = k - MARK                       # keep only the checkpoints that go to R2 (every 500 s) and the newest one
        if pk > 0 and pk % UPLOAD and os.path.exists(f'{RUN}/ckpt/fill-k{pk:010d}.npz'):
            for ext in ('.npz', '.sha256'): os.chmod(f'{RUN}/ckpt/fill-k{pk:010d}{ext}', 0o644); os.remove(f'{RUN}/ckpt/fill-k{pk:010d}{ext}')
        now = time.time(); r = MARK * H / (now - tw[-1]); tw.append(now); tm['rate'].append([k, r, int(nact)])
        log(f't = {k * H:8.1f} s: still together {act.sum()}/{n}; max rel. energy error {rel[act & ~rest].max() if (act & ~rest).any() else 0:.2e}; '
            f'parted: chaos {(cls == 1).sum()}, shear {(cls == 2).sum()}, between {(cls == 3).sum()}, unmeasured {(cls == 4).sum()}; '
            f'{r:.3f} s of pendulum time per s; ckpt sha {s[:12]}')
        chk = act & ~rest                  # the resting centre is left out: its twin holds 7e-8 J, so float64 rounding alone (1e-15 J) reads as 1.6e-8
        if chk.any() and rel[chk].max() > E_TOL: log(f'STOP: energy error {rel[chk].max():.2e} above {E_TOL:g}'); return True
        if now - T0 > WALL_LIMIT_S: log('wall clock near the session limit: stopped after this checkpoint'); return True
        return False
    kend, *_ = run(np.ascontiguousarray(state['S']), state['TS'].copy(), state['T1'].copy(), state['T2'].copy(), E0, E0t, k0, STOP_STEP, mark)
    log(f'fill stopped at step {kend} ({kend * H:.1f} s)')
# ---- 6. the merge: one 1024 eye at STOP_STEP from the CPU checkpoint and the fill's last checkpoint (copies only, checks first)
merged = None
if rep['passed'] and not SUBSET and os.path.exists(f'{RUN}/ckpt/fill-k{STOP_STEP:010d}.npz'):
    merged = f'{RUN}/eye1024-k{STOP_STEP:010d}.npz'
    r = subprocess.run([sys.executable, MG, f'{BASE}/tmp/setup512.npz', f'{BASE}/tmp/cpu-{CPU_CKPT}', FS, f'{RUN}/ckpt/fill-k{STOP_STEP:010d}.npz', merged,
                        '--test', f'{RUN}/test-{TAG}.json'], capture_output=True, text=True)
    log('merge: ' + (r.stdout + r.stderr).strip()[-1500:])
    if r.returncode: merged = None
# ---- 7. land.json
ks = sorted(int(os.path.basename(p)[6:-4]) for p in glob.glob(f'{RUN}/ckpt/fill-k*.npz'))
files = []
def add(p, rel): files.append(dict(name=os.path.basename(p), rel=rel, sha256=sha(p), size=os.path.getsize(p)))
add(FS, 'fill1024/setup/setup-fill1024.npz' if not SUBSET else f'fill1024/setup/setup-fill1024-subset-{TAG}.npz')
add(f'{RUN}/test-{TAG}.json', f'fill1024/checks/test-{TAG}.json')
for k in ks:
    if k % UPLOAD == 0 or k == ks[-1]: add(f'{RUN}/ckpt/fill-k{k:010d}.npz', f'fill1024/state/k{k:010d}.npz')
if merged: add(merged, f'fill1024/eye1024/{os.path.basename(merged)}'); add(merged[:-4] + '.json', f'fill1024/eye1024/{os.path.basename(merged)[:-4]}.json')
shutil.copyfile(f'{RUN}/run.log', f'{WORK}/fill-{TAG}.log'); add(f'{WORK}/fill-{TAG}.log', f'logs/fill-{TAG}.log')
tm.update(tag=TAG, commit=COMMIT, card=card, points=int(n), test_passed=rep['passed'], cpu_ckpt=CPU_CKPT, stop_step=STOP_STEP,
          to_step=ks[-1] if ks else None, to_s=ks[-1] * H if ks else None, finished=bool(ks and ks[-1] == STOP_STEP), wall_s=time.time() - T0)
json.dump(tm, open(f'{WORK}/fill-timing-{TAG}.json', 'w'), indent=1); add(f'{WORK}/fill-timing-{TAG}.json', f'runs/{TAG}-timing.json')
names = [f['name'] for f in files]; assert len(names) == len(set(names)), 'two files share a name'
json.dump(dict(files=files, timing=tm), open(f'{WORK}/land.json', 'w'), indent=1)
log(f'land.json: {len(files)} files; finished {tm["finished"]}; test passed {rep["passed"]}')
