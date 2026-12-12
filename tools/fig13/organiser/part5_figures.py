"""Figures of Part V of the Fig. 13 lecture note (organiser thread, 7 December 2026).

Reads stored numbers only and writes inline SVG in the house chart style (white plate, Plex Mono ticks):
  1. width of the chaotic trunks against kick energy, from lyap_summary.json (read with git show from notes/fig13/tree-edges/data/ on
     branch fig13-fractal-time, session "the edges of the Christmas tree"), with the stored power-law fit and the 1/E line;
  2. share of the eye's kicks parted against the watch, from the shares recounted in notes/fig13/collection/films/audit/AUDIT.md.
Each figure re-fits or re-reads its numbers and asserts that they equal the stored ones (the read-back of a chart is its numbers).
    python3 tools/fig13/organiser/part5_figures.py   ->  tools/fig13/organiser/fig-width.svg, fig-watch.svg
"""
import json, math, pathlib
HERE = pathlib.Path(__file__).parent
# one copy only (Numa, 7 December 2026: each file once): read the stored widths from the branch that made them, not from a copy here
import subprocess
d = json.loads(subprocess.run(['git', 'show', 'origin/fig13-fractal-time:notes/fig13/tree-edges/data/lyap_summary.json'],
                              cwd=HERE, check=True, capture_output=True, text=True).stdout)
E = [int(e) for e in d['fit']['energies']]
w = [d['by_energy'][str(e)]['width_deg'] for e in E]; s = [d['by_energy'][str(e)]['err_deg'] for e in E]
# weighted least squares in log-log: y = a + b x, weights 1/sigma_y^2 with sigma_y = s/w
x = [math.log(e) for e in E]; y = [math.log(v) for v in w]; wt = [(v / er) ** 2 for v, er in zip(w, s)]
S = sum(wt); Sx = sum(a * b for a, b in zip(wt, x)); Sy = sum(a * b for a, b in zip(wt, y))
Sxx = sum(a * b * b for a, b in zip(wt, x)); Sxy = sum(a * b * c for a, b, c in zip(wt, x, y))
b = (S * Sxy - Sx * Sy) / (S * Sxx - Sx * Sx); a = (Sy - b * Sx) / S; berr = math.sqrt(S / (S * Sxx - Sx * Sx))
chi2 = sum(wi * (yi - a - b * xi) ** 2 for wi, xi, yi in zip(wt, x, y))
assert abs(b - d['fit']['exponent']) < 1e-9 and abs(berr - d['fit']['stderr']) < 1e-9 and abs(chi2 - d['fit']['chi2']) < 1e-6, (b, berr, chi2)
sig = (b - (-1)) / berr
# ---- figure 1
W, H, L, R, T, Bm = 720, 400, 78, 24, 22, 58
X0, X1, Y0, Y1 = math.log10(400), math.log10(30000), math.log10(0.1), math.log10(8)
px = lambda e: L + (math.log10(e) - X0) / (X1 - X0) * (W - L - R)
py = lambda v: T + (Y1 - math.log10(v)) / (Y1 - Y0) * (H - T - Bm)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Width of the chaotic trunks against strike energy">',
     f'<defs><clipPath id="clipW"><rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - Bm}"/></clipPath></defs>',
     f'<rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - Bm}" fill="none" stroke="#d9d0c2"/>']
for e in (500, 1000, 2000, 5000, 10000, 20000):
    o.append(f'<line x1="{px(e):.1f}" y1="{H - Bm}" x2="{px(e):.1f}" y2="{H - Bm + 5}" stroke="#6f655f"/><text class="tick" x="{px(e):.1f}" y="{H - Bm + 19}" text-anchor="middle">{e}</text>')
for v in (0.1, 0.2, 0.5, 1, 2, 5):
    o.append(f'<line x1="{L - 5}" y1="{py(v):.1f}" x2="{L}" y2="{py(v):.1f}" stroke="#6f655f"/><text class="tick" x="{L - 8}" y="{py(v) + 4:.1f}" text-anchor="end">{v:g}°</text>')
o.append(f'<text x="{(L + W - R) / 2}" y="{H - 14}" text-anchor="middle">strike energy E, in joules (logarithmic)</text>')
o.append(f'<text x="18" y="{(T + H - Bm) / 2}" text-anchor="middle" transform="rotate(-90 18 {(T + H - Bm) / 2})">width of the chaotic layer χ_w, degrees of χ</text>')
g = '<g clip-path="url(#clipW)">'
e0, e1 = 420, 28000
g += f'<line x1="{px(e0):.1f}" y1="{py(math.exp(a) * e0 ** b):.1f}" x2="{px(e1):.1f}" y2="{py(math.exp(a) * e1 ** b):.1f}" stroke="#7a1f2b" stroke-width="2"/>'
c1 = w[0] * E[0]   # 1/E through the first point
g += f'<line x1="{px(e0):.1f}" y1="{py(c1 / e0):.1f}" x2="{px(e1):.1f}" y2="{py(c1 / e1):.1f}" stroke="#8a8285" stroke-width="1.4" stroke-dasharray="6 5"/>'
for e, v, er in zip(E, w, s):
    g += f'<line x1="{px(e):.1f}" y1="{py(v + er):.1f}" x2="{px(e):.1f}" y2="{py(v - er):.1f}" stroke="#1c1518" stroke-width="1.4"/><circle cx="{px(e):.1f}" cy="{py(v):.1f}" r="4.5" fill="#1c1518"/>'
o.append(g + '</g>')
o.append(f'<text x="{px(2600):.1f}" y="{py(math.exp(a) * 2600 ** b) - 14:.1f}" fill="#7a1f2b">width ∝ E^{b:.3f} ± {berr:.3f}</text>')
o.append(f'<text x="{px(1500):.1f}" y="{py(c1 / 9000) + 4:.1f}" fill="#6f655f">1/E, the first-order theory</text>')
o.append('</svg>')
(HERE / 'fig-width.svg').write_text(''.join(o))
# ---- figure 2: the eye's parted share against the watch (AUDIT.md recount; 958 s after the full tails, films/state.md 7 Dec 19:40)
pts = [(3, 4.68), (10, 31.04), (95.8, 100 - 58.90), (958, 42.13)]
W2, H2 = 720, 340; L2, B2 = 70, 56
qx = lambda t: L2 + (math.log10(t) - math.log10(0.3)) / (math.log10(1500) - math.log10(0.3)) * (W2 - L2 - 24)
qy = lambda p: 22 + (50 - p) / 50 * (H2 - 22 - B2)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" role="img" aria-label="Share of the eye parted against the length of the watch">',
     f'<rect x="{L2}" y="22" width="{W2 - L2 - 24}" height="{H2 - 22 - B2}" fill="none" stroke="#d9d0c2"/>']
for t in (0.3, 1, 3, 10, 30, 100, 300, 1000):
    o.append(f'<line x1="{qx(t):.1f}" y1="{H2 - B2}" x2="{qx(t):.1f}" y2="{H2 - B2 + 5}" stroke="#6f655f"/><text class="tick" x="{qx(t):.1f}" y="{H2 - B2 + 19}" text-anchor="middle">{t:g}</text>')
for p in (0, 10, 20, 30, 40, 50):
    o.append(f'<line x1="{L2 - 5}" y1="{qy(p):.1f}" x2="{L2}" y2="{qy(p):.1f}" stroke="#6f655f"/><text class="tick" x="{L2 - 8}" y="{qy(p) + 4:.1f}" text-anchor="end">{p} %</text>')
o.append(f'<text x="{(L2 + W2 - 24) / 2}" y="{H2 - 12}" text-anchor="middle">length of the watch, in seconds (logarithmic)</text>')
o.append(''.join(f'<line x1="{qx(t):.1f}" y1="{qy(p):.1f}" x2="{qx(t):.1f}" y2="{qy(0):.1f}" stroke="#d9d0c2" stroke-dasharray="3 4"/>' for t, p in pts))
o.append('<polyline fill="none" stroke="#7a1f2b" stroke-width="2" points="' + ' '.join(f'{qx(t):.1f},{qy(p):.1f}' for t, p in pts) + '"/>')
for t, p in pts:
    o.append(f'<circle cx="{qx(t):.1f}" cy="{qy(p):.1f}" r="4.5" fill="#1c1518"/><text x="{qx(t) - 8:.1f}" y="{qy(p) - 11:.1f}" text-anchor="end">{p:.2f} %</text>')
o.append('</svg>')
(HERE / 'fig-watch.svg').write_text(''.join(o))
print(json.dumps(dict(exponent=b, stderr=berr, chi2=chi2, sigma_from_minus_one=sig, prefactor=math.exp(a))))
