# Fig. 13 big space (6 Dec 2026): how the share of a kick ring that parts within 958 s falls at high energy, from the stored r1 shares
# (r1_share_0-600J.json, written from runs/r2/kaggle-r1.json). Three models fitted on 150...600 J: power law s = c E^-b; power law with a
# floor s = a + c E^-b; exponential s = c exp(-E/E1). Reads stored numbers only.   python3 falloff_fit.py SHARE.json OUT.json
import sys, json, numpy as np
from scipy.optimize import curve_fit
d = json.load(open(sys.argv[1])); E = np.array(d['E_J']); s = np.array(d['parted_958s']); m = (E >= 150) & (E <= 600); E, s = E[m], s[m]
models = {'power c E^-b': (lambda E, c, b: c * E ** -b, [10, 1]), 'floor a + c E^-b': (lambda E, a, c, b: a + c * E ** -b, [0.01, 10, 1]),
          'exponential c exp(-E/E1)': (lambda E, c, E1: c * np.exp(-E / E1), [0.2, 200])}
out = dict(window_J=[150, 600], rings=int(m.sum()), share_at={str(e): float(s[np.argmin(abs(E - e))]) for e in (150, 200, 300, 400, 500, 600)}, fits={})
for nm, (f, p0) in models.items():
    p, C = curve_fit(f, E, s, p0=p0, maxfev=20000); r = s - f(E, *p); err = np.sqrt(np.diag(C))
    out['fits'][nm] = dict(params=p.tolist(), stderr=err.tolist(), rms=float(np.sqrt((r ** 2).mean())), extrapolate_1000J=float(f(1000.0, *p)), extrapolate_5000J=float(f(5000.0, *p)))
    print(nm, 'params', np.round(p, 4), '+-', np.round(err, 4), 'rms', round(out['fits'][nm]['rms'], 5), '-> 1000 J', round(out['fits'][nm]['extrapolate_1000J'], 4))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
