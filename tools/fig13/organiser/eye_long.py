"""The long-watched eye (section 54 of the Fig. 13 note, organiser thread, 9 December 2026): Figure 54.1, the share of the 823,471
starting points of the straightened eye that have parted, against the time on the watch, to 3900 s.

Input: the survey numbers read from the merged 1024 eye (R2 data/fig13/fractal-time/eye-live/v1/fill1024/eye1024/eye1024-k0009360000.npz,
SHA-256 9bb9ceb2...) by a GitHub Actions job (run 48409984956), stored in R2 as
data/fig13/fractal-time/eye-live/v1/checks/organiser-survey-2026-12-09/survey.json. The job counted, from the stored parting step TS of
every point (TS / 2400 = seconds; -1 = not parted by step 9,360,000 = 3900 s): the parted count at fixed times (key "curve"), a histogram
of the parting times in 60 bins even in ln t from 0.2 s to 3900 s ("hist_edges", "hist"), the counts after 958.3, 2000 and 3000 s
("after"), and a table by energy band ("by_energy": lo, hi, points, parted, parted after 2000 s).

    python3 tools/fig13/organiser/eye_long.py survey.json     # checks, prints the numbers quoted in section 54, writes fig-eyelong.svg

Nothing is recomputed from the pendulum: the figure only adds up the stored counts."""
import json, sys, math, pathlib
HERE = pathlib.Path(__file__).parent
S = json.load(open(sys.argv[1]))
n, tot = S['n'], S['parted_total']
edges, hist = S['hist_edges'], S['hist']
ok = []
def check(name, cond): ok.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name)
check('823,471 starting points, watch to step 9,360,000 (3900 s)', n == 823471 and S['k_end'] == 9360000)
check('merge report: every check true', all(S['eye1024_report']['checks'].values()))
check('histogram has 60 bins from 0.2 s to 3900 s', len(hist) == 60 and abs(edges[0] - 0.2) < 1e-9 and abs(edges[-1] - 3900) < 1e-6)
before = tot - sum(hist)                                    # partings before 0.2 s (the first is at 0.188 s)
check('histogram + partings before 0.2 s = all partings', 0 <= before < 50)
check('the curve at 3900 s equals the parted total', dict(map(tuple, S['curve']))[3900.0] == tot)
check('energy bands add up', sum(b[2] for b in S['by_energy']) == n and sum(b[3] for b in S['by_energy']) == tot)
if not all(ok): sys.exit('a check failed')
pc = lambda k: 100 * k / n
print(f"parted by 3900 s: {tot:,} of {n:,} = {pc(tot):.2f} %; first {S['first_s']:.3f} s, last {S['last_s']:.2f} s")
for t, k in S['curve']: print(f"  by {t:7.1f} s: {k:7,d} = {pc(k):5.2f} %  ({100 * k / tot:5.1f} % of all partings)")
for t, k in S['after'].items(): print(f"  after {t} s: {k:,} = {pc(k):.3f} % of the points")
for lo, hi, m, p, late in S['by_energy']: print(f"  {lo:3.0f}-{hi:3.0f} J: {m:7,d} points, parted {100 * p / m:5.1f} %, after 2000 s {late}")
# Figure 54.1: cumulative share parted, log time axis 0.1 s .. 3900 s, the older watches (958 s, 2000 s) marked
cum = [before]
for h in hist: cum.append(cum[-1] + h)
W, H, L, R, T, B = 640, 300, 64, 24, 20, 48
t0, t1, Q = 0.1, 3900.0, 18.0
x = lambda t: L + (math.log(t) - math.log(t0)) / (math.log(t1) - math.log(t0)) * (W - L - R)
y = lambda q: T + (1 - q / Q) * (H - T - B)
pts = [(edges[0] * 0.999, 0.0)] if before == 0 else [(S['first_s'], 0.0)]
pts += [(e, pc(c)) for e, c in zip(edges, cum)]
svg = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Share of the 823,471 starting points parted, against the time on the watch, 0.1 s to 3900 s" style="width:100%;max-width:{W}px;height:auto;font:12px \'IBM Plex Mono\',monospace">',
       f'<rect x="{L}" y="{T}" width="{W-L-R}" height="{H-T-B}" fill="none" stroke="#bfb2a3"/>']
for t, lab in [(0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1000')]:
    svg.append(f'<line x1="{x(t):.1f}" y1="{H-B}" x2="{x(t):.1f}" y2="{H-B+5}" stroke="#7a6a5e"/><text x="{x(t):.1f}" y="{H-B+19}" text-anchor="middle" fill="#7a6a5e">{lab}</text>')
for q in (0, 5, 10, 15):
    svg.append(f'<text x="{L-8}" y="{y(q)+4:.1f}" text-anchor="end" fill="#7a6a5e">{q} %</text>')
for t, lab, dx, anc in [(958.315, '958 s', -4, 'end'), (2000, '2000 s', 4, 'start')]:   # the two older watches, labels either side
    svg.append(f'<line x1="{x(t):.1f}" y1="{T}" x2="{x(t):.1f}" y2="{H-B}" stroke="#bfb2a3" stroke-dasharray="4 4"/>'
               f'<text x="{x(t)+dx:.1f}" y="{y(4):.1f}" text-anchor="{anc}" fill="#7a6a5e">{lab}</text>')
svg.append(f'<polyline points="{" ".join(f"{x(t):.1f},{y(q):.1f}" for t, q in pts)}" fill="none" stroke="#8c1d2c" stroke-width="2"/>')
svg.append(f'<circle cx="{x(t1):.1f}" cy="{y(pc(tot)):.1f}" r="3" fill="#8c1d2c"/><text x="{x(t1)-6:.1f}" y="{y(pc(tot))-8:.1f}" text-anchor="end" fill="#3b2f2a">{pc(tot):.1f} % at 3900 s</text>')
svg.append(f'<text x="{(L+W-R)/2}" y="{H-8}" text-anchor="middle" fill="#3b2f2a">time on the watch, seconds (logarithmic)</text></svg>')
(HERE / 'fig-eyelong.svg').write_text('\n'.join(svg))
print('wrote', HERE / 'fig-eyelong.svg')
