# Fig. 13, eye watch: does the shear label (growth ratio (t3 - t2)/(t2 - t1) >= 5) mean regular motion? Measure the Lyapunov exponent.
#   python3 lyap_check.py SETUP CKPT OUT_DIR [--n 400] [--seed 20261209]
# Draws, with a fixed seed, N points of each class of the checkpoint CKPT (shear 2, chaos 1, never parted 0), plus the engine's own
# Lyapunov-sample points labelled shear in CKPT (a reproduction), and integrates each from the start to the checkpoint's time with the
# engine's Lyapunov method (engine.py): RK4 at 0.417 ms with energy projection (dp_kernel.c 'fast', as the run), a twin 1e-8 rad ahead
# in the upper angle, pulled back to 1e-8 along the gap every second; lambda = (sum of log growth) / time.
# Writes OUT_DIR/lyap-check.npz (per point: index in the 512 setup, class, TS, T1, T2, ratio, lambda to the end, lambda to its parting,
# the cumulative log growth after every second), lyap-check.json (medians, quartiles, shares, reproduction) and lyap-check.png.
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys
ap = argparse.ArgumentParser(); ap.add_argument('setup'); ap.add_argument('ckpt'); ap.add_argument('out')
ap.add_argument('--n', type=int, default=400); ap.add_argument('--seed', type=int, default=20261209); a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
G = dict(np.load(a.setup)); C = dict(np.load(a.ckpt)); H = phys.HRUN; K = int(C['k']); EVERY = 2400; D0 = 1e-8; T0 = time.time()
assert K % EVERY == 0 and float(G['h']) == H
rng = np.random.default_rng(a.seed); pick, grp = [], []
for c, name in ((2, 'shear'), (1, 'chaos'), (0, 'never parted')):
    p = np.sort(rng.choice(np.flatnonzero(C['cls'] == c), a.n, replace=False)); pick.append(p); grp += [name] * p.size
rep = G['lyap'][C['cls'][G['lyap']] == 2]; pick.append(rep); grp += ['reproduction'] * rep.size
pick = np.concatenate(pick); grp = np.array(grp); n = pick.size; m = -(-n // phys.LANE) * phys.LANE
LS = np.zeros((8, m)); LS[:, :n] = phys.start_state(G['p1'][pick], G['p2'][pick]); LS[4, :n] = D0          # twins 1e-8 rad ahead in q1
if m > n: LS[:, n:] = LS[:, :1]                                                                              # padding lanes: copies, ignored
E = np.concatenate([phys.energy(*LS[:4]), phys.energy(*LS[4:])]); L = phys.kernel('fast')
cum = np.zeros((K // EVERY, m), np.float32); s = np.zeros(m)
for j in range(K // EVERY):
    t = np.full(m, -1, np.int64); phys.advance(L, LS, t, 0, EVERY, h=H, thr=1e150, E0=E)
    d = LS[4:] - LS[:4]; r = np.sqrt((d ** 2).sum(0)); s += np.log(r / D0); LS[4:] = LS[:4] + d * (D0 / r); cum[j] = s
    if j % 300 == 299: print(f'{(j + 1) * EVERY * H:.0f} s, wall {time.time() - T0:.0f} s', flush=True)
cum = cum[:, :n]; lam = s[:n] / (K * H)
TS, T1, T2 = C['TS'][pick], C['T1'][pick], C['T2'][pick]; ratio = C['ratio'][pick]
sec = np.clip(np.ceil(np.where(TS >= 0, TS, K) * H).astype(int), 1, K // EVERY)          # whole seconds up to the parting (or the end)
lam_part = cum[sec - 1, np.arange(n)] / sec
eng = dict(zip(G['lyap'].tolist(), C['lam'].tolist())); rr = grp == 'reproduction'
repro = [dict(sel=int(pick[i]), lam_now=float(lam[i]), lam_engine=float(eng[int(pick[i])]), parted_s=float(TS[i] * H)) for i in np.flatnonzero(rr)]
np.savez(f'{a.out}/lyap-check.npz', sel=pick, group=grp, cls=C['cls'][pick], TS=TS, T1=T1, T2=T2, ratio=ratio, lam=lam, lam_to_parting=lam_part,
         cum_log_growth=cum, seed=np.int64(a.seed), t_end=np.float64(K * H), X=G['X'][pick], Y=G['Y'][pick])
def stats(x): q = np.percentile(x, [25, 50, 75]); return dict(n=int(x.size), q25=float(q[0]), median=float(q[1]), q75=float(q[2]))
out = dict(t_end_s=K * H, seed=a.seed, per_class={g: dict(lam=stats(lam[grp == g]), lam_to_parting=stats(lam_part[grp == g]) if g != 'never parted' else None)
                                                 for g in ('shear', 'chaos', 'never parted')},
           shear_share_lam_above_0p2=float((lam[grp == 'shear'] > 0.2).mean()),
           shear_share_lam_to_parting_above_0p2=float((lam_part[grp == 'shear'] > 0.2).mean()),
           never_parted_q99_lam=float(np.percentile(lam[grp == 'never parted'], 99)),
           reproduction=dict(points=len(repro), identical=int(sum(r_['lam_now'] == r_['lam_engine'] for r_ in repro)),
                             max_abs_diff=float(max(abs(r_['lam_now'] - r_['lam_engine']) for r_ in repro)), rows=repro),
           wall_s=time.time() - T0, machine=os.popen("lscpu | grep -m1 'Model name'").read().strip())
json.dump(out, open(f'{a.out}/lyap-check.json', 'w'), indent=1)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 1, figsize=(9, 7.5), sharex=True); bins = np.logspace(-3, 1, 61)
for k_, (key, ttl) in enumerate(((lam, f'λ from 0 to {K * H:.0f} s'), (lam_part, 'λ from 0 to the parting (never parted: to the end)'))):
    for g, col in (('never parted', '#7a7a7a'), ('chaos', '#d01020'), ('shear', '#2060c0')):
        ax[k_].hist(key[grp == g], bins=bins, histtype='step', lw=1.8, color=col, label=f'{g} ({(grp == g).sum()})')
    ax[k_].axvline(0.2, color='k', ls=':', lw=1); ax[k_].set_xscale('log'); ax[k_].set_ylabel('points'); ax[k_].set_title(ttl, fontsize=11); ax[k_].legend(fontsize=9)
ax[1].set_xlabel('Lyapunov exponent λ (1/s), log scale; dotted line 0.2/s')
fig.suptitle(f'Fig. 13 eye: λ per class of the {K * H:.0f} s checkpoint (seed {a.seed})', fontsize=12); fig.tight_layout(); fig.savefig(f'{a.out}/lyap-check.png', dpi=130)
print(json.dumps({k_: v for k_, v in out.items() if k_ != 'reproduction'} | dict(reproduction={k_: v for k_, v in out['reproduction'].items() if k_ != 'rows'}), indent=1))
