"""Writes the six Kaggle notebooks of Fig. 13 (consolidation map approved 14 December 2026, notes/fig13/kaggle/consolidation-map.md).

Each notebook is a RECORD of one family of past computations. It holds a table of every job of the family (what it computed, the
machine, the exact code, the old notebook and version, the wall time, where the output lives in R2) and one setting, JOB. With
JOB = None (as saved) the notebook prints the table and computes nothing. Setting JOB to a name in the table fetches that job's
script exactly as it ran (checked by SHA-256 against tools/kaggle/pinned-code/manifest.json), sets the one line its launcher set,
and runs it. Nothing here was ever run by Claude: the six notebooks are written from the records (notes/fig13/kaggle/pins.md).
Usage: python3 build.py   (writes <slug>/<slug>.ipynb and <slug>/kernel-metadata.json beside this file; computes nothing)"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
MAN = json.load(open(os.path.join(REPO, 'tools/kaggle/pinned-code/manifest.json')))['commits']
R = 'data/fig13/fractal-time/runs/kaggle/'
D = 'tools/fig13/kaggle_fractal_deep.py'; SW = 'tools/fig13/kaggle_sweep.py'


def J(name, what, commit, script, machine='GPU T4 x2', set_line=None, old='', wall='', r2='', needs=''):
    return dict(name=name, what=what, commit=commit, script=script, machine=machine, set_line=set_line, old=old, wall=wall, r2=r2, needs=needs)


MASK = 'the start mask the launcher put into MASK_B64 (rebuild it from the stored arrays named in the script header; ' \
       'the exact text Kaggle ran is in R2 under data/fig13/kaggle-archive/ for single-version notebooks)'
FAMILIES = {
 'fig-13-chaos-map': dict(title='Fig 13 · chaos map (mean twin gap)', gpu=True, intro=(
    'The first measure of Fig. 13: for every strike (p1, p2) given to the pendulum hanging still, a twin starts with the upper rod '
    '1e-4 rad further; after every RK4 step the 4-D gap in (theta1, theta2, p1, p2), capped at 1, is added up; the map is the mean.'),
  jobs=[J('cf1', 'whole sheet 3840 x 2160, six nested zooms 1920 x 1080, the eye 3840 x 2160, watch 6.67 s and 26.67 s', 'df16bf76',
          'tools/fig13/kaggle_fractal.py', old='fig-13-chaos-fractal-fine-and-deep v1', wall='8,663 s',
          r2='data/fig13/kaggle-archive/fig-13-chaos-fractal-fine-and-deep/v1/ (copied 14 Dec 2026)'),
        J('rs2', 'ratio study: 41 maps 1280 x 720 (25 natural-unit shapes, 16 SI knobs)', 'b82516d0', 'tools/fig13/kaggle_ratio_study.py',
          old='fig-13-ratio-study-maps v2', wall='6,948 s', r2='data/fig13/ratios/2026-12-03/'),
        J('rs3', 'ratio study: the 56 further maps of the 9 x 9 (mu, lam) grid', 'eb27b0b2', 'tools/fig13/kaggle_ratio_study.py',
          set_line="PART = 'grid9-new'", old='fig-13-ratio-study-maps v3', wall='8,886 s', r2='data/fig13/ratios/2026-12-03/')]),
 'fig-13-parting-time': dict(title='Fig 13 · parting time of the twins', gpu=True, intro=(
    'The parting time t*: the first moment the 4-D gap between pendulum and twin reaches a threshold (0.01, 0.1, 1). Kicks that '
    'have parted stop and leave the GPU. Watches in units of sqrt(l/g) = 0.31944 s: 100, 300, 1000, 3000 units.'),
  jobs=[J('A1', 't* at 0.01, 0.1, 1: sheet 3840 x 2160, six zooms, the eye; watch 100 units', '0da7bb01', 'tools/fig13/kaggle_ratio_study.py',
          old='fig-13-divergence-time-and-ratio-study v1', wall='11,628 s', r2=R + 'A1/'),
        J('A2', 't* and flip time; sheet 1920 x 1080, eye, six zooms', '7f0d7014', 'tools/fig13/kaggle_fractal_time.py',
          old='fig-13-fractal-time v2', wall='9,876 s', r2=R + 'A2/'),
        J('v3', 'checks, E0 against the CPU run, A1 zoom 4 at 3840 x 2160, 300 units', '65cd5c88', D, old='fig-13-fractal-time v3', wall='1,088 s', r2=R + 'v3/'),
        J('v4', 'THE EYE: centre (0, 0), 28.8 x 16.2 kg m^2/s, 3840 x 2160, 300 units', '4c6c5560', D, set_line="VERSION = 'v4'",
          old='fig-13-fractal-time v4', wall='2,897 s', r2=R + 'v4/'),
        J('v5', 'three nested windows on the border of the eye (widths 1, 1/8, 1/64)', 'd31ed5bb', D, set_line="VERSION = 'v5'",
          old='fig-13-fractal-time v5', wall='9,593 s', r2=R + 'v5/'),
        J('t1', 'eye tail: unparted kicks of v4 with a parted kick within 8 pixels, to 3000 units', '0aefb179', D, set_line="VERSION = 't1'",
          old='fig-13-fractal-tail v1', wall='2,376 s', r2=R + 't1/', needs=MASK),
        J('t2', 'border windows 3 and 2, every second unparted kick, to 3000 units', 'e0c0fcec', D, set_line="VERSION = 't2'",
          old='fig-13-fractal-tail v2', wall='5,176 s', r2=R + 't2/', needs=MASK + '; budget_s was 2.6 h in that run'),
        J('s1', 'THE LEAF: the section theta1 = 0 at E = 91.06 J, 3840 x 2160, 1000 units', 'fe597ef8', D, set_line="VERSION = 's1'",
          old='fig-13-fractal-tail v3', wall='2,223 s', r2=R + 's1/'),
        J('f-eye1', 'the eye: first half of the starts never followed past 300 units, to 3000 units', 'c1138052', D, set_line="VERSION = 'f-eye1'",
          old='numakoudsie-fig-13-full-tails-eye1 v1', wall='9,526 s', r2=R + 'f-eye1/', needs=MASK),
        J('f-eye2', 'the eye: second half of those starts', 'c1138052', D, set_line="VERSION = 'f-eye2'",
          old='numakoudsie-fig-13-full-tails-eye2 v1', wall='9,560 s', r2=R + 'f-eye2/', needs=MASK),
        J('merge', 'merges v4, t1, f-eye1, f-eye2 into the full eye t*', 'ee7e74aa', 'tools/fig13/merge_full_tails.py', machine='CPU',
          old='fig-13-full-tails-merge v1', r2='data/fig13/fractal-time/runs/derived/full/', needs='the stored arrays it names (fetched from R2)'),
        J('eyetime1', 'the straightened eye 1536 x 1536 to 600 J, watch 2000 s', 'e7844c6c', 'tools/fig13/eye_time/kaggle_eyetime.py',
          old='fig-13-eye-in-time v1', wall='19,320 s', r2=R + 'eyetime1/', needs='the stored arrays it reuses (script header)')]),
 'fig-13-energy-stack': dict(title='Fig 13 · energy stack (the trees)', gpu=True, intro=(
    'Kicks on whole energy rings: ring E, angle phi on the spin/fold axes, p1 = (11X - sqrt7 Y)/(4 sqrt3), p2 = (5X + sqrt7 Y)/(4 sqrt3) '
    'with X = sqrt(E) cos phi, Y = sqrt(E) sin phi, so that the kinetic energy K(p) = E exactly. Pass A to 300 units, pass B (tail) to 3000.'),
  jobs=[J('r1', 'rings 0..200 J every 0.1 J and 200.5..600 J every 0.5 J, x 2048 angles', '17db60ba', D, set_line="VERSION = 'r1'",
          old='fig-13-fractal-time v7', wall='5,649 s', r2=R + 'r1/'),
        J('z1', 'zoom 1: E 85..135 J x phi 38..58 deg, 1200 x 1920', '4b31e0d2', D, set_line="VERSION = 'z1'", old='fig-13-fractal-tail v6', wall='2,320 s', r2=R + 'z1/'),
        J('z2', 'zoom 2: E 101.67..111.67 J x phi 41.33..45.33 deg, 1920 x 3072', 'b9fe83a3', D, set_line="VERSION = 'z2'", old='fig-13-fractal-tail v7', wall='4,562 s', r2=R + 'z2/'),
        J('z3', 'zoom 3: island edge E 25..36 J x phi 88.5..97.5 deg, every unparted start to 3000 units', 'c354d209', D, set_line="VERSION = 'z3'",
          old='fig-13-fractal-tail v8', wall='4,555 s', r2=R + 'z3/'),
        J('z4', 'zoom 4, ten times finer than z3: E 32.155..33.254 J x phi 94.35..95.25 deg', 'd89b5098', D, set_line="VERSION = 'z4'",
          old='fig-13-fractal-tail v10 (v9 ran the same job)', wall='5,762 s', r2='data/fig13/fractal-time/2026-12-06/kaggle-z4/'),
        J('w1', 'right edge of the 60 degree trunk: E 100..150 J x phi 64.5..67.5 deg', '48086452', D, set_line="VERSION = 'w1'",
          old='fig-13-trunk-edge v1', wall='1,473 s', r2=R + 'trunk-edge-w1/'),
        J('f-r200', 'rings 0..200 J: the starts r1 never followed past 300 units, to 3000 units', 'c1138052', D, set_line="VERSION = 'f-r200'",
          old='fig-13-full-tails-r200 v1', wall='8,748 s', r2=R + 'full-tails-r200/', needs=MASK)]),
 'fig-13-pendulum-shapes': dict(title='Fig 13 · other pendulum shapes (mu, lam)', gpu=True, intro=(
    'The parting-time map for other rods: m2 = mu m1, l2 = lam l1. Kick maps on the spin/fold axes and angle maps (start at rest), '
    't* at threshold 0.1, watch 100 units, step 2h.'),
  jobs=[J('lam48', 'length ratio lam = 1/4..4, 48 frames, mu = 1', '53d7dbc8', SW, set_line="SWEEP = 'lam48'", old='fig-13-fractal-tail v4', wall='5,457 s', r2=R + 'lam48/'),
        J('mu48', 'mass ratio mu = 1/4..4, 48 frames, lam = 1', '53d7dbc8', SW, set_line="SWEEP = 'mu48'", old='fig-13-fractal-time v6', wall='5,263 s', r2=R + 'mu48/'),
        J('one', 'mu = lam = 1 exactly, the frame the films start from', '78d28011', SW, set_line="SWEEP = 'one'", old='fig-13-one v1 (also fig-13-fractal-tail v5)', wall='166 s', r2=R + 'one/'),
        J('cdiag48', 'curve A: mu = lam = s, s = 1/4..4', '355fd6a6', SW, set_line="SWEEP = 'cdiag48'", old='fig-13-curve v1', wall='3,484 s', r2=R + 'cdiag48/'),
        J('canti48', 'curve B: mu = s, lam = 1/s', '355fd6a6', SW, set_line="SWEEP = 'canti48'", old='fig-13-curve-b v1', wall='3,464 s', r2=R + 'canti48/'),
        J('grid17', '17 x 17 (mu, lam) grid, kick maps 480 x 270, end states saved', '816630b2', SW, set_line="SWEEP = 'grid17'",
          old='fig-13-shape-grid v1', wall='~5,440 s', r2=R + 'grid17/ (2.2 GB)')]),
 'fig-13-eye-long-watch': dict(title='Fig 13 · the eye watched to 3900 s', gpu=False, intro=(
    'The endless watch of the eye: every unparted kick continued from a stored checkpoint (pendulum and twin, 8 float64 numbers), '
    'so a longer watch continues instead of restarting.'),
  jobs=[J('kaggle1', 'continues the eye watch from R2 checkpoint k0005040000', '1eb90fad', 'tools/fig13/eye_live/kaggle_watch.py', machine='CPU',
          old='fig-13-eye-watch-to-7200 v1', wall='~39,600 s', r2='data/fig13/fractal-time/eye-live/v1/', needs='the checkpoint in R2 (script header)'),
        J('fill', 'fills the 1024 eye lattice', '1b6fe7ac', 'tools/fig13/eye_live/kaggle_fill.py', machine='GPU (a T4 was given)',
          old='fig-13-eye-fill-1024 v1, v2', wall='~5 s (stopped)', r2='none', needs='the stored lattice (script header)')]),
 'fig-13-islands': dict(title='Fig 13 · islands at 40 J (sections, Lyapunov, control)', gpu=False, intro=(
    'The regular islands at 40 J: Poincare sections, Lyapunov exponents, the curvature of the Jacobi metric, transfer between islands, '
    'and the data of the island films. All on Kaggle CPU.'),
  jobs=[J('topology', 'Poincare section at 40 J, Lyapunov, Jacobi-metric curvature', 'b76d7661', 'tools/fig13/kaggle_topology.py', machine='CPU',
          old='fig-13-topology v3', r2='data/fig13/fractal-time/2026-12-06/topology-40J/'),
        J('control', 'transfer between islands at 40 J, step h = 0.05/60 s', '18328e71', 'tools/fig13/kaggle_control.py', machine='CPU',
          old='fig-13-control v4', r2='data/fig13/fractal-time/2026-12-07/control-v4/'),
        J('islands-film-data', 'algebra checks, Brioschi curvature, fans, Floquet multipliers', '17a97586', 'tools/fig13/kaggle_islands_film_data.py', machine='CPU',
          old='fig-13-islands-film-data v4', r2='data/fig13/fractal-time/2026-12-08/islands-film-data-v4/'),
        J('film-combined-data', 'leaf mirror and islands analysis from the s1 sheet', '5e3487c1', 'tools/fig13/film_combined_data.py', machine='CPU',
          old='fig-13-film-combined-data v1', r2='data/fig13/fractal-time/runs/film-combined-data/', needs='the s1 arrays (script header)'),
        J('film-data-refresh', 'film data of the full eye (watch, strobe, wall, combined)', '8b73002b', 'tools/fig13/film_data_refresh.py', machine='CPU',
          old='fig-13-film-data-refresh v1', r2='data/fig13/fractal-time/runs/film-data-full-eye/', needs='the merged eye arrays (script header)')]),
}


def source_of(commit, script):
    for full, e in MAN.items():
        if full.startswith(commit) and script in e['files']:
            f = e['files'][script]; how = f['from']
            path = script if how == 'latest' else f'tools/kaggle/pinned-code/{commit[:7]}/{script}' if how == 'archive' else how.split(' ', 1)[1]
            return path, f['sha256']
    raise SystemExit(f'{commit} {script}: not in tools/kaggle/pinned-code/manifest.json')


CODE = r'''import json, hashlib, re, urllib.request
if JOB is None:
    print("JOB = None: this notebook is a record. Nothing is computed.")
    for name, j in JOBS.items(): print(f"{name:20s} {j['machine']:12s} {j['commit']}  {j['what']}")
else:
    j = JOBS[JOB]
    if j["needs"]: print("This job needs:", j["needs"])
    src = urllib.request.urlopen(f"https://raw.githubusercontent.com/Numa1997/SiteTest/main/{j['path']}").read()
    assert hashlib.sha256(src).hexdigest() == j["sha256"], "the fetched script is not the one that ran; read tools/kaggle/pinned-code/manifest.json"
    src = src.decode()
    if j["set_line"]:
        key = j["set_line"].split(" = ")[0]
        src = re.sub(rf"^{key} = .*$", j["set_line"], src, count=1, flags=re.M)
    print(f"running {JOB}: {j['script']} at {j['commit']}" + (f", {j['set_line']}" if j["set_line"] else ""))
    exec(compile(src, j["script"], "exec"), {"__name__": "__main__"})
'''


def build(slug, fam):
    jobs = {}
    rows = ['| job | computed | machine | code (Numa1997/SiteTest) | old notebook | wall time | output in R2 |', '|---|---|---|---|---|---|---|']
    for j in fam['jobs']:
        path, sha = source_of(j['commit'], j['script'])
        jobs[j['name']] = dict(j, path=path, sha256=sha)
        rows.append(f"| {j['name']} | {j['what']} | {j['machine']} | `{j['script']}` at `{j['commit']}`"
                    f"{' with ' + chr(96) + j['set_line'] + chr(96) if j['set_line'] else ''} | {j['old']} | {j['wall']} | `{j['r2']}` |")
    intro = (f"# {fam['title']}\n\nPhyein Usul, Fig. 13, <https://phyeinusul.com/>. {fam['intro']}\n\n" + '\n'.join(rows) +
             "\n\nThis notebook is a record. As saved, `JOB = None`: it prints this table and computes nothing. To repeat one job, set `JOB` "
             "to its name: the script is fetched exactly as it ran (SHA-256 checked), the one line its launcher set is set again, and it runs. "
             "How each run was tied to its commit: `notes/fig13/kaggle/pins.md`. Software of every logged run: numba 0.61.2, numpy 2.1.3, "
             "python 3.13.16, two Tesla T4.")
    cfg = "JOB = None   # a job name from the table repeats that job; None prints the table and computes nothing\n"
    cfg += "JOBS = " + json.dumps(jobs, indent=1, ensure_ascii=False) + "\n"
    def cell(kind, src, i):
        c = dict(cell_type=kind, metadata={}, source=src, id=f'c{i}')
        if kind == 'code': c.update(execution_count=None, outputs=[])
        return c
    nb = dict(cells=[cell('markdown', intro, 0), cell('code', cfg, 1), cell('code', CODE, 2)], nbformat=4, nbformat_minor=5,
              metadata=dict(kernelspec=dict(display_name='Python 3', language='python', name='python3'), language_info=dict(name='python')))
    out = os.path.join(HERE, slug); os.makedirs(out, exist_ok=True)
    json.dump(nb, open(os.path.join(out, slug + '.ipynb'), 'w'), indent=1, ensure_ascii=False)
    json.dump(dict(id=f'numakoudsie/{slug}', title=fam['title'], code_file=slug + '.ipynb', language='python', kernel_type='notebook',
                   is_private=True, enable_gpu=fam['gpu'], enable_internet=True, dataset_sources=[], competition_sources=[], kernel_sources=[]),
              open(os.path.join(out, 'kernel-metadata.json'), 'w'), indent=1, ensure_ascii=False)
    print('wrote', slug, len(jobs), 'jobs')


if __name__ == '__main__':
    for slug, fam in FAMILIES.items(): build(slug, fam)
