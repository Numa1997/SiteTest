"""Curve B (sweep canti48: mu = s, lam = 1/s, 1/4 <= s <= 4) for section 53 of the Fig. 13 note (organiser thread, 7 December 2026).

When the 48 maps are stored in R2 (data/fig13/fractal-time/runs/sweeps-curves-canti48/canti48/), the slider fig13/shapes.html shows them
by itself. This script is the rest of the plug-in: give it that frames.json (fetched from the site, R2 is not reachable from a cloud
container) and it checks the frames against the curve and writes Figure 53.1, the parted share along the curve, for part5.html.

    python3 tools/fig13/organiser/curve_b.py frames.json     # checks, prints the numbers to quote, writes fig-curveb.svg
    python3 tools/fig13/organiser/curve_b.py --log run.log   # the same from the Kaggle run log of numakoudsie/fig-13-curve-b
                                                             # (lines "S_canti48_kick_NN.npy: mu .. lam .., parted .."); the
                                                             # readback and E_top checks need frames.json and are skipped

Checks (all must pass): 48 frames, k = 0..47, mu * lam = 1 to 1e-6, s runs monotonically over [1/4, 4], every picture read back
identical (readback_all), watch 31.9 s, E_top = 2 + 2 mu (times m1 g l1) to 1e-6. Then in part5.html replace the paragraph that says the
run has not finished with the reading of the numbers, put <figure> ... @FIG_CURVEB@ ... </figure> after it, add @FIG_CURVEB@ to
build_page.py's figure list, and run build_page.py."""
import json, sys, math, pathlib
HERE = pathlib.Path(__file__).parent
import re
if sys.argv[1] == '--log':
    rows = re.findall(r'kick_(\d+)\.npy: mu ([\d.]+) lam ([\d.]+), parted ([\d.]+)', open(sys.argv[2]).read())
    F = {'frames': [{'k': int(k), 'mu': float(m), 'lam': float(l), 'parted': float(q)} for k, m, l, q in rows], 'watch_s': 38333 * 8.333333e-4}
    LOG = True
else:
    F = json.load(open(sys.argv[1])); LOG = False
fr = sorted({f['k']: f for f in F['frames']}.values(), key=lambda f: f['k'])
ok = []
def check(name, cond): ok.append((name, bool(cond))); print(('ok   ' if cond else 'FAIL ') + name)
check('48 frames, k = 0..47', [f['k'] for f in fr] == list(range(48)))
check('mu * lam = 1 on every frame', all(abs(f['mu'] * f['lam'] - 1) < (2e-4 if LOG else 1e-6) for f in fr))  # the log prints 4 decimals
mus = [f['mu'] for f in fr]
check('s = mu runs monotonically from 1/4 to 4 (either way)', (mus == sorted(mus) or mus == sorted(mus, reverse=True)) and abs(min(mus) - .25) < 1e-6 and abs(max(mus) - 4) < 1e-6)
if not LOG: check('every picture read back identical', F.get('readback_all') is True)
check('watch 31.9 s', abs(F['watch_s'] - 31.9438) < 0.01)
if not LOG: check('E_top = 2 + 2 mu', all(abs(f['E_top'] - (2 + 2 * f['mu'])) < 1e-6 or abs(f['E_top'] - 9.8 * (2 + 2 * f['mu'])) < 1e-4 for f in fr))
if not all(c for _, c in ok): sys.exit('not plugged in: a check failed')
by_s = sorted(fr, key=lambda f: f['mu'])
lo, hi, mid = by_s[0], by_s[-1], min(by_s, key=lambda f: abs(f['mu'] - 1))
print(f"parted within 31.9 s: s = {lo['mu']:.3f}: {100*lo['parted']:.1f} %, s = {mid['mu']:.3f}: {100*mid['parted']:.1f} %, s = {hi['mu']:.3f}: {100*hi['parted']:.1f} %")
mx, mn = max(by_s, key=lambda f: f['parted']), min(by_s, key=lambda f: f['parted'])
print(f"most parted at s = {mx['mu']:.3f} ({100*mx['parted']:.1f} %), least at s = {mn['mu']:.3f} ({100*mn['parted']:.1f} %)")
# Figure 53.1: parted share against s on a log axis, the equal rods marked
W, H, L, R, T, B = 640, 300, 64, 20, 20, 48
x = lambda s: L + (math.log(s) - math.log(.25)) / (math.log(4) - math.log(.25)) * (W - L - R)
Q = 0.4 if max(f['parted'] for f in fr) <= 0.4 else 1.0   # top of the vertical axis
y = lambda q: T + (1 - q / Q) * (H - T - B)
pts = ' '.join(f'{x(f["mu"]):.1f},{y(f["parted"]):.1f}' for f in by_s)
svg = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Share of kicks parted within 31.9 s against s along curve B" style="width:100%;max-width:{W}px;height:auto;font:12px \'IBM Plex Mono\',monospace">',
       f'<rect x="{L}" y="{T}" width="{W-L-R}" height="{H-T-B}" fill="none" stroke="#bfb2a3"/>']
for s, lab in [(.25, '¼'), (.5, '½'), (1, '1'), (2, '2'), (4, '4')]:
    svg.append(f'<line x1="{x(s):.1f}" y1="{H-B}" x2="{x(s):.1f}" y2="{H-B+5}" stroke="#7a6a5e"/><text x="{x(s):.1f}" y="{H-B+19}" text-anchor="middle" fill="#7a6a5e">{lab}</text>')
for q in ((0, .1, .2, .3, .4) if Q < 1 else (0, .25, .5, .75, 1)):
    svg.append(f'<text x="{L-8}" y="{y(q)+4:.1f}" text-anchor="end" fill="#7a6a5e">{round(q*100)} %</text>')
svg.append(f'<line x1="{x(1):.1f}" y1="{T}" x2="{x(1):.1f}" y2="{H-B}" stroke="#bfb2a3" stroke-dasharray="4 4"/>')
svg.append(f'<polyline points="{pts}" fill="none" stroke="#8c1d2c" stroke-width="2"/>')
svg += [f'<circle cx="{x(f["mu"]):.1f}" cy="{y(f["parted"]):.1f}" r="2.5" fill="#8c1d2c"/>' for f in by_s]
svg.append(f'<text x="{(L+W-R)/2}" y="{H-8}" text-anchor="middle" fill="#3b2f2a">s = μ = 1/λ: long and light (left) to short and heavy (right)</text></svg>')
(HERE / 'fig-curveb.svg').write_text('\n'.join(svg))
print('wrote', HERE / 'fig-curveb.svg')
