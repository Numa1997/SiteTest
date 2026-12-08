# Fig. 13, endless eye watch: the engine. Watches every kick of a straightened grid with its twin, without end, and keeps the full state.
#   python3 engine.py RUN_DIR [--N 512] [--Kmax 600] [--stop-s T]        (starts or resumes; RUN_DIR holds everything of the run)
# State of one kick = pendulum (q1, q2, p1, p2) + twin (q1, q2, p1, p2), 8 float64; plus its parting step (-1 = still together).
# Saved every MARK_S of pendulum time as a NEW file ckpt/k<step>.npz (written to a temporary name, flushed, renamed, made read-only), with its
# SHA-256 in ckpt/k<step>.sha256. A resume loads the newest checkpoint whose SHA-256 matches and refuses any other; no file is ever rewritten.
# Every UPLOAD_S of pendulum time the newest checkpoint, the pictures and the status go to R2 (store.py, new keys, never overwritten).
# Records per kick at every mark: log10 of the twin gap (so a late parting can be told: linear growth = regular drift, exponential = chaos)
# and the relative energy error of pendulum and twin. A sample of LYAP_N kicks also runs with a twin renormalised to 1e-8 every second,
# giving a running Lyapunov exponent. The 2000 s check: every kick that is also a kick of the stored run eyetime1 must part at the stored
# step (or both never); the run stops if it does not.
import argparse, json, math, os, sys, time, glob, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys

ap = argparse.ArgumentParser()
ap.add_argument('run'); ap.add_argument('--N', type=int, default=512); ap.add_argument('--Kmax', type=float, default=600.0)
ap.add_argument('--stored', default=os.environ.get('EYELIVE_STORED', '/home/claude/work/eyelive/in'))
ap.add_argument('--stop-s', type=float, default=float('inf')); ap.add_argument('--no-upload', action='store_true')
ap.add_argument('--keep-parted-check', type=int, default=3000)
a = ap.parse_args()
RUN = a.run; os.makedirs(f'{RUN}/ckpt', exist_ok=True); os.makedirs(f'{RUN}/pics', exist_ok=True)
H = phys.H
CHUNK = 60000                    # steps per kernel call = 50 s
MARK = 120000                    # steps per checkpoint, gap record and picture = 100 s
UPLOAD = 600000                  # steps per R2 upload = 500 s
LYAP_N, LYAP_D0, LYAP_EVERY = 1024, 1e-8, 1200
CHECK_STEP = 2400000             # 2000 s: end of the stored run eyetime1
E_TOL = 1e-8                     # relative energy error at which the run stops

def log(msg):
    line = time.strftime('%Y-%m-%d %H:%M:%S %Z') + ' | ' + msg
    print(line, flush=True)
    with open(f'{RUN}/run.log', 'a') as f: f.write(line + '\n')

def save_readonly(path, **arrays):
    tmp = path + '.part'
    with open(tmp, 'wb') as f:
        np.savez(f, **arrays); f.flush(); os.fsync(f.fileno())
    os.rename(tmp, path); os.chmod(path, 0o444)
    s = phys.sha256(path)
    with open(path[:-4] + '.sha256', 'w') as f: f.write(s + '\n')
    os.chmod(path[:-4] + '.sha256', 0o444)
    return s

# ------------------------------------------------------------------ setup (once; itself a read-only checkpoint of the run's definition)
SETUP = f'{RUN}/setup.npz'
if not os.path.exists(SETUP):
    sel, X, Y, p1, p2 = phys.grid(a.N, a.Kmax)
    stored = np.full(sel.size, -3, np.int64)                      # -3: no stored kick at this point (eye window)
    if a.N == 512 and a.Kmax == 600.0:
        wi = np.load(f'{a.stored}/eyetime1__ET_wide_index.npy'); wt = np.load(f'{a.stored}/eyetime1__ET_wide_tsteps.npy')
        fine = np.full(1536 * 1536, -3, np.int64); fine[wi] = wt
        i, j = sel // a.N, sel % a.N; stored = fine[(3 * i + 1) * 1536 + 3 * j + 1]
    rng = np.random.default_rng(13)
    parted = np.flatnonzero(stored >= 0); keep = rng.choice(parted, min(a.keep_parted_check, parted.size), replace=False)
    run = np.ones(sel.size, bool); run[parted] = False; run[keep] = True   # known-parted kicks are final; a sample is re-run as a check
    lyap = np.sort(rng.choice(sel.size, LYAP_N, replace=False))
    save_readonly(SETUP, sel=sel, X=X, Y=Y, p1=p1, p2=p2, stored=stored, run=run, lyap=lyap, N=a.N, Kmax=a.Kmax, h=H,
                  twin=phys.TWIN, thr=phys.THR, consts=np.array([phys.A, phys.B, phys.C, phys.U1, phys.U2]))
    log(f'setup: {sel.size} kicks on {a.N}^2 to {a.Kmax:g} J; {run.sum()} to watch, {(~run).sum()} known parted (stored), '
        f'{(stored >= -1).sum()} are stored eyetime1 kicks, {LYAP_N} Lyapunov kicks')
assert open(SETUP[:-4] + '.sha256').read().strip() == phys.sha256(SETUP), 'setup.npz has changed: refusing to run'
G = dict(np.load(SETUP)); n = G['sel'].size

# ------------------------------------------------------------------ resume from the newest valid checkpoint, or start at the kick
def checkpoints():
    return sorted(glob.glob(f'{RUN}/ckpt/k*.npz'), key=lambda p: int(os.path.basename(p)[1:-4]))
state = None
for p in reversed(checkpoints()):
    if os.path.exists(p[:-4] + '.sha256') and open(p[:-4] + '.sha256').read().strip() == phys.sha256(p):
        state = dict(np.load(p)); log(f'resume from {os.path.basename(p)} (SHA-256 checked)'); break
    log(f'{os.path.basename(p)}: SHA-256 does not match, ignored')
if state is None:
    S = phys.start_state(G['p1'], G['p2']); TS = np.where(G['run'], -1, G['stored']).astype(np.int64)
    LS = phys.start_state(G['p1'][G['lyap']], G['p2'][G['lyap']]); LS[4] = LYAP_D0         # Lyapunov twins: 1e-8 rad ahead in q1
    state = dict(k=np.int64(0), S=S, TS=TS, E0=phys.energy(*S[:4]), E0t=phys.energy(*S[4:]), lyS=LS, lysum=np.zeros(LYAP_N),
                 gap=np.full(n, math.log10(phys.TWIN), np.float32), dEmax=np.zeros(n, np.float32))
    log('start at the kick (step 0)')
k = int(state['k']); S = np.ascontiguousarray(state['S']); TS = state['TS'].copy(); LS = np.ascontiguousarray(state['lyS']); lysum = state['lysum'].copy()
E0, E0t, dEmax = state['E0'], state['E0t'], state['dEmax'].copy()
L = phys.kernel('fast')

def gaps(S):
    return np.sqrt(((S[:4] - S[4:]) ** 2).sum(0))

def step_active(nsteps):
    """Advance every kick still together by nsteps (compacted, padded to whole lanes)."""
    act = np.flatnonzero(TS < 0)
    if act.size:
        m = -(-act.size // phys.LANE) * phys.LANE
        sub = np.zeros((8, m)); sub[:, :act.size] = S[:, act]; ts = np.full(m, 0, np.int64); ts[:act.size] = -1   # padding counts as parted
        phys.advance(L, sub, ts, k, nsteps); S[:, act] = sub[:, :act.size]; TS[act] = ts[:act.size]
    # Lyapunov sample: never stops; twin pulled back to 1e-8 along the gap every LYAP_EVERY steps
    for _ in range(nsteps // LYAP_EVERY):
        t = np.full(LYAP_N, -1, np.int64); phys.advance(L, LS, t, 0, LYAP_EVERY, thr=1e150)
        d = LS[4:] - LS[:4]; r = np.sqrt((d ** 2).sum(0)); lysum[:] += np.log(r / LYAP_D0); LS[4:] = LS[:4] + d * (LYAP_D0 / r)

def picture(k):
    import picture as P
    t = np.where(TS >= 0, TS * H, np.nan)
    path = f'{RUN}/pics/t{round(k * H):07d}.png'
    P.render(path, G, t, k * H, step_now=k); return path

if np.isfinite(a.stop_s): log(f'will stop at {a.stop_s:g} s')
T0 = time.time(); k_start = k
while k * H < a.stop_s - 1e-9:
    t_chunk = time.time(); step_active(CHUNK); k += CHUNK
    if k % MARK: continue
    # ---- a mark: energy, gaps, checkpoint, picture
    act = TS < 0
    E = phys.energy(*S[:4]); Et = phys.energy(*S[4:])
    rel = np.maximum(np.abs(E - E0), np.abs(Et - E0t)) / np.maximum(E0, 1e-12)
    dEmax = np.maximum(dEmax, np.where(act, rel, 0).astype(np.float32))
    gap = np.where(act, np.log10(np.maximum(gaps(S), 1e-300)), np.log10(phys.THR)).astype(np.float32)
    lam = lysum / (k * H)
    s = save_readonly(f'{RUN}/ckpt/k{k:010d}.npz', k=np.int64(k), S=S, TS=TS, E0=E0, E0t=E0t, lyS=LS, lysum=lysum, gap=gap, dEmax=dEmax, lam=lam)
    rate = (k - k_start) / max(time.time() - T0, 1e-9) * H
    log(f't = {k * H:8.1f} s: still together {act.sum()}/{n}; max rel. energy error {rel[act].max() if act.any() else 0:.2e}; '
        f'Lyapunov sample median {np.median(lam):.3f}/s; {rate:.3f} s of pendulum time per s; ckpt sha {s[:12]}')
    try: picture(k)
    except Exception as ex: log(f'picture failed: {ex!r}')
    if act.any() and rel[act].max() > E_TOL:
        log(f'STOP: energy error {rel[act].max():.2e} above {E_TOL:g}'); break
    if k == CHECK_STEP and (G['stored'] >= -1).any():
        st = G['stored']; m = (st >= -1) & G['run']; same = (TS[m] == st[m]); dif = np.abs(TS[m] - st[m])[(TS[m] >= 0) & (st[m] >= 0)]
        rep = dict(kicks=int(m.sum()), identical=float(same.mean()), parted_stored=int((st[m] >= 0).sum()), parted_now=int((TS[m] >= 0).sum()),
                   max_step_diff=int(dif.max()) if dif.size else 0, median_step_diff=float(np.median(dif)) if dif.size else 0.0,
                   only_stored_parted=int(((st[m] >= 0) & (TS[m] < 0)).sum()), only_now_parted=int(((st[m] < 0) & (TS[m] >= 0)).sum()))
        json.dump(rep, open(f'{RUN}/check2000.json', 'w'), indent=1); log(f'2000 s check against eyetime1: {json.dumps(rep)}')
        if rep['identical'] < 0.999: log('STOP: the 2000 s check failed'); break
    if not a.no_upload and k % UPLOAD == 0:
        subprocess.Popen([sys.executable, os.path.join(phys.HERE, 'store.py'), RUN, str(k)], stdout=open(f'{RUN}/store.log', 'a'), stderr=subprocess.STDOUT)
log(f'engine stopped at t = {k * H:.1f} s')
