# Fig. 13 tree edges: read L<E>_<c>.npz (Lyapunov exponents) and w<E>_<c>.npz (parting times, same starts) and give
#  - the histogram of lambda in units of the turning rate (lambda / sqrt(E/600), 1/s at the 600 J rate), to pick the chaos threshold;
#  - the chaotic width (degrees, 60 + 120 deg trunks) against E, with counting error, and a power-law fit;
#  - a cross-table: how the parting test's classes (fast / mixed / drift / not parted) fall on chaotic / regular;
#  - whether chaotic starts touch the window edge (a clipped layer).
# Writes lyap_summary.json.  Usage: python3 analyze_lyap.py DATA_DIR [threshold]
import sys, json, numpy as np
D = sys.argv[1]; THR = float(sys.argv[2]) if len(sys.argv) > 2 else None
EN = (600, 1200, 2400, 4800, 9600, 19200); runs = {}
for E in EN:
    for c in (60, 120):
        try: runs[(E, c)] = np.load(f'{D}/L{E}_{c}.npz')
        except FileNotFoundError: pass
allsc = np.concatenate([r['lam_full'] / r['pscale'] for r in runs.values()])
edges = np.logspace(-4, 1, 26); hist, _ = np.histogram(np.clip(allsc, 1e-4, 9.99), edges)
print('lambda (scaled, 1/s) histogram, all windows:')
for a, b, n in zip(edges[:-1], edges[1:], hist): print(f'  {a:8.4f} - {b:8.4f}  {n:6d}  ' + '#' * int(60 * n / hist.max()))
if THR is None:
    lo, hi = np.searchsorted(edges, 0.03), np.searchsorted(edges, 1.0)      # deepest bin between 0.03 and 1 /s
    k = lo + int(np.argmin(hist[lo:hi])); THR = float(np.sqrt(edges[k] * edges[k + 1]))
print(f'threshold: lambda_scaled > {THR:.3f} /s is chaotic')
out = dict(threshold=THR, histogram=dict(edges=edges.tolist(), counts=hist.tolist()), windows={}, by_energy={})
for E in EN:
    W = 0.0; V = 0.0; got = []
    for c in (60, 120):
        if (E, c) not in runs: continue
        r = runs[(E, c)]; n = r['phi'].size; cell = (float(r['hi']) - float(r['lo'])) / n
        sc = r['lam_full'] / r['pscale']; ch = sc > THR; nch = int(ch.sum()); got.append(c)
        idx = np.flatnonzero(ch); touch = bool(idx.size and (idx[0] == 0 or idx[-1] == n - 1))
        lam_ch = sc[ch]; lam_reg = sc[~ch]
        cross = {}
        try:
            w = np.load(f'{D}/w{E}_{c}.npz'); ts = w['ts']; pt = ts[:, 1] >= 0
            R = np.where(pt, ts[:, 1] / np.maximum(ts[:, 0], 1), np.nan)
            cls = np.where(~pt, 'not parted', np.where(R < 2.5, 'fast', np.where(R <= 5, 'mixed', 'drift')))
            for k in ('fast', 'mixed', 'drift', 'not parted'):
                m = cls == k; cross[k] = dict(chaotic=int((m & ch).sum()), regular=int((m & ~ch).sum()))
        except FileNotFoundError: pass
        out['windows'][f'{E}_{c}'] = dict(starts=n, cell_deg=cell, chaotic=nch, width_deg=nch * cell, touches_window_edge=touch,
            lam_chaotic_median=float(np.median(lam_ch)) if nch else None, lam_regular_p99=float(np.percentile(lam_reg, 99)) if lam_reg.size else None,
            span_deg=[float(np.degrees(r['phi'][idx[0]])), float(np.degrees(r['phi'][idx[-1]]))] if nch else None, cross=cross,
            energy_drift_max=float(r['drift'].max()))
        W += nch * cell; V += nch * cell * cell
    if got: out['by_energy'][E] = dict(trunks=got, width_deg=W, err_deg=float(np.sqrt(V)))
print('\nE (J) | chaotic width 60+120 (deg) | per window: chaotic starts, span, touches edge, median lambda chaotic / p99 regular')
for E in EN:
    if E not in out['by_energy']: continue
    b = out['by_energy'][E]; parts = []
    for c in b['trunks']:
        w = out['windows'][f'{E}_{c}']
        parts.append(f"{c}: {w['chaotic']} [{w['span_deg'][0]:.3f}, {w['span_deg'][1]:.3f}] edge={w['touches_window_edge']} "
                     f"{w['lam_chaotic_median']:.2f}/{w['lam_regular_p99']:.4f}" if w['chaotic'] else f"{c}: 0")
    print(f"{E} | {b['width_deg']:.4f} +- {b['err_deg']:.4f} | " + ' ; '.join(parts))
full = [E for E in EN if E in out['by_energy'] and len(out['by_energy'][E]['trunks']) == 2]
if len(full) >= 3:
    x = np.log(full); y = np.log([out['by_energy'][E]['width_deg'] for E in full]); s = np.array([out['by_energy'][E]['err_deg'] / out['by_energy'][E]['width_deg'] for E in full])
    (b, a), cov = np.polyfit(x, y, 1, w=1 / s, cov='unscaled'); chi2 = float((((y - a - b * x) / s) ** 2).sum())
    out['fit'] = dict(energies=full, exponent=float(b), stderr=float(np.sqrt(cov[0, 0])), chi2=chi2, dof=len(full) - 2)
    print(f'\nfit chaotic width ~ E^b over {full}: b = {b:.3f} +- {np.sqrt(cov[0, 0]):.3f}, chi2 = {chi2:.1f} for {len(full) - 2} dof')
    # local slopes between neighbouring energies
    sl = [(full[i], full[i + 1], float((y[i + 1] - y[i]) / (x[i + 1] - x[i])), float(np.hypot(s[i], s[i + 1]) / (x[i + 1] - x[i]))) for i in range(len(full) - 1)]
    out['local_slopes'] = sl
    print('local slopes:', ' '.join(f'{a}->{b}: {v:.2f}+-{e:.2f}' for a, b, v, e in sl))
print('\ncross-table, all windows (parting test class -> chaotic / regular by lambda):')
tot = {}
for w in out['windows'].values():
    for k, v in w['cross'].items():
        t = tot.setdefault(k, [0, 0]); t[0] += v['chaotic']; t[1] += v['regular']
for k, (a, b) in tot.items(): print(f'  {k:11s} chaotic {a:5d}  regular {b:5d}')
out['cross_total'] = tot
json.dump(out, open(f'{D}/lyap_summary.json', 'w'), indent=1)
