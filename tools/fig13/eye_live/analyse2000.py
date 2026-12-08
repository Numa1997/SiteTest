# Fig. 13, endless eye watch: where the shear partings lie at a checkpoint, and when the starting points still together would part
# if their twin gap keeps growing in a straight line (the shear law).   python3 analyse2000.py RUN_DIR [STEP]   -> RUN/analysis-<t>.json
# Energy bands: below 9.8 J the lower rod cannot go over the top (2 U2 = 9.8 J); below 29.4 J the upper rod cannot (2 U1 = 29.4 J,
# both rods up needs 2 (U1 + U2) = 39.2 J). Shear onset: gap(t) = gap0 + v t with gap0 = 1e-4 rad, so v = (gap(T) - gap0) / T and the gap
# reaches 0.1 at t = (0.1 - gap0) / v. Valid only for starting points on regular orbits (straight-line growth); a chaotic one parts sooner.
import glob, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys
RUN = sys.argv[1]
ks = sorted(int(os.path.basename(p)[1:-4]) for p in glob.glob(f'{RUN}/ckpt/k*.npz'))
k = int(sys.argv[2]) if len(sys.argv) > 2 else ks[-1]; T = k * phys.HRUN
G = np.load(f'{RUN}/setup.npz'); z = np.load(f'{RUN}/ckpt/k{k:010d}.npz')
K = G['X'] ** 2 + G['Y'] ** 2; cls = z['cls']; TS = z['TS']; act = TS < 0; gap = 10.0 ** z['gap'].astype(np.float64)
U1, U2 = phys.U1, phys.U2
bands = [(0, 2 * U2), (2 * U2, 2 * U1), (2 * U1, 2 * (U1 + U2)), (2 * (U1 + U2), 100), (100, 300), (300, float(G['Kmax']) + 1e-9)]
rows = []
for lo, hi in bands:
    m = (K >= lo) & (K < hi)
    rows.append(dict(K_J=[round(lo, 1), round(hi, 1)], points=int(m.sum()), together=int((m & act).sum()), chaos=int((m & (cls == 1)).sum()),
                     shear=int((m & (cls == 2)).sum()), between=int((m & (cls == 3)).sum())))
sh = cls == 2; ch = cls == 1
pt = lambda a: [round(float(x), 1) for x in np.percentile(a, [10, 50, 90])] if a.size else []
t_sh = np.where(sh, TS * phys.HRUN, np.nan)
# shear onset forecast for the points still together
v = (gap[act] - phys.TWIN) / T
tp = np.where(v > 0, (phys.THR - phys.TWIN) / np.maximum(v, 1e-300), np.inf)
fc = {f'{int(t)} s': int((tp <= t).sum()) for t in (3600, 7200, 2e4, 1e5, 1e6, 1e7)}
out = dict(t_s=T, step=k, starting_points=int(K.size), together=int(act.sum()), chaos=int(ch.sum()), shear=int(sh.sum()), between=int((cls == 3).sum()),
           bands=rows, K_percentiles_10_50_90=dict(shear=pt(K[sh]), chaos=pt(K[ch]), together=pt(K[act])),
           shear_parting_time_percentiles_s=pt(t_sh[sh]), shear_parted_after_1000_s=int((t_sh[sh] > 1000).sum()),
           gap_now_percentiles_log10=dict(together=pt(np.log10(gap[act]))),
           forecast_if_linear_growth={'parted_by': fc, 'never_grew': int((v <= 0).sum()), 'median_t_s': float(np.median(tp[np.isfinite(tp)])) if np.isfinite(tp).any() else None},
           rule='onset t = (0.1 - 1e-4) / v with v = (gap(T) - 1e-4) / T; valid for straight-line growth only')
json.dump(out, open(f'{RUN}/analysis-{round(T)}.json', 'w'), indent=1); print(json.dumps(out, indent=1))
