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
ap.add_argument('--pictures', action='store_true', help='paint a picture at every mark (off until the frozen scale v2 exists)')
a = ap.parse_args()
RUN = a.run; os.makedirs(f'{RUN}/ckpt', exist_ok=True); os.makedirs(f'{RUN}/pics', exist_ok=True)
H = phys.HRUN                    # 0.4167 ms, RK4 with energy projection after every step (phys.py)
CHUNK = 120000                   # steps per kernel call = 50 s
MARK = 240000                    # steps per checkpoint and gap record = 100 s
UPLOAD = 1200000                 # steps per R2 upload = 500 s
LYAP_N, LYAP_D0, LYAP_EVERY = int(os.environ.get("EYELIVE_LYAP_N", 1024)), 1e-8, 2400
CHECK_STEP = 4800000             # 2000 s: end of the stored run eyetime1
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
    run = np.ones(sel.size, bool)          # every kick is watched, the stored-parted ones too: each parting gets its growth law
    lyap = np.sort(rng.choice(sel.size, LYAP_N, replace=False))
    save_readonly(SETUP, sel=sel, X=X, Y=Y, p1=p1, p2=p2, stored=stored, run=run, lyap=lyap, N=a.N, Kmax=a.Kmax, h=H,
                  twin=phys.TWIN, thr=phys.THR, consts=np.array([phys.A, phys.B, phys.C, phys.U1, phys.U2]))
    log(f'setup: {sel.size} kicks on {a.N}^2 to {a.Kmax:g} J; {run.sum()} to watch, {(~run).sum()} known parted (stored), '
        f'{(stored >= -1).sum()} are stored eyetime1 kicks ({(stored >= 0).sum()} parted there), {LYAP_N} Lyapunov kicks')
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
    state = dict(k=np.int64(0), S=S, TS=TS, T1=np.full(n, -1, np.int64), T2=np.full(n, -1, np.int64), E0=phys.energy(*S[:4]), E0t=phys.energy(*S[4:]), lyS=LS, lysum=np.zeros(LYAP_N),
                 gap=np.full(n, math.log10(phys.TWIN), np.float32), dEmax=np.zeros(n, np.float32))
    log('start at the kick (step 0)')
k = int(state['k']); S = np.ascontiguousarray(state['S']); TS = state['TS'].copy(); T1 = state['T1'].copy(); T2 = state['T2'].copy(); LS = np.ascontiguousarray(state['lyS']); lysum = state['lysum'].copy()
_l0 = phys.start_state(G['p1'][G['lyap']], G['p2'][G['lyap']]); _l0[4] = LYAP_D0
LE0 = np.concatenate([phys.energy(*_l0[:4]), phys.energy(*_l0[4:])])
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
        t1 = np.zeros(m, np.int64); t1[:act.size] = T1[act]; t2 = np.zeros(m, np.int64); t2[:act.size] = T2[act]
        e0 = np.zeros(2 * m); e0[:act.size] = E0[act]; e0[m:m + act.size] = E0t[act]
        phys.advance(L, sub, ts, k, nsteps, h=H, T1=t1, T2=t2, E0=e0); S[:, act] = sub[:, :act.size]; TS[act] = ts[:act.size]
        T1[act] = t1[:act.size]; T2[act] = t2[:act.size]
    # Lyapunov sample: never stops; twin pulled back to 1e-8 along the gap every LYAP_EVERY steps
    for _ in range(nsteps // LYAP_EVERY):
        t = np.full(LYAP_N, -1, np.int64); phys.advance(L, LS, t, 0, LYAP_EVERY, h=H, thr=1e150, E0=LE0)
        d = LS[4:] - LS[:4]; r = np.sqrt((d ** 2).sum(0)); lysum[:] += np.log(r / LYAP_D0); LS[4:] = LS[:4] + d * (LYAP_D0 / r)

def classes():
    """0 = still together, 1 = chaos (growth ratio <= 2), 2 = shear (>= 5), 3 = in between, 4 = parted, law not measurable."""
    r = phys.growth_ratio(T1, T2, TS); c = np.zeros(n, np.int8); p = TS >= 0
    c[p] = 4; c[p & (r <= phys.CHAOS_R)] = 1; c[p & (r >= phys.SHEAR_R)] = 2; c[p & (r > phys.CHAOS_R) & (r < phys.SHEAR_R)] = 3
    return c, r

def picture(k):
    import picture as P
    t = np.where(TS >= 0, TS * H, np.nan)
    path = f'{RUN}/pics/t{round(k * H):07d}.png'
    P.render(path, G, t, k * H, step_now=k, cls=classes()[0]); return path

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
    cls, ratio = classes()
    s = save_readonly(f'{RUN}/ckpt/k{k:010d}.npz', k=np.int64(k), S=S, TS=TS, T1=T1, T2=T2, cls=cls, ratio=ratio.astype(np.float32), E0=E0, E0t=E0t, lyS=LS, lysum=lysum, gap=gap, dEmax=dEmax, lam=lam)
    rate = (k - k_start) / max(time.time() - T0, 1e-9) * H
    log(f't = {k * H:8.1f} s: still together {act.sum()}/{n}; max rel. energy error {rel[act].max() if act.any() else 0:.2e}; '
        f'parted: chaos {(cls == 1).sum()}, shear {(cls == 2).sum()}, between {(cls == 3).sum()}, unmeasured {(cls == 4).sum()}; '
        f'Lyapunov sample median {np.median(lam):.3f}/s; {rate:.3f} s of pendulum time per s; ckpt sha {s[:12]}')
    if a.pictures:
        try: picture(k)
        except Exception as ex: log(f'picture failed: {ex!r}')
    if os.path.exists(f'{RUN}/PAUSE'): log('PAUSE file found: paused after this checkpoint (delete RUN/PAUSE and start engine.py again to resume)'); break
    if act.any() and rel[act].max() > E_TOL:
        log(f'STOP: energy error {rel[act].max():.2e} above {E_TOL:g}'); break
    if k == CHECK_STEP and (G['stored'] >= -1).any():
        # audit of the stored run eyetime1 (RK4 at 0.833 ms, no projection) by this run (RK4 at 0.417 ms with energy projection)
        st = G['stored']; m = st >= -1; ts_s = np.where(st[m] >= 0, st[m] * phys.H, np.nan); tn = np.where(TS[m] >= 0, TS[m] * H, np.nan)
        both = np.isfinite(ts_s) & np.isfinite(tn); d = np.abs(ts_s - tn)[both]; early = both & (ts_s < 100)
        rep = dict(kicks=int(m.sum()), parted_stored=int(np.isfinite(ts_s).sum()), parted_now=int(np.isfinite(tn).sum()), parted_both=int(both.sum()),
                   only_stored=int((np.isfinite(ts_s) & ~np.isfinite(tn)).sum()), only_now=int((~np.isfinite(ts_s) & np.isfinite(tn)).sum()),
                   within_1s=float((d <= 1).mean()) if d.size else 1.0, within_1s_before_100s=float((np.abs(ts_s - tn)[early] <= 1).mean()) if early.any() else 1.0,
                   median_abs_diff_s=float(np.median(d)) if d.size else 0.0, K_of_disagreeing=np.percentile((G['X'] ** 2 + G['Y'] ** 2)[m][both][d > 1], [10, 50, 90]).tolist() if (d > 1).any() else [])
        json.dump(rep, open(f'{RUN}/check2000.json', 'w'), indent=1); log(f'2000 s audit of eyetime1: {json.dumps(rep)}')
        if rep['within_1s_before_100s'] < 0.95: log('STOP: early partings disagree with the stored run'); break
    if not a.no_upload and k % UPLOAD == 0:
        subprocess.Popen([sys.executable, os.path.join(phys.HERE, 'store.py'), RUN, str(k)], stdout=open(f'{RUN}/store.log', 'a'), stderr=subprocess.STDOUT)
log(f'engine stopped at t = {k * H:.1f} s')
