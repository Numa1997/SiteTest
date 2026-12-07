# Read the scaled rings (600 J = r600_full.npz, others s<E>.npz) and print per energy: share parted, share against watch fraction,
# angular spread of the parted starts around 60/120/240/300 deg, energy drift; plus the half-step comparison at 4800 J. Writes summary.json.
import sys, json, numpy as np
D = sys.argv[1]
files = {600: 'r600_full.npz', 1200: 's1200.npz', 2400: 's2400.npz', 4800: 's4800.npz'}
out = {}
for E, f in files.items():
    try: r = np.load(f'{D}/{f}')
    except FileNotFoundError: continue
    ts = r['ts'][:, 1]; n = ts.size; nstep = int(r['nstep']); pt = ts >= 0
    phi = np.degrees(r['phi']); fr = [0.1, 0.25, 0.5, 1.0]
    curve = {str(x): float(((ts >= 0) & (ts <= x * nstep)).mean()) for x in fr}
    near = {}
    for c in (60, 120, 240, 300):
        d = phi[pt] - c; d = d[np.abs(d) < 30]
        near[str(c)] = dict(n=int(d.size), lo=float(d.min()) if d.size else None, hi=float(d.max()) if d.size else None)
    far = int(pt.sum() - sum(v['n'] for v in near.values()))
    out[E] = dict(share=float(pt.mean()), parted=int(pt.sum()), E_times_share=float(E * pt.mean()), share_vs_watch_fraction=curve,
                  around_trunks_deg=near, parted_far_from_trunks=far, drift_median=float(np.median(r['drift'])), drift_max=float(r['drift'].max()),
                  watch_s=float(nstep * r['h']), h_s=float(r['h']))
    print(E, json.dumps(out[E]))
try:
    a = np.load(f'{D}/s4800.npz'); b = np.load(f'{D}/s4800_half.npz')
    ta = np.where(a['ts'][:, 1] >= 0, a['ts'][:, 1] * a['h'], -1); tb = np.where(b['ts'][:, 1] >= 0, b['ts'][:, 1] * b['h'], -1)
    both = (ta >= 0) & (tb >= 0)
    out['half_step_4800'] = dict(parted_full=int((ta >= 0).sum()), parted_half=int((tb >= 0).sum()), both=int(both.sum()),
                                 max_abs_dt_s=float(np.abs(ta[both] - tb[both]).max()) if both.any() else None,
                                 n_dt_over_1pct_of_watch=int((np.abs(ta[both] - tb[both]) > 0.01 * float(a['nstep'] * a['h'])).sum()),
                                 drift_half_median=float(np.median(b['drift'])), drift_half_max=float(b['drift'].max()))
    print('half', json.dumps(out['half_step_4800']))
except FileNotFoundError: pass
json.dump(out, open(f'{D}/summary.json', 'w'), indent=1)
