# Fig. 13, endless eye watch: the error tests run before the launch (about 10 min on 4 cores). Writes OUT/checks.json.
#   python3 checks.py OUT [--stored DIR]
# 1. stored   : 3,000 kicks that parted in the stored run eyetime1 (two T4 GPUs) and 1,000 that never did, recomputed to 2000 s here:
#               the parting step must be the same (the GPU and this kernel differ in the last bits of sin and cos).
# 2. kernels  : the fast kernel (vector sin/cos, fast-math) against the plain one (libm, no fast-math), 1,000 kicks to 300 s.
# 3. halving  : step h against h/2 on 1,000 kicks that part within 300 s (parting times), and on 500 that never part (the gap at 300 s and
#               the energy). RK4's error scales as h^4: the energy error must fall about 16 times.
# 4. energy   : the relative energy error of 512 kicks that never part, at 2000 s, at h and at h/2 (drift law of a non-symplectic method).
# 5. reversal : 128 regular and 128 chaotic kicks, forward 300 s, momenta flipped, forward 300 s again, flipped: the distance to the start.
#               Regular: tiny. Chaotic: rounding is stretched by e^(lambda T), the predictability horizon of the arithmetic itself.
# 6. resume   : one call of 120,000 steps against two calls of 60,000 with a save to disk and a load between: bit-identical.
import argparse, json, math, os, sys, time, io
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys
ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--stored', default='/home/claude/work/eyelive/in'); a = ap.parse_args()
os.makedirs(a.out, exist_ok=True); R = {}; T0 = time.time(); rng = np.random.default_rng(7)
H = phys.H; Lf = phys.kernel('fast'); Le = phys.kernel('exact')
def log(m): print(f'[{time.time() - T0:7.1f} s] {m}', flush=True)
def pad(p1, p2):
    n = p1.size; m = -(-n // phys.LANE) * phys.LANE; P1 = np.zeros(m); P2 = np.zeros(m); P1[:n] = p1; P2[:n] = p2
    return np.ascontiguousarray(phys.start_state(P1, P2)), n
LAST = {}
def run(L, p1, p2, nsteps, h=H, thr=phys.THR):
    S, n = pad(p1, p2); TS = np.full(S.shape[1], -1, np.int64); T1 = TS.copy(); T2 = TS.copy()
    phys.advance(L, S, TS, 0, nsteps, h, thr, T1=T1, T2=T2); LAST.update(T1=T1[:n], T2=T2[:n]); return S[:, :n], TS[:n]
# the stored kicks (wide grid of eyetime1)
J = json.load(open(f'{a.stored}/eyetime1__ET.json')); wi = np.load(f'{a.stored}/eyetime1__ET_wide_index.npy'); wt = np.load(f'{a.stored}/eyetime1__ET_wide_tsteps.npy')
NW = 1536; Rr = math.sqrt(600); xs = -Rr + (np.arange(NW) + .5) / NW * 2 * Rr; X = xs[wi % NW]; Y = -xs[wi // NW]
P1 = phys.TI[0, 0] * X + phys.TI[0, 1] * Y; P2 = phys.TI[1, 0] * X + phys.TI[1, 1] * Y
assert np.allclose(np.array(J['T']), phys.TM), 'straightening matrix differs from the stored run'
parted = np.flatnonzero(wt >= 0); never = np.flatnonzero(wt == -1)
# 1 stored
s1 = np.concatenate([rng.choice(parted, 3000, replace=False), rng.choice(never, 1000, replace=False)])
_, ts = run(Lf, P1[s1], P2[s1], 2400000); d = np.abs(ts - wt[s1])[(ts >= 0) & (wt[s1] >= 0)]
R['stored'] = dict(kicks=int(s1.size), identical=float((ts == wt[s1]).mean()), max_step_diff=int(d.max()) if d.size else 0,
                   parted_both=int(d.size), only_stored=int(((wt[s1] >= 0) & (ts < 0)).sum()), only_here=int(((wt[s1] < 0) & (ts >= 0)).sum()))
r = phys.growth_ratio(LAST['T1'], LAST['T2'], ts); r = r[np.isfinite(r)]
R['stored']['growth_ratio'] = dict(n=int(r.size), median=float(np.median(r)), p10=float(np.percentile(r, 10)), p90=float(np.percentile(r, 90)),
                                   chaos=int((r <= phys.CHAOS_R).sum()), shear=int((r >= phys.SHEAR_R).sum()))
log(f"1 stored: {R['stored']}")
# 2 kernels
early = parted[wt[parted] <= 360000]; s2 = np.concatenate([rng.choice(early, 700, replace=False), rng.choice(never, 300, replace=False)])
Sf, tf = run(Lf, P1[s2], P2[s2], 360000); Se, te = run(Le, P1[s2], P2[s2], 360000)
reg = (tf < 0) & (te < 0)
R['kernels'] = dict(kicks=int(s2.size), identical_steps=float((tf == te).mean()), max_step_diff=int(np.abs(tf - te)[(tf >= 0) & (te >= 0)].max()),
                    max_state_diff_never_parted=float(np.abs(Sf - Se)[:, reg].max()))
log(f"2 kernels: {R['kernels']}")
# 3 halving
s3 = rng.choice(early, 1000, replace=False); _, t1 = run(Lf, P1[s3], P2[s3], 360000); _, t2 = run(Lf, P1[s3], P2[s3], 720000, h=H / 2)
both = (t1 >= 0) & (t2 >= 0); dt = np.abs(t1 * H - t2 * H / 2)[both]
s3b = rng.choice(never, 500, replace=False); A1, _ = run(Lf, P1[s3b], P2[s3b], 360000); A2, _ = run(Lf, P1[s3b], P2[s3b], 720000, h=H / 2)
E0 = phys.energy(np.zeros(500), np.zeros(500), P1[s3b], P2[s3b])
R['halving'] = dict(kicks=int(s3.size), parted_both=int(both.sum()), median_dt_s=float(np.median(dt)), p90_dt_s=float(np.percentile(dt, 90)),
                    max_dt_s=float(dt.max()), within_one_step=float((dt <= H).mean()),
                    never_kicks=500, max_state_diff_300s=float(np.abs(A1 - A2).max()),
                    max_rel_energy_err_h=float((np.abs(phys.energy(*A1[:4]) - E0) / E0).max()),
                    max_rel_energy_err_h2=float((np.abs(phys.energy(*A2[:4]) - E0) / E0).max()))
log(f"3 halving: {R['halving']}")
# 4 energy to 2000 s
s4 = rng.choice(never, 512, replace=False); E0 = phys.energy(np.zeros(512), np.zeros(512), P1[s4], P2[s4])
B1, _ = run(Lf, P1[s4], P2[s4], 2400000); e1 = np.abs(phys.energy(*B1[:4]) - E0) / E0
R['energy'] = dict(kicks=512, watch_s=2000, median_rel=float(np.median(e1)), max_rel=float(e1.max()))
log(f"4 energy: {R['energy']}")
# 5 reversal
s5 = np.concatenate([rng.choice(never, 128, replace=False), rng.choice(early, 128, replace=False)])
F, _ = run(Lf, P1[s5], P2[s5], 360000, thr=1e150); F = F.copy(); F[2:4] *= -1; F[6:8] *= -1
S, n = np.ascontiguousarray(np.pad(F, ((0, 0), (0, (-F.shape[1]) % phys.LANE)))), F.shape[1]; TS = np.full(S.shape[1], -1, np.int64)
phys.advance(Lf, S, TS, 0, 360000, thr=1e150); back = S[:4, :n].copy(); back[2:4] *= -1
dist = np.sqrt((back[0] ** 2 + back[1] ** 2) + (back[2] - P1[s5]) ** 2 + (back[3] - P2[s5]) ** 2)
R['reversal'] = dict(watch_s=300, regular_median=float(np.median(dist[:128])), regular_max=float(dist[:128].max()),
                     chaotic_median=float(np.median(dist[128:])), chaotic_min=float(dist[128:].min()))
log(f"5 reversal: {R['reversal']}")
# 6 resume
s6 = rng.choice(wt.size, 1024, replace=False); S, n = pad(P1[s6], P2[s6]); S2 = S.copy()
T1 = np.full(S.shape[1], -1, np.int64); phys.advance(Lf, S, T1, 0, 120000)
T2 = np.full(S.shape[1], -1, np.int64); phys.advance(Lf, S2, T2, 0, 60000)
buf = io.BytesIO(); np.savez(buf, S=S2, TS=T2); buf.seek(0); z = np.load(buf); S2 = np.ascontiguousarray(z['S']); T2 = z['TS'].copy()
phys.advance(Lf, S2, T2, 60000, 60000)
R['resume'] = dict(kicks=int(n), bit_identical=bool(np.array_equal(S, S2) and np.array_equal(T1, T2)))
log(f"6 resume: {R['resume']}")
R['seconds'] = time.time() - T0; json.dump(R, open(f'{a.out}/checks.json', 'w'), indent=1); log('done')
