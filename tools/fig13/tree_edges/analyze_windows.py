# Fig. 13 tree edges: trunk windows w<E>_<centre>.npz -> width of the parted set in degrees, split by how the twins parted.
# ratio = t(gap 0.1) / t(gap 0.01). A gap growing in proportion to time gives ratio 10 (slow drift, "shear"); a gap growing
# exponentially from 1e-4 gives ratio 1.5. Classes: fast (ratio < 2.5), mixed (2.5 ... 5), drift (> 5). Writes windows_summary.json.
import sys, json, numpy as np
D = sys.argv[1]; out = {}; rows = []
for E in (600, 1200, 2400, 4800, 9600, 19200):
    tot = dict(all=0.0, fast=0.0, mixed=0.0, drift=0.0); var = dict(all=0.0, fast=0.0, mixed=0.0, drift=0.0); have = []
    for c in (60, 120):
        try: r = np.load(f'{D}/w{E}_{c}.npz')
        except FileNotFoundError: continue
        have.append(c); ts = r['ts']; n = ts.shape[0]; cell = (float(r['hi']) - float(r['lo'])) / n; pt = ts[:, 1] >= 0
        R = np.where(pt, ts[:, 1] / np.maximum(ts[:, 0], 1), np.nan)
        cnt = dict(all=int(pt.sum()), fast=int((R < 2.5).sum()), mixed=int(((R >= 2.5) & (R <= 5)).sum()), drift=int((R > 5).sum()))
        phi = np.degrees(r['phi'])
        out[f'{E}_{c}'] = dict(starts=n, cell_deg=cell, counts=cnt, width_deg={k: v * cell for k, v in cnt.items()},
                               span_deg=[float(phi[pt].min()), float(phi[pt].max())], window_deg=[float(r['lo']), float(r['hi'])],
                               drift_max=float(r['drift'].max()), watch_s=float(r['nstep'] * r['h']))
        for k, v in cnt.items(): tot[k] += v * cell; var[k] += v * cell * cell
    if have: rows.append((E, have, tot, {k: var[k] ** .5 for k in var}))
print('E (J) | windows | width all | fast | mixed | drift   (degrees, +- counting error)')
for E, have, tot, sd in rows:
    print(E, have, ' | '.join(f"{tot[k]:.3f}+-{sd[k]:.3f}" for k in ('all', 'fast', 'mixed', 'drift')))
fits = {}
for cset, label in (((60, 120), 'both'), ((60,), '60 only')):
    for k in ('all', 'fast', 'drift'):
        Es, W, S = [], [], []
        for E in (600, 1200, 2400, 4800, 9600, 19200):
            if all(f'{E}_{c}' in out for c in cset):
                w = sum(out[f'{E}_{c}']['width_deg'][k] for c in cset); n = sum(out[f'{E}_{c}']['counts'][k] for c in cset)
                if n > 0: Es.append(E); W.append(w); S.append(1 / np.sqrt(n))
        if len(Es) >= 3:
            x = np.log(Es); y = np.log(W); wgt = 1 / np.array(S); (b, a), cov = np.polyfit(x, y, 1, w=wgt, cov='unscaled')
            chi2 = float((((y - (a + b * x)) * wgt) ** 2).sum())
            fits[f'{label} {k}'] = dict(energies=Es, exponent=float(b), stderr=float(np.sqrt(cov[0, 0])), chi2=chi2, dof=len(Es) - 2)
            print(f'fit width ~ E^b, {label}, {k}: b = {b:.3f} +- {np.sqrt(cov[0, 0]):.3f}, chi2 = {chi2:.1f} for {len(Es) - 2} dof')
json.dump(dict(windows=out, fits=fits), open(f'{D}/windows_summary.json', 'w'), indent=1)
