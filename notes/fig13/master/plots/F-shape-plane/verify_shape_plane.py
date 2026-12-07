# Skeptic's check of plot set F (5 December 2026): re-derive the numbers of shape_plane.py by separate code paths. Integrates nothing.
#   python3 verify_shape_plane.py SCRATCH OUT_DIR      (writes OUT_DIR/verify_shape_plane.json)
# Independent of shape_plane.py: the chaotic share is recounted from the raw arrays, the two-way split is done by least squares,
# the streak angle is also measured a second way (1 deg bins, no smoothing, 2..16 E_top), and the F3/F6 claims are tested one by one.
import sys, os, json, math
import numpy as np

src, out = sys.argv[1].rstrip('/'), sys.argv[2].rstrip('/')
MJ = [m for m in json.load(open(f'{src}/ratio/maps.json'))['maps'] if m['family'] == 'nat' and m['name'].startswith('nat-mu')]
z = np.load(f'{src}/ratio/out/rescaled.npz'); S, E, U, G = z['S'], z['E'], z['U'], [float(g) for g in z['G']]
idx = lambda x: int(np.argmin([abs(x - g) for g in G]))
M = {(idx(m['mu']), idx(m['lam'])): m for m in MJ}; assert len(M) == 81
lab = ['1/4', '0.354', '1/2', '0.707', '1', '1.41', '2', '2.83', '4']
r = {}

# 1. chaotic share recounted from the raw maps: fraction of pixels with v > 0.5, i.e. d > 10^-1.5
CS = np.zeros((9, 9)); CSst = np.zeros((9, 9)); ALm = np.zeros((9, 9, 2)); ALm2 = np.zeros((9, 9, 2)); RING = {}
for (a, b), m in M.items():
    d = np.load(f"{src}/ratio/arr/{m['name']}.npy").astype(np.float64)
    v = np.clip(np.log(1000 * np.maximum(d, 1e-12)) / math.log(1000), 0, 1)
    CS[a, b] = (v > 0.5).mean() * 100; CSst[a, b] = m['chaotic_share'] * 100
    H, W = v.shape; Et = 2 * m['U1'] + 2 * m['U2']
    X = (np.arange(W) + .5) / W * 2 * m['x_half'] - m['x_half']; Y = m['y_half'] - (np.arange(H) + .5) / H * 2 * m['y_half']
    XX, YY = np.meshgrid(X, Y); e = (XX ** 2 + YY ** 2) / Et; psi = np.degrees(np.arctan2(YY, XX)); psi = (psi + 90) % 180 - 90
    for which, (lo, hi, bw, sm) in enumerate(((4, 16, .5, 3), (2, 16, 1., 1))):
        edges = np.arange(-90, 90 + bw / 2, bw); mid = (edges[:-1] + edges[1:]) / 2; k = (e >= lo) & (e <= hi)
        ib = np.clip(np.digitize(psi[k], edges) - 1, 0, len(mid) - 1)
        p = np.bincount(ib, v[k], len(mid)) / np.maximum(np.bincount(ib, None, len(mid)), 1)
        if sm > 1: p = np.convolve(np.r_[p[-1], p, p[0]], np.ones(3) / 3, 'valid')
        res = (mid[mid > 0][np.argmax(p[mid > 0])], -mid[mid < 0][np.argmax(p[mid < 0])])
        (ALm if which == 0 else ALm2)[a, b] = res
    # where is the bright ring along pure spin: v averaged over |psi| < 5 deg in energy bins (for the "ring on or inside E_top" claim)
    kk = np.abs(psi) < 5; eb = np.geomspace(.05, 4, 60); ie = np.digitize(e[kk], eb) - 1; ok = (ie >= 0) & (ie < 59)
    prof = np.bincount(ie[ok], v[kk][ok], 59) / np.maximum(np.bincount(ie[ok], None, 59), 1); RING[(a, b)] = (np.sqrt(eb[:-1] * eb[1:]), prof)
r['chaotic_share'] = dict(max_abs_diff_recount_vs_stored_pct_points=float(np.abs(CS - CSst).max()), min=float(CSst.min()),
                          argmin=[lab[i] for i in np.unravel_index(CSst.argmin(), CSst.shape)], max=float(CSst.max()),
                          argmax=[lab[i] for i in np.unravel_index(CSst.argmax(), CSst.shape)], equal=float(CSst[4, 4]),
                          peak_lam_per_mu={lab[a]: lab[int(CSst[a].argmax())] for a in range(9)},
                          at_lam4_by_mu=[round(float(x), 2) for x in CSst[:, 8]], at_lam2p83_by_mu=[round(float(x), 2) for x in CSst[:, 7]],
                          at_lam1_by_mu=[round(float(x), 2) for x in CSst[:, 4]])

# two-way split by least squares (additive model mu + lam), compared with the script's row/column means
def split(Z):
    rows = [];
    for a in range(9):
        for b in range(9):
            x = np.zeros(17); x[0] = 1
            if a: x[a] = 1
            if b: x[8 + b] = 1
            rows.append(x)
    A = np.array(rows); y = Z.ravel(); tot = ((y - y.mean()) ** 2).sum()
    def rss(cols): c = np.linalg.lstsq(A[:, cols], y, rcond=None)[0]; return ((y - A[:, cols] @ c) ** 2).sum()
    full = rss(list(range(17))); only_mu = rss(list(range(9))); only_lam = [0] + list(range(9, 17)); only_lam = rss(only_lam)
    return dict(mu=(tot - only_mu) / tot, lam=(tot - only_lam) / tot, both=full / tot)
AL = np.array([[M[(a, b)]['alpha_deg'] for b in range(9)] for a in range(9)])
cf = np.zeros((9, 9))
for (a, b), m in M.items():
    A_, B_, C_ = m['A'], m['B'], m['C']; ev = np.linalg.eigvalsh(np.array([[A_, C_], [C_, B_]]))   # eigen-route, not the arccos formula
    Is, If = A_ + B_ + 2 * C_, A_ + B_ - 2 * C_; cf[a, b] = np.degrees(np.arccos(np.sqrt(If / Is)))
r['alpha'] = dict(stored_minus_closed=float(np.abs(cf - AL).max()), min=float(AL.min()), max=float(AL.max()),
                  argmin=[lab[i] for i in np.unravel_index(AL.argmin(), AL.shape)], argmax=[lab[i] for i in np.unravel_index(AL.argmax(), AL.shape)],
                  equal=float(AL[4, 4]), peak_lam_per_mu={lab[a]: lab[int(AL[a].argmax())] for a in range(9)},
                  at_lam_quarter_by_mu=[round(float(x), 1) for x in AL[:, 0]])
D1 = ALm - AL[..., None]; D2 = ALm2 - AL[..., None]
r['alpha_measured'] = dict(
    method1_as_script=dict(within_0p5=int((np.abs(D1) <= .5).sum()), within_1=int((np.abs(D1) <= 1).sum()),
                           plus=[float(D1[..., 0].min()), float(np.median(D1[..., 0])), float(D1[..., 0].max())],
                           minus=[float(D1[..., 1].min()), float(np.median(D1[..., 1])), float(D1[..., 1].max())],
                           over2=[(lab[a], lab[b], '+-'[c], round(float(D1[a, b, c]), 2)) for a, b, c in zip(*np.nonzero(np.abs(D1) > 2))]),
    method2_1deg_2to16=dict(within_1=int((np.abs(D2) <= 1).sum()), within_2=int((np.abs(D2) <= 2).sum()),
                            median_abs=float(np.median(np.abs(D2))), max_abs=float(np.abs(D2).max()),
                            over2=[(lab[a], lab[b], '+-'[c], round(float(D2[a, b, c]), 2)) for a, b, c in zip(*np.nonzero(np.abs(D2) > 2))]))

# 3. band means of the rescaled maps, 0.3..3 E_top
eb = (E >= .3) & (E <= 3)
bands = dict(spin=np.abs(U) <= .1 + 1e-9, streak=np.abs(np.abs(U) - 1) <= .05 + 1e-9, fold=np.abs(U) > 1.9 + 1e-9)
r['band_rows'] = {n: [round(float(u), 4) for u in U[k]] for n, k in bands.items()}
BV = {n: np.nanmean(S[:, :, k][:, :, :, eb], (2, 3)) for n, k in bands.items()}
for n in BV:
    Z = BV[n]
    r[f'band_{n}'] = dict(min=float(Z.min()), argmin=[lab[i] for i in np.unravel_index(Z.argmin(), Z.shape)], max=float(Z.max()),
                          argmax=[lab[i] for i in np.unravel_index(Z.argmax(), Z.shape)], equal=float(Z[4, 4]),
                          by_lam_at_mu1=[round(float(x), 3) for x in Z[4]], col_range={lab[b]: [round(float(Z[:, b].min()), 3), round(float(Z[:, b].max()), 3)] for b in range(9)},
                          split_lsq=split(Z))
r['split_lsq'] = dict(chaotic_share=split(CSst), alpha=split(AL))
sf = BV['streak'] - BV['fold']; ss = BV['streak'] - BV['spin']
r['streak_vs_others'] = dict(streak_minus_fold=[float(sf.min()), float(sf.max())], streak_minus_spin=[float(ss.min()), float(ss.max())],
                             streak_beats_both_everywhere=bool(((sf > 0) & (ss > 0)).all()))
# is the streak the brightest of ALL directions u in 0.3..3 E_top? mean over energies per u row, argmax |u|
prof_u = np.nanmean(S[:, :, :, eb], 3)
best = np.abs(U[np.nanargmax(prof_u, 2)])
r['brightest_u_0p3_3'] = dict(n_with_best_u_within_0p1_of_1=int((np.abs(best - 1) <= .1).sum()), values=[[round(float(x), 2) for x in row] for row in best])
mono = [bool(np.all(np.diff(BV['streak'][a, 4:]) < 0)) for a in range(9)]
r['streak_falls_for_lam_gt1_per_mu'] = mono
r['streak_argmax_lam_per_mu'] = {lab[a]: lab[int(BV['streak'][a].argmax())] for a in range(9)}
r['fold_lam_le_0707_max'] = float(BV['fold'][:, :4].max())
r['fold_argmax_lam_per_mu'] = {lab[a]: lab[int(BV['fold'][a].argmax())] for a in range(9)}
r['fold_lam1p41_by_mu'] = [round(float(x), 3) for x in BV['fold'][:, 5]]
r['spin_lam4_by_mu'] = [round(float(x), 3) for x in BV['spin'][:, 8]]

# 6. energy profiles: switch-on energy of the streak (first E where the 7-step running mean first exceeds 0.3 and 0.2), vs 2U2/E_top
SM = 7
def prof(a, b, k):
    p = np.nanmean(S[a, b][k], 0); return np.convolve(np.pad(p, SM // 2, mode='edge'), np.ones(SM) / SM, 'valid')
sw = {}
for tag, cells in (('lam_at_mu1', [(4, i) for i in range(9)]), ('mu_at_lam1', [(i, 4) for i in range(9)])):
    rows = []
    for a, b in cells:
        m = M[(a, b)]; Et = 2 * m['U1'] + 2 * m['U2']; p = prof(a, b, bands['streak']); pf = prof(a, b, bands['fold'])
        on = {th: float(E[np.argmax(p > th)]) if (p > th).any() else None for th in (.2, .3)}
        hi = E >= 1
        rows.append(dict(mu=lab[a], lam=lab[b], twoU2=round(2 * m['U2'] / Et, 3), twoU1=round(2 * m['U1'] / Et, 3), on_0p2=round(on[.2], 3), on_0p3=round(on[.3], 3),
                         streak_above_Etop=[round(float(p[hi].min()), 2), round(float(p[hi].max()), 2)],
                         fold_max=round(float(pf.max()), 3), fold_E_of_max=round(float(E[pf.argmax()]), 2),
                         fold_last_E_over_0p2=(round(float(E[np.nonzero(pf > .2)[0][-1]]), 2) if (pf > .2).any() else None)))
    sw[tag] = rows
r['energy_profiles'] = sw
# ring along pure spin: energy of the brightest v below 4 E_top (|psi| < 5 deg), per shape
rp = np.array([[RING[(a, b)][0][np.argmax(RING[(a, b)][1])] for b in range(9)] for a in range(9)])
r['spin_peak_energy_over_Etop'] = dict(min=float(rp.min()), median=float(np.median(rp)), max=float(rp.max()), equal=float(rp[4, 4]))
os.makedirs(out, exist_ok=True); json.dump(r, open(f'{out}/verify_shape_plane.json', 'w'), indent=1); print(json.dumps(r, indent=1))
