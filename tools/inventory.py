#!/usr/bin/env python3
"""Every file in the repository, one line each: its size, what it is, and the page of docs/ that explains it.

Run from anywhere inside the repository:
    python3 tools/inventory.py           writes docs/files.md
    python3 tools/inventory.py --check   writes nothing; exits 1 if a file has no description here
                                         or if docs/files.md is not what this script would write now

How it works: it asks git for the list of files (tracked, plus new files that are not ignored), gives each file
the description of the first rule below whose pattern matches its path, and writes one table per folder.
A file that matches no rule is an error: add a rule (and, if it is a new kind of file, a page in docs/) before
committing. Titles of simulations come from public/scripts/catalog.js and the walkthrough keys from the pages'
data-walk attributes, so a new simulation is described as soon as it is registered there.
Standard library only (Python 3.8 or newer)."""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = 'docs/files.md'


def files():
    out = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
                         cwd=ROOT, check=True, capture_output=True).stdout.decode('utf-8')
    return sorted({p for p in out.split('\0') if p and os.path.isfile(os.path.join(ROOT, p))})


def read(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        return f.read()


def catalog():
    """Fig. number, id and title of each simulation page, read from the registry."""
    src = read('public/scripts/catalog.js')
    src = src[src.index('window.SIMULATIONS'):]  # skip SIM_FIELDS, whose one-line entries also start with id:
    sims = {}
    for block in re.findall(r'\{\s*id:\s*\'[^\']+\'.*?\n\s{8}\}', src, re.S):
        get = lambda key: re.search(key + r":\s*'([^']*)'", block)
        fig = re.search(r'fig:\s*(\d+)', block)
        if get('id') and fig and get('title') and get('file'):
            sims['public/' + get('file').group(1)] = (int(fig.group(1)), get('id').group(1), get('title').group(1))
    return sims


def walk_keys(sims):
    """Walkthrough key → (fig, title), from data-walk="…" in each simulation page."""
    keys = {}
    for page, (fig, _, title) in sims.items():
        m = re.search(r'data-walk="([a-z0-9-]+)"', read(page))
        if m:
            keys[m.group(1)] = (fig, title)
    return keys


def heading(path):
    for line in read(path).splitlines():
        if line.startswith('# '):
            return line[2:].strip()
    return 'Documentation page'


SIMS = catalog()
BY_ID = {sid: (fig, title) for _, (fig, sid, title) in SIMS.items()}
WALKS = walk_keys(SIMS)


def sim_doc(fig, sid):
    return 'docs/simulations/fig%02d-%s.md' % (fig, sid)


# (pattern, description, doc). The first matching pattern wins. A description may be a function of the regex match.
RULES = [
    (r'tools/fig13/film_watch_data\.py', 'Fig. 13 parting time: data of the film The watch runs: eye, wall and floor t* with their colours, one start per pixel, the two example kicks, lit shares, read back.', 'docs/simulations/fig13-fractal-time.md'),
    (r'public/simulations/fig13/eye-live\.html', 'Fig. 13 parting time: the endless eye watch played as a stream: replays the eye from the parting stream in R2 (tools/fig13/eye_live/live.py), each pixel lit at its parting time in scale v2, at the compute rate and a buffer behind the frontier.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/film14_v2/paint\.py', 'Fig. 13 Film 14 on scale v2: recolours every picture of the combined film from the stored parting times with the frozen scale v2, after proving the old colours are the old scale of the same times; reads each new picture back.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/film14_v2/render\.cjs', 'Fig. 13 Film 14 on scale v2: renders one range of frames of the combined film in headless Chromium, refuses if a film check fails, and pipes the frames into ffmpeg as one MP4 segment.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/film14_v2/run\.sh', 'Fig. 13 Film 14 on scale v2: the whole render in parallel browsers (render.cjs per range), segments joined into one MP4, with a progress bar.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/engine\.py', 'Fig. 13 endless eye watch: the engine. Follows 205,892 kicks of the straightened eye and their twins without end (RK4 at 0.42 ms with energy projection), a read-only checkpoint every 100 s, pictures, pause and resume from the newest checkpoint whose SHA-256 matches.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/dp_kernel\.c', 'Fig. 13 endless eye watch: the C kernel (RK4, vector sin and cos, OpenMP) that advances pendulum and twin, records the gap crossings 1e-3, 1e-2, 1e-1 and projects onto the energy surface.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/phys\.py', 'Fig. 13 endless eye watch: constants, the straightening matrix, the kick grid, energy, growth ratio (chaos or shear) and the loader that compiles dp_kernel.c.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/checks\.py', 'Fig. 13 endless eye watch: the six error tests run before the launch (against the stored run, fast against exact kernel, step halving, energy, time reversal, resume).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/picture\.py', 'Fig. 13 endless eye watch: one portrait picture at a clock time, on the frozen scale v2, shear partings blue-grey, the after-2000 s panel, the scale bar and its formula.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/ensure\.sh', 'Fig. 13 endless eye watch: after a container restart, starts engine.py (resumes from the newest checkpoint) and live.py again if they are not running, unless RUN/PAUSE exists.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/analyse2000\.py', 'Fig. 13 endless eye watch: at a checkpoint, the partings by energy band (chaos, shear, between) and the shear-onset forecast for the points still together, if their gaps keep growing in a straight line.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/live\.py', 'Fig. 13 endless eye watch: the live side, in its own process: turns each pair of checkpoints into a chunk of the parting stream (pixel, parting step, class) and the numbers of each picture, and sends them to R2.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/transit\.py', 'Fig. 13 eye watch: sends local files, or the output of a finished Kaggle run, to R2 through a temporary transit branch and its workflow; each key once.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/transit_act\.py', 'Fig. 13 eye watch: the step inside the transit workflow: stores the listed files, or downloads the Kaggle output and stores what its land.json names, SHA-256 checked.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/kaggle_watch\.py', 'Fig. 13 eye watch: the Kaggle CPU script: code at a pinned commit, setup and checkpoint from R2, the engine to the stop time, the stream, and land.json for the landing.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/kaggle_launch\.py', 'Fig. 13 eye watch: builds the Kaggle script from kaggle_watch.py and the save request (CPU only, internet on, private).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill\.py', 'Fig. 13 eye watch, 1024 fill: the shared 1024 lattice (the 512 points at even row and column, bit for bit) and the integrator of dp_kernel.c compiled by numba for GPU and processor.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/kaggle_fill\.py', 'Fig. 13 eye watch, 1024 fill: the Kaggle GPU script (strong 64-bit card only; test on 500 known points; fills the new points to the CPU run\u2019s last step; land.json).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_launch\.py', 'Fig. 13 eye watch, 1024 fill: builds the Kaggle GPU script from kaggle_fill.py and the save request.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_shard\.py', 'Fig. 13 eye watch, 1024 fill on GitHub runners: one shard of the new points with the C kernel, or the 500-point test.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_gather\.py', 'Fig. 13 eye watch, 1024 fill on GitHub runners: joins the shards into engine-format checkpoints and runs the merge.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_store\.py', 'Fig. 13 eye watch, 1024 fill on GitHub runners: stores the gathered files, log and timing in R2 once and writes the landing list.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_inputs\.sh', 'Fig. 13 eye watch, 1024 fill on GitHub runners: fetches the 512 setup and checkpoint from R2 with SHA-256 checks.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_workflow\.yml', 'Fig. 13 eye watch, 1024 fill on GitHub runners: template of the temporary workflow (test, shards, gather and store).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_gh_launch\.py', 'Fig. 13 eye watch, 1024 fill on GitHub runners: makes and pushes the branch that starts the workflow.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/stream1024\.py', 'Fig. 13 eye watch: turns the merged 1024 eye into the live player\'s 1024 parting stream (stream1024/ in R2).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/lyap_check\.py', 'Fig. 13 eye watch: Lyapunov exponents of random points per class (shear, chaos, never parted) to test the shear label.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/fill_merge\.py', 'Fig. 13 eye watch, 1024 fill: joins a 512 checkpoint and a fill checkpoint of the same step into one 1024 eye, with checks and the list of differing test points.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/eye_live/store\.py', 'Fig. 13 endless eye watch: sends checkpoints, pictures and logs to R2 through a temporary transit branch and its workflow; never overwrites a key.', 'docs/simulations/fig13-fractal-time.md'),
    (r'public/simulations/fig13/shapes\.html', 'Fig. 13 station #shapes of the Fig. 13 page (moved from tools/fig13/gift/ on 7 December 2026; reads each curve from its R2 folder; curve B, canti48, switches on once stored): change the pendulum\'s shape with two free bars, mu and lam, or a draggable (mu, lam) square: the stored kick map of the nearest of 192 computed shapes (sweeps lam48, mu48, cdiag48, canti48), and the 17 x 17 grid (477 shapes in all), on colour scale v2 (R2 sweeps-v2/, bar from the scale JSON in R2): WebGL, a weighted cross-fade of the four nearest computed maps while a bar moves (captioned as a blend), a glide to the nearest computed shape and its stored map at rest; colour bar with real times.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/paint_sweep_frames\.py', 'Fig. 13 parting time: paints the kick maps of a shape sweep on the fixed warm scale with read-back proof, for the slider page; runs on Kaggle CPU.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/sweep_film_job\.py', 'Fig. 13 parting time: makes the smooth sweep films (with the pendulum drawn) on Kaggle CPU, fetching the house fonts from the live site.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/book3d\.html', 'Fig. 13 parting time: 3-D viewer the reader turns and zooms: the book (wall and floor in theta2, p2, E) and the bowl (every kick at its energy), from stored t* only, with a watch slider and a click-to-pin probe (three.js 0.128.0).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-watch-wall\.html', 'Fig. 13 parting time: film source: One kick, one map, one book (the watch, strobe and wall films joined in iframes, corrected captions, new scenes; 41 scenes, 60 fps).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/tree_edges/.*', 'Fig. 13 parting time: the edges of the Christmas tree (CPU and long-watch runs, Lyapunov and window analyses, plots); handoff in notes/fig13/tree-edges/HANDOFF.md.', 'docs/simulations/fig13-fractal-time.md'),
    (r'media/fig13-films/.*', 'Fig. 13 films: README listing every film with its R2 link and index (no MP4 kept in git; .gitignore keeps them out).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/swing\.html', 'Fig. 13 parting time: film source: A swing you can\'t predict (Film C, for a viewer with no physics: six films joined in iframes, own captions and overlays; 50 scenes, 544 s, 30 fps).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/film_combined_data\.py', "Fig. 13 parting time: data of the combined film's new scenes from the stored leaf (shares on lines beside the middle, mirror share, islands crossing it); runs on Kaggle CPU.", 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_combined_launch\.py', 'Fig. 13 parting time: writes the Kaggle CPU render request of the combined film (pages, fonts, R2 assets of the three films; draft = stills only).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_cpu_launch\.py', 'Fig. 13 parting time: wraps one data script into a Kaggle CPU notebook whose inputs are fetched from R2 and checked by SHA-256.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/film_data_refresh\.py', "Fig. 13 parting time: rebuilds the watch, strobe and wall films' data and the combined film's data from the merged full-tail arrays; runs on Kaggle CPU.", 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/merge_full_tails\.py', 'Fig. 13 parting time: merges the full-tail runs into eye and ring arrays in which every start not parted is watched 958 s, refusing on any overlap or earlier colour; runs on Kaggle CPU.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_tails_launch\.py', 'Fig. 13 parting time: builds the mask of starts never watched past 300 units (eye, rings 0-200 J) and the Kaggle GPU request that follows them to 3000 units.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-watch\.html', 'Fig. 13 parting time: film source: The watch runs (a clock hand lights each kick when its twins part; 17 scenes, 60 fps).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/grid17/act\.py', 'Fig. 13 shape grid: landing step of the Kaggle grid run (fetch, check, store in R2; store painted maps), run by land.yml on a transit branch.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/grid17/land\.yml', 'Fig. 13 shape grid: temporary workflow for transit branches film-transit-grid17-* (never on main), runs act.py with the Kaggle and R2 secrets.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/shape_previews\.py', 'Fig. 13 parting time: makes the small moving copies (WebP 640 x 360; 320 x 180 for the 17 x 17 grid) of the shape-slider kick maps and their R2 index, with the colour error of each against the stored PNG.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/film_shapes_data\.py', 'Fig. 13 parting time: data and checks of the film One pendulum, many shapes (frames from the lambda and mu sweeps).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/film_sheet_data\.py', 'Fig. 13 parting time: data and checks of the film One line of a larger picture (the leaf).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/film_strobe_data\.py', 'Fig. 13 parting time: data of the film The strobe: leaf and eye pictures averaged in linear light, read back, and the probe steps.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/fractal_deep_post\.py', 'Fig. 13 parting time: after the deep Kaggle runs: download, merge the 3000-unit tails, store, paint with read-back.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_fractal_deep\.py', 'Fig. 13 parting time: the main Kaggle GPU kernel of the parting-time work: maps, border windows, energy rings, the leaf (sheet), tails to 3000 units, versions z1-z4 (float64, GPU checked against the processor).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_fractal_time\.py', 'Fig. 13 parting time: Kaggle kernel of run A2: parting time t* and the flip time on the map, the eye and six zooms.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_sweep\.py', 'Fig. 13 parting time: Kaggle kernel of the shape sweeps (lam48, mu48, cdiag48, canti48, the 17 x 17 grid grid17, one): kick and angle maps for each mass or length ratio.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_film_launch\.py', 'Fig. 13 parting time: packs a film page and its data into a Kaggle CPU notebook that renders it.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_film_render\.py', 'Fig. 13 parting time: the Kaggle CPU notebook body: Playwright and Chromium render a film page to MP4 and run its checks.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/live_data\.py', 'Fig. 13 parting time: tiles of the stored 64-bit parting times (to 958 s) for the live page gift/fractal-live.html.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/measure_fractal_deep\.py', 'Fig. 13 parting time: painter and measures of the deep runs, from stored arrays only (integrates nothing).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/one_compare\.py', 'Fig. 13 parting time: run one on Kaggle against its CPU copy, start by start.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/paint_fractal_deep\.py', 'Fig. 13 parting time: paints the deep runs; the 3 December viridis scale, several kicks per pixel averaged in linear light (superseded by watch_scale.py).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/render_fractal_time\.py', 'Fig. 13 parting time: paints and measures the divergence-time maps of run A2 (kaggle_fractal_time.py), one PNG per window with a colour bar.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/sweep_film\.py', 'Fig. 13 parting time: a smooth film of a sweep (lam48 or mu48), 60 fps, cross-fades between stored maps in linear light, labelled as such.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/sweep_post\.py', 'Fig. 13 parting time: after the sweeps: download, check, store in R2, paint with read-back, MP4, 3-D stack.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/sweep_shape1\.py', 'Fig. 13 parting time: the published machine (mu = lam = 1) on the sweeps grids, on the processor.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/wall_data\.py', 'Fig. 13 parting time: the wall (kick map with energy up, run r1), the morph points, and the checks leaf vs wall, mirror, eye on wall.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/wall_figure\.py', 'Fig. 13 parting time: the still figure: how the kick map sits in the book of leaves (panels A-D, PyVista 3-D).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/watch_scale\.py', 'Fig. 13 parting time: the colour scales of the parting-time pictures: warm OKLCH, even in log t*, dark red 0.3 s to pale yellow 958 s; and scale yr (8 December 2026): yellow 0.3 s, light red 1.4 s, red 19 s, dark red 10 000 s; black not parted.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/shape_paint\.py', 'Fig. 13 parting time: repaints the 477 shape-slider kick maps on a frozen colour scale JSON (knots + 1024 colours; scale v2 live) from the stored t* arrays, reads each back, makes the small copies and the R2 indexes <name>*.json.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/shape_yr\.py', 'Fig. 13 parting time: repaints the 477 shape-slider kick maps on scale yr from the stored t* arrays, reads each back, makes the small copies and the R2 indexes sweeps-yr*.json.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/watch_viewer\.py', 'Fig. 13 parting time: slider viewers of the border windows at six watches, with pixel read-back.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/\.gitignore', "Fig. 13 parting time: keeps the films' data links (fractal-live, shapes, strobe, wall), which point to session scratch folders, out of git.", 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/crowds\.html', 'Fig. 13 parting time: film source: two crowds of kicks at one energy, calm and wild.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/crowds\.json', 'Fig. 13 parting time: data of the crowds film, written by crowds_data.py.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/crowds_data\.py', 'Fig. 13 parting time: integrates the two crowds of the crowds film (240 kicks each at 40 J).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/dome\.html', 'Fig. 13 parting time: film source: the energy dome, where motion energy and height trade.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/ellipse\.html', 'Fig. 13 parting time: film source: the momentum ellipse is not fixed.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/ruler\.html', 'Fig. 13 parting time: film source: A ruler for the pendulum (the ellipse, dome and islands films in one story of 40 scenes, algebra computed on screen, the Jacobi metric worked through; data islands_combined.json).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/islands-combined\.html', 'Fig. 13 parting time: film source: One pendulum, one ruler (the ellipse, dome and islands films combined and corrected, with the Jacobi metric; 23 scenes; data islands_combined.json from kaggle_islands_film_data.py).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/islands\.html', 'Fig. 13 parting time: film source: Islands in a sea (superseded by islands-combined.html; its known errors are listed at its top).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_topology\.py', 'Fig. 13 parting time: Kaggle CPU kernel: at 40 J the strobe section of 290 motions, their twin rates, the Jacobi-metric curvature and the geodesic check (run fig-13-topology).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_control\.py', 'Fig. 13 parting time: Kaggle CPU kernel: carries the pendulum from the top island to the bottom one at 40 J with two energy-keeping strobe kicks, and checks that it stays (run fig-13-control).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/kaggle_islands_film_data\.py', 'Fig. 13 parting time: Kaggle CPU kernel: every number of the film One pendulum, one ruler from one stored source, with 31 checks (run fig-13-islands-film-data).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/trajectory\.html', 'Fig. 13 parting time: film source: What a trajectory is (the machine, four numbers, energy, the dome, calm vs wild).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-live\.html', 'Fig. 13 parting time: live page prototype: the stored parting-time map to 958 s plus a live WebGPU zoom, probe and proof (not on the site).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-shapes\.html', 'Fig. 13 parting time: film source: One pendulum, many shapes.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-sheet\.html', 'Fig. 13 parting time: film source: One line of a larger picture (the leaf).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-strobe\.html', 'Fig. 13 parting time: film source: The strobe (how a Poincare section is made).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-time\.html', 'Fig. 13 parting time: film source: How long until the twins part?.', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/fractal-wall\.html', 'Fig. 13 parting time: film source: The wall and the floor (kick map and leaf in one space).', 'docs/simulations/fig13-fractal-time.md'),
    (r'tools/fig13/gift/render_film_fps\.cjs', 'Fig. 13 parting time: renders a film page frame by frame at a chosen frame rate (copy of the explainer-film render script with --fps).', 'docs/simulations/fig13-fractal-time.md'),
    (r'public/simulations/living-scenes\.html', 'Fig. 17 · Living Scenes: the thirteen scenes of bg-scenes.js one at a time, their knobs and stored readouts, and the lecture note (section 2: the spinners).', 'docs/simulations/fig17-living-scenes.md'),
    (r'tools/sims/spinners\.py', 'Reference model of the spinners (home page band, scenes.html S4, Fig. 17): 648 overdamped rotors pulled by a wandering rotating field and their neighbours, twelve stored runs, the Adler and locking-radius checks.', 'docs/kaggle-sims.md'),
    (r'package-lock\.json', 'Pins the exact versions of the build tools (Vite and its dependencies, 141 packages), since 20 November 2026.', 'docs/method/rebuild.md'),
    (r'tools/kaggle/pinned-code/manifest\.json', 'For each of the 37 commits that a Kaggle notebook or a data index names: every solver file with its SHA-256 and where its exact bytes are kept.', 'docs/method/rebuild.md'),
    (r'tools/kaggle/pinned-code/([0-9a-f]{7})/(.+)', lambda m: 'Solver file exactly as it was at commit ' + m.group(1) + ' (' + m.group(2).rsplit('/', 1)[-1] + '), kept so the stored runs can be recomputed without the git history.', 'docs/method/rebuild.md'),
    (r'notes/history-removal/STATE\.md', 'State of the work of 20 November 2026: documenting how the site was built, then removing the history.', 'docs/method/rebuild.md'),
    (r'public/scripts/cart16-view\.js', "Fig. 16: Cart16View, the four-wheel cart drawn on Fig. 12's StoutView2 (its camera and glass); the deck's pose from stored data.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'public/scripts/guinness16-play\.js', "Fig. 16: the player; Fig. 12's best stored ride and the new cart's on one clock, SHA-256 checked, the comparison table from both indexes.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'public/data/fig16/(\d{4}-\d\d-\d\d)/index-16\.json', 'Fig. 16 data generated on Kaggle: the notebook, version, commit, design, and per ride its file, size, SHA-256 and measured numbers.', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'public/data/fig16/(\d{4}-\d\d-\d\d)/\w+\.json', "Fig. 16 data generated on Kaggle: one stored ride in Fig. 12's format plus the four-wheel cart's pose and control signals.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/cart4\.py', 'Fig. 16: the four-wheel cart, deck pitch and heave, and its control system (LQR, road preview, Kalman filter), JAX float64.', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/modal4\.py', "Fig. 16: the cart with the few-mode stout, used in the notebook to choose the controller's weighting.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/run16\.py', "Fig. 16: the Kaggle run: rest guard, design step, rides with Fig. 12's fluid solver unchanged; books per frame.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/nb_cell\.py', 'Fig. 16: the Kaggle notebook cell (files fetched at a pinned commit).', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'public/scripts/pint3d-view\.js', "Figs. 12 and 16: the 3D close-up of the pint (three.js module): the stored stout surface, head, drops and lumps of one stored picture, riding with the glass.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/check_pint3d\.cjs', 'Fig. 16: three-way check of the 3D close-up in Chromium (stored value, projection, pixel read back).', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/modes16\.py', "Fig. 16: the uncontrolled cart's natural modes from its linear model and the wheelbase filter (Kaggle CPU).", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/publish16\.py', "Fig. 16: on Kaggle's CPU, packs a GPU run's rides, measures the note's numbers and builds the page (nothing runs outside Kaggle).", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig12/kaggle/damping_grid\.py', "Fig. 12's solver: the method's numerical damping at 1.5 and 1.0 mm, a free swing without friction or head (Kaggle GPU).", 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig16/kaggle/diag16\.py', "Fig. 16: diagnostics on Kaggle's CPU, control on and off, variants of the stout's push.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/diag_burst\.py', "Fig. 16: on Kaggle's CPU, decodes a packed ride, recomputes the level probes from the stored surface and lists the columns behind each jump (audit M3).", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/panel16_check\.py', "Fig. 16: on Kaggle's CPU, builds the page and proves its data panel in headless Chromium: stored value, formula, read-back; the pointer rules; screenshots.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/frames_check\.py', "Fig. 16: on a Kaggle GPU machine, measures the frame times of the two pages with the 3D close-up in headless Chromium, naming the WebGL renderer it really gets.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/spill_shots\.py', "Fig. 16 page: pictures of the spill (both carts) at chosen ride times, in headless Chromium on Kaggle's CPU.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/family_shots\.py', "The three pages of the pint of Guinness: screenshots of the strip that says which figure each page is, at 1440 and 390 px, in headless Chromium on Kaggle's CPU.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/kaggle/pack16\.py', "Fig. 16: packs a Kaggle ride into the page's format (no computation).", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/build_page\.py', 'Fig. 16: builds the page from its source, every number filled from the stored data; --check.', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/(rides|slosh_model|spill|validate|fit|gamma_check|holder|sweep|concepts|show_concepts|cart16)\.py', "Fig. 16 design study (before the GPU run): decoding Fig. 12's rides, the few-mode stout fitted and validated, the head's spill rule, the early concept studies.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/fig16/\w+\.json', 'Fig. 16 design study: stored results (fit, validation, sweep, concepts).', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'notes/fig16/.+', 'Fig. 16 working notes: brief, state, model, concepts, prototypes, run summary, page source.', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'notes/guinness-rebuild/.+', 'Rebuild of the two Guinness figures (12 and 16): the chat state and the physics audit with every finding, fix and correction.', 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'notes/guinness-merge/.+', "The three pages of the pint of Guinness: the owner's order to tell them apart and the plan (nothing removed).", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'notes/spill/.+\.md', "The continuous spill model (stout stays liquid over the rim, down the glass, onto the cart): its state and its handoff of 18 November 2026.", 'docs/simulations/fig16-guinness-cart-control.md'),
    (r'tools/spill/(smoke_cpu|rest_diag|drag_check)\.py', "The continuous spill model: its Kaggle CPU checks (pint at rest and a hard shove; the rest diagnostic; air drag against the textbook law).", 'docs/simulations/fig16-guinness-cart-control.md'),
    # the repository's own files (not part of the app)
    (r'public/scenes\.html', 'The scenes page: every living scene of the site on its own, with what it shows, what drives it and its numbers to change.', 'docs/scripts/bg-scenes.md'),
    (r'README\.md', 'Start here: what the project is, how the files fit together, where each one is explained.', 'README.md'),
    (r'docs/files\.md', 'This list. Written by tools/inventory.py; do not edit by hand.', 'docs/files.md'),
    (r'docs/.+\.md', lambda m: 'Documentation: ' + heading(m.group(0)) + '.', None),
    (r'\.gitignore', 'Files git leaves out: Python caches, node_modules, build output.', 'docs/files.md'),
    (r'\.nojekyll', 'Empty on purpose: tells the GitHub Pages backup to publish the files as they are, without Jekyll (Jekyll failed on template-like text in notes from 25 November 2026).', 'docs/usul.md'),
    (r'notes/security/00-state\.md', 'State of the session that guarded the site and its Cloudflare bill (7 December 2026): what is billable, the flood limit on /r2/ and /rel/, what is left for the dashboard.', 'docs/security.md'),
    (r'notes/home/scenes-fix-(state|handoff)\.md', lambda m: {'state': 'State of the session that fixed the home page scenes (23 November 2026): rules, decisions, progress.', 'handoff': "The user's handoff for fixing the home page scenes: what was added, what was wrong, the steps."}[m.group(1)], 'docs/scripts/bg-scenes.md'),
    (r'notes/home/scenes/(before|after)/counts\.json', lambda m: 'Forest counts (trees, grown, clouds) read from the home page over 60 s at three widths, ' + m.group(1) + ' the fix of 23 November 2026.', 'docs/scripts/bg-scenes.md'),
    (r'notes/home/scenes/(cost)\.cjs', 'Measures what one frame of a scene costs to draw (mean and worst milliseconds inside its draw()), on the live site or a local build.', 'docs/scripts/bg-scenes.md'),
    (r'notes/home/scenes/sheet\.py', 'Tiles the two top corners of the filmed home page over time into one sheet, to look at the sky through a year.', 'docs/scripts/bg-scenes.md'),
    (r'notes/home/sky-wind-state\.md', 'State of the session that gave the forest its ten kinds of cloud and the right margin its paper globes in a wind (25 November 2026).', 'docs/scripts/bg-scenes.md'),
    (r'tools/sims/windpend\.py', 'Reference model of the paper globes on threads in a wind with a Kármán vortex street (the right margin of the home page and scenes.html S3): the wind field and its streamlines, drag and the push of accelerating air, one settled period, checks.', 'docs/kaggle-sims.md'),
    (r'notes/scenes17/(state\.md|page\.cjs|figs\.py|shots/.+)', lambda m: {'state.md': 'State of the Fig. 17 work (Living Scenes, from 26 November 2026): the ask, decisions, scene order, what is live and what is left.', 'page.cjs': 'Fig. 17 browser check: errors, sideways scroll, every scene drawn (alpha first), readouts, at 1600 and 390 px and with reduced motion.', 'figs.py': 'Fig. 17 section 2: plots the three SVG figures of the spinners note from the formulas and the stored spinners.json.'}.get(m.group(1), 'Fig. 17 screenshots from the browser check: the stage, the scenes page box, the note and its figures.'), 'docs/simulations/fig17-living-scenes.md'),
    (r'notes/home/scenes/(film|rails|each|check)\.cjs', lambda m: {'film': 'Films the home page scenes over 60 s at 1920, 1600 and 1100 px and reads the forest\'s counts (trees, grown, clouds) from the page.', 'rails': 'Films the right margin of the home page (the globes in the wind) after scrolling.', 'each': 'Screenshots every scene of scenes.html after it has run in view.', 'check': 'Page errors, sideways scroll and reduced motion on every page with scenes, at 1920, 1600, 1100 and 390 px.'}[m.group(1)], 'docs/scripts/bg-scenes.md'),
    (r'notes/home/(measure|longlines|sections)\.cjs', 'Browser measurements of the home page: index size, column widths, characters per line, section screenshots.', 'docs/styles.md'),
    (r'tools/perf/(serve|measure|tabs|interact|trace|loadtrace|margin|foldtap|clockcheck|film|addresses)\.cjs', lambda m: {'serve': 'A local server that answers like Cloudflare does for phyeinusul.com (Brotli, _headers, no ETag on HTML, .html -> 307), for before-and-after measurements.', 'measure': 'Page loads on a throttled phone (Slow 4G or 4G, CPU 4x): LCP, CLS, blocking time, bytes, a repeat visit; the median of several runs.', 'tabs': 'The study pages with tabs: time until the first tab is drawn, each tab switch, a repeat visit.', 'interact': 'Clicks a reader makes (page to page, Solve, data panel, folds, study tabs), timed by the Event Timing API.', 'trace': 'What fills the main thread while a page sits idle, at the top or scrolled down: trace totals, forced layouts, JS self time.', 'loadtrace': 'The long parse, layout and script pieces of a study page loading until its first tab is ready.', 'margin': "How close a study tab comes to the shell's 8 s limit: from its frame's creation to its ready message, on a slowed processor.", 'foldtap': 'A reader in a lecture note: how busy the main thread is, and how long closing and opening a fold takes.', 'clockcheck': 'Each figure runs on screen, holds off screen, resumes; the store stays live for an open data panel and the walkthrough.', 'film': 'A repeat visit as a reader sees it: screenshots at fixed times and every LCP candidate with its element, to tell a metric from the screen.', 'addresses': 'Every page at every address a reader can use (x.html, x, x/, folder/), and every link of every page, on a running site; exits 1 on any wrong answer.'}[m.group(1)], 'docs/performance.md'),
    (r'tools/kaggle/schrodinger-sphere/to_site_axisym\.py', 'Schrödinger on Kaggle: packs the stored cuts through the flight axis (|psi| and arg psi, half-plane rho >= 0) into the website files from which the page spins the 3D wave; checks the mirror symmetry.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'tools/kaggle/schrodinger-sphere/to_site\.py', 'Schrödinger on Kaggle: turns the notebook\'s run files into the website\'s data (one binary file per run with its SHA-256, and index.json).', 'docs/kaggle.md'),
    (r'public/data/sims/generations\.json', 'Simulation data computed on Kaggle: one entry per simulation and date, with the Kaggle notebook, version, code commit and each file\'s SHA-256; written by tools/sims/pipeline.py.', 'docs/kaggle-sims.md'),
    (r'public/data/sims/wave_interference2/(\d{4}-\d\d-\d\d)/(geometry|dist_lo|dist_hi)\.bin', lambda m: 'Fig. 1 data (generation 2) computed on Kaggle on ' + m.group(1) + ': ' + {'geometry': 'the header with every parameter, node list and check, and the cosine table', 'dist_lo': 'the distance table, bottom half', 'dist_hi': 'the distance table, top half'}[m.group(2)] + '; read by the page.', 'docs/simulations/fig01-wave-sources.md'),
    (r'public/data/sims/wave_interference2/(\d{4}-\d\d-\d\d)/ring_k(\d{3})_(lo|hi)\.bin', lambda m: 'Fig. 1 data (generation 2) computed on Kaggle on ' + m.group(1) + ': the angle k r of a ring at k node ' + str(int(m.group(2))) + ', ' + {'lo': 'bottom', 'hi': 'top'}[m.group(3)] + ' half.', 'docs/simulations/fig01-wave-sources.md'),
    (r'public/data/sims/wave_interference2/(\d{4}-\d\d-\d\d)/damp_g(\d{3})_(lo|hi)\.bin', lambda m: 'Fig. 1 data (generation 2) computed on Kaggle on ' + m.group(1) + ': the height of a ring at the damping ' + '%.3f' % (int(m.group(2)) / 1000) + ', ' + {'lo': 'bottom', 'hi': 'top'}[m.group(3)] + ' half.', 'docs/simulations/fig01-wave-sources.md'),
    (r'public/data/sims/status/(\w+)\.json', lambda m: 'Where the engine\u2019s newest run of ' + m.group(1) + ' stands (queued, running, saved, live_ok or failed), with its times, Kaggle version and data commit; written during the run by tools/sims/pipeline.py, land.py and verify_live.py.', 'docs/kaggle-sims.md'),
    (r'public/data/sims/bench/(\w+)\.json', lambda m: 'Measured benchmark of ' + m.group(1) + ' on Kaggle (seconds per full run on each card); the status file takes its expected duration from here.', 'docs/kaggle-sims.md'),
    (r'public/data/sims/(\w+)/(\d{4}-\d\d-\d\d)-v(\d+)/index-\w+\.json', lambda m: 'Index of the ' + m.group(1) + ' run of ' + m.group(2) + ' (Kaggle notebook version ' + m.group(3) + '): every file with its size, SHA-256 and shard; the files themselves are in Cloudflare R2 under /r2/sims/' + m.group(1) + '/' + m.group(2) + '-v' + m.group(3) + '/.', 'docs/kaggle-sims.md'),
    (r'public/data/sims/(\w+)/(\d{4}-\d\d-\d\d)-v(\d+)/.+', lambda m: 'Small summary file of the ' + m.group(1) + ' run of ' + m.group(2) + ' (Kaggle notebook version ' + m.group(3) + ') kept in the repository (registry "repo_files"); every file of the run is also in R2.', 'docs/kaggle-sims.md'),
    (r'public/data/sims/(\w+)/(\d{4}-\d\d-\d\d)/index-\w+\.json', lambda m: 'Simulation data computed on Kaggle on ' + m.group(2) + ': provenance of the ' + m.group(1) + ' run (notebook, commit, machine, files with SHA-256).', 'docs/kaggle-sims.md'),
    (r'public/data/sims/(\w+)/(\d{4}-\d\d-\d\d)/\w+\.json', lambda m: 'Simulation data computed on Kaggle on ' + m.group(2) + ': parameters and checks of the ' + m.group(1) + ' model run.', 'docs/kaggle-sims.md'),
    (r'public/data/sims/(\w+)/(\d{4}-\d\d-\d\d)/[\w-]+\.bin', lambda m: 'Simulation data computed on Kaggle on ' + m.group(2) + ': the frames of ' + m.group(1) + ', played by its page.', 'docs/kaggle-sims.md'),
    (r'public/data/schrodinger-sphere/generations\.json', 'Fig. 14 data: the list of generations, one dated folder each, with the Kaggle notebook, version and commit; written by to_site.py.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/shapes3d/index\.json', lambda m: 'Fig. 14 data generated on Kaggle on ' + m.group(1) + ': the 3D generation (coin, tube, sphere wells and hard ball, spherical wave from the side): groups, constants, notebook, version, commit, and per run its file, size and SHA-256.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/shapes3d/(\w+)/(w_)?e\d_v\d+_s\d\.bin', lambda m: 'Fig. 14 data generated on Kaggle on ' + m.group(1) + ': one 3D run of the ' + m.group(2) + ' group, ' + ('the true 3D wave Re psi (SPHW)' if m.group(3) else 'the plane z = 0, |psi| and arg psi (SPHC)') + '.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/index\.json', lambda m: 'Fig. 14 data generated on Kaggle on ' + m.group(1) + ': the grid, the numerical constants, the notebook, version and commit, and per run its file, size, SHA-256 and end probabilities.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/e\d_v\d_r\d\.bin', lambda m: 'Fig. 14 data generated on Kaggle on ' + m.group(1) + ': one stored run (header with the probability curves, then the zlib frames of |psi| and arg psi on the half-plane through the flight axis, from which the page spins the 3D wave).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/wave3d/index\.json', lambda m: 'Fig. 14 true 3D wave generated on Kaggle on ' + m.group(1) + ': the 81 runs at R = 4, the box, the notebook, version and commit, and per run its file, size and SHA-256.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/wave3d/e\d_v\d_r\d\.bin', lambda m: 'Fig. 14 true 3D wave generated on Kaggle on ' + m.group(1) + ': one run, 32 frames of Re psi on every point of the box x in [-24, 24), y and z in [-16, 16), 0.5 a apart (SPHW, int8 levels).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/flat/index\.json', lambda m: 'Fig. 14 flat wall generated on Kaggle (CPU) on ' + m.group(1) + ': 585 runs, the grid, the notebook, version and commit, the check against the exact transmission, and per run its file, size and SHA-256.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/flat/e\d_v\d+_a\d\.bin', lambda m: 'Fig. 14 flat wall generated on Kaggle on ' + m.group(1) + ': one run (SPHC: the half-plane through the axis of psi = chi(x) g(y) g(z), 48 frames, probability curves, T_packet).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/pillar/index\.json', lambda m: 'Fig. 14 pillar generated on Kaggle (CPU) on ' + m.group(1) + ': 585 runs, the grid, the notebook, version and commit, and per run its file, size and SHA-256; gz.bin with its SHA-256.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/pillar/e\d_v\d+_r\d\.bin', lambda m: 'Fig. 14 pillar generated on Kaggle on ' + m.group(1) + ': one run (SPHC layout: the top view phi(x, y >= 0), 48 frames, probability curves).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/pillar/gz\.bin', lambda m: 'Fig. 14 pillar, ' + m.group(1) + ': the free spread g(z, t) along the column, float32 per energy and frame, so that psi = phi(x, y) g(z).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/radial/index\.json', lambda m: 'Fig. 14 spherical waves generated on Kaggle (CPU) on ' + m.group(1) + ': 1170 runs (out and in), the grid, the notebook, version and commit, the check against the exact transmission, and per run its file, size and SHA-256.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/data/schrodinger-sphere/(\d{4}-\d\d-\d\d)/radial/(out|in)_e\d_v\d+_s\d\.bin', lambda m: 'Fig. 14 spherical wave generated on Kaggle on ' + m.group(1) + ': one run (SPHR: psi(r) at 97 radii, |psi| and arg psi levels of each frame’s peak, 48 frames, probability curves).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    # --- Fig. 15 resonant tunnelling (data built from Fig. 14's stored runs) ---
    (r'public/scripts/resonant-note\.js', 'Fig. 15 lecture note: the whole study, injected into the page’s <article> and typeset by sim.js (KaTeX); the 1D theory as the exact core, the 3D computation and its measured grid error, discs and shells, the device.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'tools/kaggle/resonant-tunnelling/correction/(axisym|axisym_jax|build_rt2d|classify_2d|exact_wall|exact_wall_jax|file_corrected|make_jobs_2d|rebuild_wall|rebuild_walls_all|rt2d_run|rt2d_shellconv|rt2d_smoke|wall_T_all|wall_curves|wall_gpu_run|wall_proof)\.py', lambda m: {'axisym': 'Fig. 15 correction: the exact reduction of discs and shells to two dimensions (x, rho), the packet flying along the symmetry axis, and a CPU reference solver for it (Strang split-step, FFT in x, order-0 quasi-discrete Hankel transform in rho, cell-averaged barriers).', 'axisym_jax': 'Fig. 15 correction: the (x, rho) solver of axisym.py in JAX for the Kaggle GPUs, same scheme, complex64 or complex128.', 'build_rt2d': 'Fig. 15 correction: writes the Kaggle loader notebooks of the (x, rho) runs, fetching the solver from this repository at a pinned commit.', 'classify_2d': 'Fig. 15 correction: compares every stored disc and shell with its (x, rho) reference and sorts it into keep or recompute (records in notes/fig15/correction/classify_2d/).', 'exact_wall': 'Fig. 15 correction: the exact 3D field of a wall run, psi = chi(x,t) h(y,t) h(z,t), chi a superposition of stationary scattering states; no time grid, no barrier sampling.', 'exact_wall_jax': 'Fig. 15 correction: exact_wall.py vectorised in JAX for the GPU, complex128, the same mathematics line for line.', 'file_corrected': 'Fig. 15 correction: files the corrected generation (kept, rebuilt, recomputed runs; gate; T_unc and provisional) and writes the index the page reads; --dry sorts the runs from the records alone. Ran on Kaggle CPU for generation 2026-11-18.', 'make_jobs_2d': 'Fig. 15 correction: writes jobs_2d.json, every stored disc and shell run with what its (x, rho) rerun must match.', 'rebuild_wall': 'Fig. 15 correction: writes a wall run file (RT3C) from a given chi(x, t) in exactly the stored layout and frames.', 'rebuild_walls_all': 'Fig. 15 correction: one CPU pass over every stored wall run: download, exact chi, rebuilt file with its parent named.', 'rt2d_run': 'Fig. 15 correction: runs the stored disc and shell jobs in the (x, rho) reduction on Kaggle GPUs and writes RT3C files in the stored layout.', 'rt2d_shellconv': 'Fig. 15 correction: the radial-range convergence test of the shells (Rmax 64 to 192) on a Kaggle GPU.', 'rt2d_smoke': 'Fig. 15 correction: the Kaggle smoke test of the (x, rho) solver: step time, wall limit against the exact walls, grid convergence.', 'wall_T_all': 'Fig. 15 correction: the exact transmitted share of every stored wall run and the gate.', 'wall_curves': 'Fig. 15 correction: the curve check of the wall runs that pass the T gate, against the exact chi.', 'wall_gpu_run': 'Fig. 15 correction: the exact rebuild of all 1,088 wall runs on the Kaggle GPUs, batched by geometry with jax.vmap and checked against the single-wall path.', 'wall_proof': 'Fig. 15 correction: rebuilds a few wall runs and proves each three ways (stored value, recomputed formula, pixel); not filed.'}[m.group(1)], 'notes/fig15/CORRECTION_LOG.md'),
    (r'tools/kaggle/resonant-tunnelling/correction/(jobs_2d\.json|walls_all\.json|walls_left\.json|walls_gpu\.ipynb|walls_gpu\.ipynb\.tmpl)', lambda m: {'jobs_2d.json': 'Fig. 15 correction: the 2,609 disc and shell jobs of the (x, rho) rerun (written by make_jobs_2d.py).', 'walls_all.json': 'Fig. 15 correction: the 1,088 wall runs to rebuild exactly, with their parent SHA-256 (read by wall_gpu_run.py).', 'walls_left.json': 'Fig. 15 correction: the 600 wall runs left after the CPU pass was stopped on 14 Nov (historical).', 'walls_gpu.ipynb': 'Fig. 15 correction: the Kaggle loader notebook of the exact wall rebuild (from walls_gpu.ipynb.tmpl at a pinned commit).', 'walls_gpu.ipynb.tmpl': 'Fig. 15 correction: template of the Kaggle loader notebook of the exact wall rebuild.'}[m.group(1)], 'notes/fig15/CORRECTION_LOG.md'),
    (r'tools/kaggle/resonant-tunnelling/(tm|recon|cn|iv|real_units|pack|extract_t|b1_first|b1_survey|check_cn|rt3d|rt3d_run|build_rt3d|read_rt3d|file_rt3d|exact1d|rt3d2|rt3d2_run|build_rt3d2|file_rt3d2)\.py', lambda m: {'file_rt3d2': 'Fig. 15, 3D generation 2: files the Kaggle runs (SHA-256 checked) and writes kaggle/index.json; draft, generalised from file_rt3d.py.', 'rt3d2': 'Fig. 15, 3D generation 2: the solver generalised to any number of walls, discs or shells, any height, thickness and spacing (faces kept on cell boundaries), a bias across the structure and long packets; with the walls\u2019 exact 1D twin.', 'rt3d2_run': 'Fig. 15, 3D generation 2: the job list of the whole parameter space (3739 runs) and the Kaggle run code: shards, one worker per GPU, each run saved as it finishes, a progress line per run, index with SHA-256.', 'build_rt3d2': 'Fig. 15, 3D generation 2: writes the Kaggle loader notebook for a commit, job set and shard.', 'file_rt3d': 'Fig. 15, 3D: files the Kaggle runs on the site (SHA-256 checked against each notebook\u2019s index) and writes kaggle/index.json with provenance and the numbers read from each run.', 'exact1d': 'Fig. 15, 3D: the exact 1D numbers for the 3D geometry (T(E), packet average, resonance, I–V, real units), the check of the 3D runs.', 'read_rt3d': 'Fig. 15, 3D: reads the RT3C run files from Kaggle and prints the checks of each run (timing, start state, 3D vs 1D twin, transmission).', 'rt3d': 'Fig. 15, 3D: split-step Fourier solver (JAX, GPU) for a wave packet meeting two barriers in 3D (two walls, two coins, two concentric shells) and the single barriers; and the walls\u2019 exact 1D twin.', 'rt3d_run': 'Fig. 15, 3D: the run code the Kaggle notebook fetches at a pinned commit (one worker per GPU, each run written as it finishes, one progress line per run, index with SHA-256).', 'build_rt3d': 'Fig. 15, 3D: writes the Kaggle loader notebook for a commit, job set and shard.', 'tm': 'Fig. 15: transfer matrices for piecewise-constant potentials (edge, flight, the single and double barrier, the scattering state).', 'recon': 'Fig. 15: builds the time-dependent double-barrier wave from the exact scattering states superposed with the packet spectrum, and stores the frames (RTF1) with the probabilities, T(E), resonances and the trapped-state fit.', 'cn': 'Fig. 15: an independent Crank–Nicolson solver of the double barrier (the scheme of flat.py), to check the reconstruction.', 'iv': 'Fig. 15: the current–voltage curve by the Tsu–Esaki formula, with the biased barriers as a staircase of transfer matrices (convergence checked).', 'real_units': 'Fig. 15: turns the dimensionless numbers into GaAs/AlGaAs nanometres, millivolts, femtoseconds and kA/cm², written into curves.json.', 'pack': 'Fig. 15: files the reconstructed runs under public/data/resonant-tunnelling/ with SHA-256 and provenance (the Fig. 14 parent runs).', 'extract_t': 'Fig. 15, Step B1: reads the single-barrier t(k), r(k) off Fig. 14’s stored runs, to check the exact amplitudes.', 'b1_first': 'Fig. 15: the first B1 measurement on three stored flat-wall runs, error split by source.', 'b1_survey': 'Fig. 15: the B1 check across every finite single-barrier run of Fig. 14.', 'check_cn': 'Fig. 15: compares the reconstruction with the Crank–Nicolson solve, frame by frame.'}[m.group(1)], 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'tools/kaggle/resonant-tunnelling/rt3d2?_(smoke|singles_v2|fix1|all_\d+of\d+)\.ipynb', lambda m: 'Fig. 15, 3D: the Kaggle loader notebook (' + m.group(1) + '), written by build_rt3d.py for a pinned commit; fetches rt3d.py, tm.py, rt3d_run.py and runs them on the GPUs.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'public/data/resonant-tunnelling/generations\.json', 'Fig. 15 data: the list of generations, each with its Kaggle index, the exact 1D check, the notebooks and the source scripts.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'public/data/resonant-tunnelling/(\d{4}-\d\d-\d\d)/kaggle/index\.json', lambda m: 'Fig. 15 3D runs (' + m.group(1) + '): per run its file, SHA-256, Kaggle notebook, version and commit, and the numbers read from it (share through, lifetime, the 1D twin); which version-1 runs were replaced and why.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'public/data/resonant-tunnelling/(\d{4}-\d\d-\d\d)/kaggle/runs/([ds](?:flat|coin|shell))_R[\d.]+_E[\d.]+\.bin', lambda m: 'Fig. 15 3D run (' + m.group(1) + ', ' + m.group(2) + '): RT3C, 200 frames of |ψ| and arg ψ on the plane z = 0 (8-bit), the profile along x, region probabilities' + (', and the exact 1D twin' if 'flat' in m.group(2) else '') + '; as Kaggle wrote it.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'public/data/resonant-tunnelling/(\d{4}-\d\d-\d\d)/kaggle/summary\.json', lambda m: 'Fig. 15 corrected generation (' + m.group(1) + '): the filer’s summary: runs kept, rebuilt and recomputed per shape, runs passing the gate, provisional runs, the size of the error of the earlier runs, the bytes of the new files.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'public/data/resonant-tunnelling/(\d{4}-\d\d-\d\d)/derived/exact-1d\.json', lambda m: 'Fig. 15 (' + m.group(1) + '): the exact 1D numbers for the 3D geometry (T(E), the packet average, the resonance, the I–V curve, real units), kept as the check of the 3D runs.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'public/scripts/rt3d-(view|worker)\.js', lambda m: {'view': 'Fig. 15: the 3D view (three.js): the meshed height sheet in the house colours and the barriers as static lit glass solids at their true place; turning by press and drag.', 'worker': 'Fig. 15: the background thread that fetches one stored 3D run, checks its SHA-256, inflates it and turns the 8-bit levels into ψ.'}[m.group(1)], 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'public/scripts/fig14-sheet-worker\.js', 'Fig. 14 meshed sheet, off the main thread: band-limited resampling of a stored frame onto the sheet (1/6 a), and the numbers that scale its height.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/scripts/fig14-iso-worker\.js', 'Fig. 14 sheets, off the main thread (module worker): Lanczos resampling of the 3D field and marching cubes for Re psi = +c and -c.', 'docs/scripts/wave3d-view.md'),
    (r'public/scripts/marching\.js', 'Marching cubes on a rectangular grid (tables from three.js), shared by wave3d-view.js and fig14-iso-worker.js.', 'docs/scripts/wave3d-view.md'),
    (r'public/scripts/wave3d-view\.js', 'Fig. 14 lit 3D views (three.js): sheets of Re psi = +-c by marching cubes, the height surface of the plane z = 0, the cutaway; barrier solids; drag to turn; projection and pixel read-back for the data panel.', 'docs/scripts/wave3d-view.md'),
    (r'tools/kaggle/schrodinger-shapes/(solver3d\.py|shapes3d_run\.py|build_shapes3d\.py|shapes3d\.ipynb|to_site_shapes3d\.py|merge_v2\.py)', lambda m: {'merge_v2.py': 'Fig. 14, the remaining 3D cases: merges version 2 (the 243 runs with a corrected start wave, computed on Kaggle CPU) into the website generation, every SHA-256 checked.', 'solver3d.py': 'Fig. 14, the remaining 3D cases: split-step Fourier on 128^3 points for the coin, the tube, the sphere wells and hard ball, and a spherical wave from the side onto a ball, a wall and a pillar.', 'shapes3d_run.py': 'Fig. 14, the remaining 3D cases: the run code the Kaggle notebook fetches at a pinned commit (1458 runs on two GPUs, each file written as it finishes).', 'build_shapes3d.py': 'Fig. 14, the remaining 3D cases: writes shapes3d_run.py and the loader notebook shapes3d.ipynb for a given commit.', 'shapes3d.ipynb': 'Fig. 14, the remaining 3D cases: the Kaggle notebook as sent (numakoudsie/schrodinger-shapes-3d, version 1).', 'to_site_shapes3d.py': 'Fig. 14, the remaining 3D cases: unpacks the Kaggle output into the website, checks every SHA-256, adds the generation.'}[m.group(1)], 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'tools/kaggle/schrodinger-shapes/(flat\.py|check_flat\.py|build_flat\.py|flat\.ipynb|pillar\.py|check_pillar\.py|build_pillar\.py|pillar\.ipynb|radial\.py|build_radial\.py|radial\.ipynb)', lambda m: {'flat.py': 'Fig. 14 flat wall: the 1D Crank-Nicolson solver (fourth-order Laplacian, hard wall by odd mirror) for psi = chi(x) g(y) g(z), and the exact plane-wave and packet transmission.', 'check_flat.py': 'Fig. 14 flat wall: checks the transmission formula against the matching equations, the free Gaussian with SymPy, and the solver against T_packet.', 'build_flat.py': 'Fig. 14 flat wall: writes flat.ipynb (Kaggle, CPU, 585 runs) for a given commit.', 'flat.ipynb': 'Fig. 14 flat wall: the Kaggle notebook as run (version 1), written by build_flat.py.', 'pillar.py': 'Fig. 14 pillar: the 2D split-step Fourier solver for psi = phi(x, y) g(z) (hard column by setting psi = 0 inside after every step).', 'check_pillar.py': 'Fig. 14 pillar: convergence in the time step and the mirror check.', 'build_pillar.py': 'Fig. 14 pillar: writes pillar.ipynb (Kaggle, CPU, 585 runs) for a given commit.', 'radial.py': 'Fig. 14 spherical waves: u = r psi with l = 0, the 1D half-line problem solved on the whole line with u odd (Crank-Nicolson, fourth-order Laplacian); a shell leaving the centre or closing in.', 'build_radial.py': 'Fig. 14 spherical waves: writes radial.ipynb (Kaggle, CPU, 1170 runs) for a given commit.', 'radial.ipynb': 'Fig. 14 spherical waves: the Kaggle notebook as run (version 1), written by build_radial.py.', 'pillar.ipynb': 'Fig. 14 pillar: the Kaggle notebook as run (version 1), written by build_pillar.py.'}[m.group(1)], 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'public/scripts/volume-view\.js', 'Draws a stored 3D cloud as fog by ray marching in WebGL2, with a glass sphere and a camera turned by dragging; recomputes any pixel on the CPU for the data panel (Fig. 14).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'worker/r2\.js', 'The site\u2019s Worker: serves the large stored runs from the R2 bucket RUNS under /r2/ (Fig. 15 generation 2) and large simulation data from GitHub releases under /rel/ (byte ranges passed through); since 9 December 2026 also every /data/<path>.bin, from R2 key data/<path>.bin (the stored runs of Fig. 14, Fig. 15 and the Kaggle line moved out of the repository); every other path is an asset, as before.', 'docs/simulations/fig15-resonant-tunnelling.md'),
    (r'notes/fig15/LESSONS\.md', 'Fig. 15: the final goal (data generated on Kaggle, stored, played smoothly by the page) and every mistake made on Fig. 14, written on the owner\'s instruction for the Fig. 15 session.', 'notes/fig15/LESSONS.md'),
    (r'notes/fig15/BRIEF\.md', 'Fig. 15 (resonant tunnelling, built on the stored runs of Fig. 14): the brief for the session that builds it, written on the owner\'s instruction on 13 November 2026.', 'notes/fig15/BRIEF.md'),
    (r'notes/fig14/3d-wave-test\.png', 'Fig. 14: five frames of the wave itself (crests wine, troughs ink) of the first test run with Re psi stored (E = 2, V0 = 3, R = 4), drawn by volume-view.js.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'notes/fig14/wave3d_test\.py', 'Fig. 14: the test that computed one run on 128^3 points in this workspace and stored Re psi in 3D (96 x 64 x 64 points, 32 frames, int8).', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'notes/fig14/3d-test-strip\.png', 'Fig. 14: five frames of the first 3D test run (E = 2, V0 = 3, R = 4, computed in this workspace) drawn by volume-view.js.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'\.github/workflows/sims-kaggle\.yml', 'Simulations on Kaggle: when a simulation model listed in tools/sims/registry.json is added or changed on main (or by hand), compute it once on Kaggle, check the output by SHA-256, commit it to public/data/sims/, check the live site.', 'docs/kaggle-sims.md'),
    (r'tools/sims/file_figure\.py', 'Files every Kaggle notebook run of a figure made before the engine (code, whole output, log, SHA-256 manifest per notebook version) as the figure\u2019s private Kaggle dataset; Run workflow with mode = figure.', 'docs/kaggle-sims.md'),
    (r'tools/sims/figure_datasets\.json', 'For file_figure.py: per figure, its Kaggle dataset, title, subtitle, page and every notebook that made its data.', 'docs/kaggle-sims.md'),
    (r'tools/sims/dataset\.py', 'Every data set also stays on Kaggle: files one run\u2019s whole output as a version of the simulation\u2019s private Kaggle dataset (after every run, and by Run workflow with mode = dataset for existing runs).', 'docs/kaggle-sims.md'),
    (r'tools/sims/land\.py', 'Step 7 of the simulations pipeline: puts the new data and the run\u2019s status file on the newest main from a separate worktree (generations.json merged entry by entry, docs/files.md generated again), so a merge made during a run cannot stop the save.', 'docs/kaggle-sims.md'),
    (r'tools/sims/dp_engine\.py', 'The double pendulum on Kaggle\u2019s GPU (JAX, the page\u2019s own RK4 in 64-bit), every start of the grid with its twin, packed per mass-length cell; used by double_pendulum_smoke.py (and the full run).', 'docs/simulations/fig02-double-pendulum.md'),
    (r'tools/sims/dp_film\.py', 'Fig. 2 flip-time films on Kaggle\u2019s GPU: for every start (\u03b8\u2081, \u03b8\u2082), the time until a rod first passes the top, computed along a curve through the parameter space (masses, lengths, starting push); stored maps, an H.264 film and its checks.', 'notes/sims/chaos-and-storage.md'),
    (r'tools/sims/double_pendulum_film_(mass|length|ring|push|octave)\.py', 'Fig. 2 flip-time film along one curve through the parameter space (the name says which; curves in dp_film.py): 720 \u00d7 720 starts at 240 points of the curve, stored in Cloudflare R2.', 'notes/sims/chaos-and-storage.md'),
    (r'tools/sims/double_pendulum_film_smoke\.py', 'Small test of the Fig. 2 flip-time films (72 \u00d7 72 starts, 8 points of the curve push) with a CPU/GPU timing; started only by hand.', 'notes/sims/chaos-and-storage.md'),
    (r'notes/sims/chaos-and-storage\.md', 'Why a chaotic simulation cannot be stored start by start (sizes multiply, no blending), with the measured numbers, and the user\u2019s rule of 26 November 2026: a Kaggle film of the parameter map beside the live simulation.', 'notes/sims/PLAN.md'),
    (r'tools/sims/double_pendulum_gpu\.py', 'Fig. 2 in full on Kaggle\u2019s GPU: every start of the grid (360 000, each with its twin) by dp_engine.py, stored as 25 packs in a GitHub release.', 'docs/simulations/fig02-double-pendulum.md'),
    (r'tools/sims/double_pendulum_smoke\.py', 'Engine test for GPU runs with large data: a small part of the double pendulum grid through every step (GPU notebook, GitHub release, landing, the Worker\u2019s /rel/ path).', 'docs/kaggle-sims.md'),
    (r'tools/sims/r2\.py', 'The engine\u2019s store: uploads a run\u2019s files to the Cloudflare R2 bucket phyein-usul-runs, never over a different object, and reads every upload back to compare size and SHA-256.', 'docs/kaggle-sims.md'),
    (r'tools/sims/sims_smoke\.py', 'The engine\u2019s own test model (no physics): two small files whose bytes depend only on the shard, and a checks_passed switch; computed only by Run workflow.', 'docs/kaggle-sims.md'),
    (r'tools/sims/check_store_r2\.py', 'Dry run of the store choice: for the named simulations, which store pipeline.py picks (r2 or repo), with nothing run, and proof that public/data is unchanged.', 'docs/kaggle-sims.md'),
    (r'tools/sims/test_engine_r2\.py', 'Local end-to-end test of the engine on R2: a bare git origin, a local S3 server, a stand-in for the Kaggle tool and a local site; 12 cases.', 'docs/kaggle-sims.md'),
    (r'tools/sims/pipeline\.py', 'The simulations pipeline: push the notebook (one version per shard), wait, download, check every SHA-256, store the data (R2, the repository or a release), its generation and the run\u2019s status; collect mode for versions that already ran.', 'docs/kaggle-sims.md'),
    (r'tools/sims/kaggle_sims\.py', 'Text of the Kaggle notebook phyein-usul-simulations: fetches tools/sims at a pinned commit and runs one simulation model.', 'docs/kaggle-sims.md'),
    (r'tools/sims/verify_live\.py', 'Step 10 of the simulations pipeline: wait for the live site, compare the live files by SHA-256, open the live pages and check they play the data.', 'docs/kaggle-sims.md'),
    (r'tools/sims/registry\.json', 'Registry of the simulations computed on Kaggle: their model, their files and the live pages that play them; only names listed here go to Kaggle.', 'docs/kaggle-sims.md'),
    (r'tools/sims/coupled\.py', 'Reference model of the two pendulums tied by a weak spring (the right margin of the home page and scenes.html S3): full nonlinear equations, k solved so the stored loop closes exactly, energy and beat checks.', 'docs/kaggle-sims.md'),
    (r'tools/sims/barton\.py', "Reference model of Barton's pendulums (the right margin of the home page), exactly periodic so the stored loop has no seam.", 'notes/sims/PLAN.md'),
    (r'tools/sims/wave_interference2\.py', 'Reference model of Fig. 1, generation 2: ring angles at nodes even in k, which the page blends exactly, heights at damping steps of 0.025, every table in a bottom and a top half; computed once on Kaggle.', 'docs/simulations/fig01-wave-sources.md'),
    (r'\.github/workflows/kaggelize\.yml', 'Kaggelize, the Run button: type simulation titles; for each one a study session, the owner\'s approval, a build session, the owner\'s approval, the Kaggle line, a caretaker session, and up to two corrections.', 'docs/kaggelize.md'),
    (r'\.github/workflows/kaggelize-one\.yml', 'Kaggelize for one simulation, start to end: study, PAUSE 1, build, landing, corrections, result.', 'docs/kaggelize.md'),
    (r'\.github/workflows/kaggelize-land\.yml', 'Kaggelize, the landing: the owner\'s approval, then the Kaggle line from the session\'s branch, then the caretaker session.', 'docs/kaggelize.md'),
    (r'\.github/actions/kaggelize-stage/action\.yml', 'One box of the Kaggelize flow: board row, tools, one Claude Code session through stage.py, push, board row.', 'docs/kaggelize.md'),
    (r'tools/sims/agents/stage\.py', 'Kaggelize: runs one Claude Code session on one simulation inside limits (branch, tools, turns, allowed paths), checks its files and commits them.', 'docs/kaggelize.md'),
    (r'tools/sims/agents/board\.py', 'Kaggelize: the board, one GitHub issue with a row per simulation; also reads the owner\'s notes and checks that the pauses really pause.', 'docs/kaggelize.md'),
    (r'tools/sims/agents/titles\.py', 'Kaggelize: turns the titles typed into the Run form into the list of simulations and their short names.', 'docs/kaggelize.md'),
    (r'docs/kaggelize\.md', 'Plain-words guide to Kaggelize: the button, the three sessions, the pauses, the board, the limits, setting up, what can go wrong.', 'docs/kaggelize.md'),
    (r'notes/sims/STATE-agents\.md', 'State of the Kaggelize work: aim, what is live, the design, the facts checked, what is open.', 'docs/kaggelize.md'),
    (r'notes/sims/reports/[a-z0-9_]+/.+', 'Kaggelize reports of one simulation: the study, the build report, the caretaker reports and verdicts, the corrections, screenshots.', 'docs/kaggelize.md'),
    (r'tools/sims/(?!barton\.py|wave_interference2\.py|land\.py|dp_engine\.py|dp_film\.py|double_pendulum_film_[a-z]+\.py|dataset\.py|r2\.py|sims_smoke\.py|test_engine_r2\.py)[a-z][a-z0-9_]*\.py', 'Reference model of one simulation, run once on Kaggle (written by a Kaggelize build session; its report is in notes/sims/reports/).', 'docs/kaggelize.md'),
    (r'docs/kaggle-sims\.md', 'Plain-words guide to Simulations on Kaggle: every step, key, cost and failure.', 'docs/kaggle-sims.md'),
    (r'notes/sims/PLAN\.md', 'Plan of the simulations moved to Kaggle: specify, generate once on Kaggle, store, play, document; order and state.', 'notes/sims/PLAN.md'),
    (r'notes/sims/ENGINE-PROMPT\.md', 'The prompt for the session that rebuilds the engine Simulations on Kaggle: fully automated, every simulation\'s data in Cloudflare R2.', 'docs/kaggle-sims.md'),
    (r'notes/sims/engine/state\.md', 'State of the engine rebuild on R2: aim, what is live, the plan, the requests to Neon, commits, the rules. Read first after a compaction.', 'docs/kaggle-sims.md'),
    (r'notes/sims/engine/neon/N-\d+\.md', 'One numbered request to Neon, the model that writes the code of the engine rebuild: goal, files whole, rules, tests, answer format.', 'docs/kaggle-sims.md'),
    (r'notes/sims/KAGGELIZE-PROMPT\.md', 'The prompt that moves one simulation (its only variable) to data computed once on Kaggle: learn the page, derive the physics in Wolfram, design the data without cuts, write the model, measure CPU against GPU, compute through the engine, play, compare, publish, clean up.', 'notes/sims/PLAN.md'),
    (r'public/scripts/kaggle-flow\.js', 'The page side of the Kaggle pipeline: sliders that show the computed range and grow heavy near its edge, eased speed, the notice for a stop outside the stored grid.', 'docs/kaggle-pipeline.md'),
    (r'public/styles/kaggle-flow\.css', 'Styles of kaggle-flow.js: the computed band, soft zones and dots of the sliders, the notice.', 'docs/kaggle-pipeline.md'),
    (r'public/scripts/schrodinger-live-worker\.js', 'Fig. 14 live preview: the same split-step Schrödinger solver as on Kaggle, 64^3 points, in a Web Worker, for regions not computed yet.', 'docs/simulations/fig14-schrodinger-sphere.md'),
    (r'tools/kaggle/schrodinger-sphere/(solver\.py|pack\.py|panel_template\.html|build_smoke\.py|smoke\.ipynb|build_full\.py|full\.ipynb|build_3d\.py|full3d\.ipynb|build_wave\.py|wave3d\.ipynb)', lambda m: {'solver.py': 'Schrödinger on Kaggle: the 3D split-step Fourier solver (JAX) for a wave packet meeting a spherical barrier; one run, its frames and its curves.', 'pack.py': 'Schrödinger on Kaggle: packs runs (zlib, base64) into the panel page.', 'panel_template.html': 'Schrödinger on Kaggle: the animator panel that only plays stored runs (sliders with computed positions marked, amplitude or phase, probability curves).', 'build_smoke.py': 'Schrödinger on Kaggle: writes smoke.ipynb for a given commit.', 'smoke.ipynb': 'Schrödinger on Kaggle: the GPU test notebook (timing, accuracy, 8 runs, panel), written by build_smoke.py.', 'build_full.py': 'Schrödinger on Kaggle: writes full.ipynb for a given commit.', 'full.ipynb': 'Schrödinger on Kaggle: the full grid, 405 runs on both GPUs, one JSON file per run plus index.json and a preview panel; written by build_full.py.', 'build_3d.py': 'Schrödinger on Kaggle: writes full3d.ipynb, the 3D generation, for a given commit.', 'full3d.ipynb': 'Schrödinger on Kaggle: the 3D generation, 81 runs at R = 4 on both GPUs, each stored as 48 frames of the 3D cloud on 64^3 cells in the website format; written by build_3d.py.', 'build_wave.py': 'Schrödinger on Kaggle: writes wave3d.ipynb, the 3D wave generation, for a given commit.', 'wave3d.ipynb': 'Schrödinger on Kaggle: the 3D wave, 81 runs at R = 4 on both GPUs, each 32 frames of Re psi on every computed point of a 96 x 64 x 64 box; written by build_wave.py.'}[m.group(1)], 'docs/kaggle.md'),
    (r'tools/redirects\.py', 'Writes public/_redirects, the short address of every page served without a round trip; --check fails if the file is out of date.', 'docs/usul.md'),
    (r'tools/kaggle/figures/build\.py', 'One Kaggle notebook per figure: writes each figure notebook (every job of the figure in one table, JOB = check verifies the figure dataset, any job name reruns it with the stored code at its pinned commit) and its kernel-metadata.json.', 'docs/kaggle-pipeline.md'),
    (r'tools/kaggle/figures/(fig-[\w-]+)/(.+)', lambda m: 'The Kaggle notebook ' + m.group(1) + ' (one notebook for the whole figure), written by build.py: ' + ('the notebook as pushed.' if m.group(2).endswith('.ipynb') else 'its push settings (slug, dataset attached, CPU).'), 'docs/kaggle-pipeline.md'),
    (r'notes/inventory/.+', 'Inventory and clean-up of the computations (Kaggle, R2, scripts): state, records, copies of deleted Kaggle notebooks, manifests of the per-figure Kaggle datasets.', 'notes/inventory/STATE.md'),
    (r'tools/inventory\.py', 'Writes docs/files.md and checks that every file in the repository is described.', 'docs/files.md'),
    # working notes of the Rotor Pendula and Droplet Collection studies (another session's work; start with status.md and brief.md)
    (r'notes/(droplets|rotor-pendula)/brief\.md', lambda m: 'The brief of the ' + {'droplets': 'Droplet Collection', 'rotor-pendula': 'Rotor Pendula'}[m.group(1)] + ' study: question, method and gates, for an agent working in a loop.', None),
    (r'notes/(droplets|rotor-pendula)/baseline/([a-z]+)\.html', lambda m: 'Text of the ' + m.group(2) + ' page of the published ' + {'droplets': 'Droplet Collection', 'rotor-pendula': 'Rotor Pendula'}[m.group(1)] + ' app, kept as the baseline the study starts from.', lambda m: {'droplets': 'notes/droplets/brief.md', 'rotor-pendula': 'notes/rotor-pendula/README.md'}[m.group(1)]),
    (r'portfolios-src/site_fonts\.py', "Shared by the Rotor Pendula and Hydraulic Press Study builders' --site mode: links each embedded font to the byte-identical file the site serves.", 'docs/performance.md'),
    (r'portfolios-src/rotor-pendula/fonts/(.+\.woff2)', lambda m: 'Self-hosted font for the Rotor Pendula notes build: ' + m.group(1) + '.', None),
    (r'portfolios-src/rotor-pendula/fonts/(.+)', lambda m: 'Fonts of the Rotor Pendula notes build: ' + m.group(1) + '.', None),
    (r'portfolios-src/rotor-pendula/tools/(.+)', lambda m: 'Build and check tool of the Rotor Pendula notes, adapted from the Hydraulic Press Study\'s tools: ' + m.group(1) + '.', None),
    # the site in German and Arabic (docs/i18n.md): English pages are the source, everything below is made from them
    (r'tools/i18n/build\.py', 'Writes the German and Arabic pages, the script strings and the mirrored stylesheets from the English pages and the tables; --check fails on anything untranslated.', 'docs/i18n.md'),
    (r'tools/i18n/ingest\.py', 'Stores checked translations made outside the tables (page pieces, script strings, walkthrough prose).', 'docs/i18n.md'),
    (r'i18n/(de|ar)/walk\.json', lambda m: {'de': 'German', 'ar': 'Arabic'}[m.group(1)] + ' prose of the ten walkthroughs, keyed by the English.', 'docs/i18n.md'),
    (r'public/scripts/walk/(de|ar)/([a-z]+)\.js', lambda m: {'de': 'German', 'ar': 'Arabic'}[m.group(1)] + ' walkthrough ' + m.group(2) + ', generated from the English one; do not edit.', 'docs/i18n.md'),
    (r'tools/i18n/hydraulics\.py', 'Builds the Hydraulic Press Study in German and Arabic from its unchanged English source, through the study\'s own tools.', 'docs/i18n.md'),
    (r'tools/i18n/wrap\.cjs', 'Wraps the reader-visible strings of a page\'s scripts in _t(), with a JavaScript parser (acorn).', 'docs/i18n.md'),
    (r'tools/i18n/apply_review\.py', 'Applies a reviewer\'s corrections, only those that keep markup, maths and numbers.', 'docs/i18n.md'),
    (r'tools/i18n/package\.json', 'The parser wrap.cjs needs (acorn); npm install --prefix tools/i18n.', 'docs/i18n.md'),
    (r'tools/i18n/fill\.py', 'Stores translations into a page table, recording the English each one was made from.', 'docs/i18n.md'),
    (r'i18n/(de|ar)/strings\.json', lambda m: {'de': 'German', 'ar': 'Arabic'}[m.group(1)] + ' words of the scripts and of the catalog, with plural forms.', 'docs/i18n.md'),
    (r'i18n/(de|ar)/(.+)\.json', lambda m: {'de': 'German', 'ar': 'Arabic'}[m.group(1)] + ' table of ' + m.group(2) + ': per piece, the English it was translated from and the translation.', 'docs/i18n.md'),
    (r'public/(de|ar)/(.+\.html)', lambda m: {'de': 'German', 'ar': 'Arabic'}[m.group(1)] + ' ' + m.group(2) + ', generated by tools/i18n/build.py; do not edit.', 'docs/i18n.md'),
    (r'public/scripts/i18n/strings-(de|ar)\.js', lambda m: 'The ' + {'de': 'German', 'ar': 'Arabic'}[m.group(1)] + ' string table the scripts read through T(), generated; do not edit.', 'docs/i18n.md'),
    (r'public/scripts/flip\.js', 'Turns the page over on a change of language (cross-document view transition), and only then.', 'docs/i18n.md'),
    (r'public/styles/motion\.css', 'The pace of every click, hover and page change: one ease and two durations, linked first on every page (Motion).', 'docs/styles.md'),
    (r'notes/motion/(01-state|02-inventory)\.md', lambda m: {'01-state': 'State of the session that gave every click one calm motion (27 November 2026): aim, decisions, progress.', '02-inventory': 'Everything that moved on a click, hover or page change before 27 November 2026: file, line, trigger, timing, verdict.'}[m.group(1)], 'docs/styles.md'),
    (r'notes/motion/motion-test\.cjs', 'Opens and closes every fold, card, tab and panel at 390, 844, 1100 and 1440 px in en/de/ar, checking for jumps, flashes, overflow and console errors.', 'docs/styles.md'),
    (r'public/styles/i18n\.css', 'Language switch, Arabic fonts and the few right-to-left rules of the translated pages.', 'docs/styles.md'),
    (r'public/styles/([a-z]+)\.rtl\.css', lambda m: m.group(1) + '.css with left and right exchanged, for the Arabic pages; generated with rtlcss, do not edit.', 'docs/styles.md'),
    # the lecture-note review of 20 October 2026: not part of the site
    (r'\.claude/settings\.json', lambda m: 'Claude Code project settings: attribution in commits and pull requests turned off (commits carry Numa\'s name only, see CLAUDE.md).', 'CLAUDE.md'),
    (r'\.claude/agents/([a-z-]+)\.md', lambda m: 'Claude Code agent definition: ' + m.group(1) + ', one role of the lecture-note review.', 'docs/notes.md'),
    (r'notes/STANDARD\.md', 'The standard the lecture notes are judged against, and Numa\'s verdicts.', 'docs/notes.md'),
    (r'notes/STATUS\.md', 'Status of the lecture-note review, one row per figure.', 'docs/notes.md'),
    (r'notes/verify\.mjs', 'Checks the ten simulation pages in headless Chromium at desktop and phone size.', 'docs/notes.md'),
    (r'notes/walkcheck\.cjs', 'Searches every quoted code line of the ten walkthroughs in its page.', 'docs/notes.md'),
    (r'notes/\.gitignore', 'Keeps the review\'s screenshots out of the repository.', 'docs/notes.md'),
    (r'notes/fig(\d\d)/plan\.md', lambda m: 'Fig. %d: the teacher\'s verdict on each section of the note, and what it changed.' % int(m.group(1)), 'docs/notes.md'),
    (r'notes/fig(\d\d)/check\.md', lambda m: 'Fig. %d: the derivation checker\'s table of equations and numbers.' % int(m.group(1)), 'docs/notes.md'),
    (r'notes/fig(\d\d)/referee\.md', lambda m: 'Fig. %d: the blind referee\'s report on the note.' % int(m.group(1)), 'docs/notes.md'),
    (r'notes/fig(\d\d)/walk\.md', lambda m: 'Fig. %d: the walkthrough check and its proposed fixes.' % int(m.group(1)), 'docs/notes.md'),
    (r'notes/fig11/checked\.html', lambda m: 'Fig. 11: working notes of 4 November 2026, every term of the model and of the rescue with its Wolfram check and the code that was run.', 'docs/notes.md'),
    (r'notes/fig11/status\.md', lambda m: 'Fig. 11: status of the rescue work (done with evidence, open items, decisions for Numa).', 'docs/notes.md'),
    (r'notes/fig11/project06/README\.md', 'Project 06: what each measurement script shows and what it gave.', 'docs/simulations/project06-rods-in-liquid.md'),
    (r'notes/fig11/project06/.+\.cjs', 'Project 06: a measurement in the running page (swing-up, planner, drag-and-release, flick, the deep flows\' starting strengths, the paddle ratio of note 13.7).', 'notes/fig11/project06/README.md'),
    (r'notes/fig11/project06/(samecode|i18n/validate)\.py', 'Project 06: a check (the two pages\' scripts identical; translations keep tags, maths and numbers).', 'notes/fig11/project06/README.md'),
    (r'notes/fig11/panel/README\.md', 'Project 05: what each honesty test of the data panel checks, and how to run it.', 'docs/simulations/fig11-double-inverted-pendulum.md'),
    (r'notes/fig11/panel/.+\.(cjs|py)', 'Project 05: an honesty test of the data panel (origin, replay, controller, picture, falsification, cost), or the masking and checked translations of its strings.', 'notes/fig11/panel/README.md'),
    (r'notes/fig11/panel/.+\.txt', 'Project 05: raw output of an honesty test or behaviour test of the data panel, 5 November 2026.', 'notes/fig11/panel/README.md'),
    (r'notes/skills/([a-z-]+)/SKILL\.md', lambda m: 'The revised skill ' + m.group(1) + ', to be uploaded to Numa\'s account (the synced copy in a session is read-only).', 'notes/fig11/panel/README.md'),
    (r'notes/fig12/jax/run8-check/run[89]-check\.txt', 'Fig. 12 in JAX: the output of check_run.py for Kaggle run 8 (notebook version 8) or the kerb with road preview (version 9): every check, ALL PASS', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/jax/run8-check/run[89]-summary\.json', 'Fig. 12 in JAX: the summary.json that run 8 or version 9 wrote on Kaggle: each task\u2019s steps, run time, books, plant and leans', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/handoff-jax/06-run8-state\.md', 'Fig. 12 in JAX: the full state of the chat that ran run 8 (aim, what is live, what is left, commits, files, the user\u2019s rules); reread after a compaction', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/note_numbers\.py', 'Fig. 12 note: prints every number the note quotes, from the stored runs and the model\u2019s constants; --check lists the note\u2019s numbers no entry prints', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/build_note\.py', 'Fig. 12 note: fills the {{name}} numbers of notes/fig12/note/paper.html from note_numbers.py and writes the note into guinness-kaggle.html', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/note/paper\.html', 'Fig. 12 note: the source of the note of guinness-kaggle.html, its computed numbers written as {{name}}', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/note-numbers\.json', 'Fig. 12 note: the numbers note_numbers.py printed, name, value and printed text', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/readers/.+\.md', 'Fig. 12 note: the marks of an independent reader, or the derivation checker\u2019s table, for one round of the note', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/handoff-jax/07-diagnosis\.md', 'Fig. 12 in JAX: diagnosis of five open items after the note (lean readings, rim points, kerb residue, numerical damping, the Play button)', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig13/ratio-study/post_run3\.py', 'Fig. 13: merges the Kaggle runs 2 and 3 of the proportions study (41 + 56 maps) with loud checks, proves K = X^2 + Y^2 on the axes, measures the streak angle and chaotic share, and writes the 9 x 9 contact sheet.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'notes/fig13/ratio-study/r2_store\.py', 'Fig. 13: stores every file of the proportions study in Cloudflare R2 (never overwrites a key, reads each upload back and compares its SHA-256) and writes the index the page reads.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'notes/fig(\d\d)/.+', lambda m: 'Fig. %d: a measuring script of the review, or its saved output.' % int(m.group(1)), 'docs/notes.md'),
    # root of the app
    (r'AGENTS\.md', "The maintainer's summary: ownership, layout, design rules, folds, the data pipeline, platform quirks.", 'docs/build-and-deploy.md'),
    (r'CLAUDE\.md', 'How Numa expects an AI assistant to work on the project.', 'docs/build-and-deploy.md'),
    (r'index\.html', 'The home page: CV, research, simulation plates, index; also the build entry page.', 'docs/pages.md'),
    (r'package\.json', 'Build declaration: vite build; template dependencies.', 'docs/build-and-deploy.md'),
    (r'vite\.config\.ts', 'Vite settings: relative base, output folder from the platform.', 'docs/build-and-deploy.md'),
    (r'tsconfig\.json', 'TypeScript settings for src/ (template; unused by the site).', 'docs/build-and-deploy.md'),
    (r'tailwind\.config\.js', 'Tailwind settings (template; unused by the site).', 'docs/build-and-deploy.md'),
    (r'postcss\.config\.js', 'PostCSS settings (template; unused by the site).', 'docs/build-and-deploy.md'),
    (r'src/main\.ts', 'Template script entry; index.html does not load it.', 'docs/build-and-deploy.md'),
    (r'src/styles\.css', 'Template Tailwind directives; unused.', 'docs/build-and-deploy.md'),
    (r'wrangler\.jsonc', 'Cloudflare settings: the Worker phyein-usul, the dist/ folder, the custom domains phyeinusul.com and www.', 'docs/usul.md'),
    (r'public/_redirects', 'Each page at its short address (x, folder/, /), for Cloudflare with html_handling none; written by tools/redirects.py, read by Cloudflare, never served.', 'docs/usul.md'),
    (r'public/_headers', 'Response headers Cloudflare sets on phyeinusul.com: security headers on every file, a year of caching for font files; read by Cloudflare, never served.', 'docs/usul.md'),
    (r'public/images/phyein-usul-mark\.svg', 'The Phyein Usul logo: above the name on the home page, linking home in the top bar of the other pages.', 'docs/assets.md'),
    # pages
    (r'public/simulations\.html', 'The simulations catalog: one titled fold card per simulation, search and chips.', 'docs/pages.md'),
    (r'public/portfolios\.html', 'The Portfolios page: the two research projects.', 'docs/pages.md'),
    (r'notes/lucretius/STATE\.md', 'State of the chat that builds the Lucretius page: what is live, what is in progress, the rules it follows.', 'notes/lucretius/README.md'),
    (r'notes/lucretius/README\.md', 'Lucretius I 146-224 kept for the site: sources, corrections, what is where.', 'notes/lucretius/README.md'),
    (r'notes/lucretius/poem-146-224\.json', 'Lucretius I 146-224 per Latin sentence: Latin, Leonard (English), Diels (German), cut from the sources.', 'notes/lucretius/README.md'),
    (r'notes/lucretius/extract\.py', 'Cuts Lucretius I 146-224 out of the downloaded sources without retyping.', 'notes/lucretius/README.md'),
    (r'notes/lucretius/make_bg\.py', 'Draws the background tiles of the Lucretius page: currents and atoms (default), fractal branches, Weierstrass lines, spiral tendrils.', 'docs/pages.md#the-poem-page-lucretiushtml-10-november-2026-rebuilt-11-november-2026'),
    (r'public/images/lucretius/bg-[a-d][-a-z]*\.svg', 'Background tiles of the Lucretius page (d: currents and atoms; a to c: margin strips; all at ?bg=), written by notes/lucretius/make_bg.py.', 'docs/pages.md#the-poem-page-lucretiushtml-10-november-2026-rebuilt-11-november-2026'),
    (r'public/scripts/bg-scenes\.js', 'Living scenes: ten small moving pictures (forest, iron powder, harmonica, spinners, mixing, chip, letters, seeds, swerve, shores), each mounted in its own place by data-bg.', 'docs/scripts/bg-scenes.md'),
    (r'public/styles/bg-scenes\.css', 'Holders of the living scenes: top, fixed and band.', 'docs/scripts/bg-scenes.md'),
    (r'docs/scripts/bg-scenes\.md', 'How the living scenes are placed and run, and where each one is.', 'docs/scripts/bg-scenes.md'),
    (r'public/styles/lucretius-deco\.css', 'Lucretius page backgrounds by address (?bg=a|b|c|d); none by default.', 'docs/pages.md#the-poem-page-lucretiushtml-10-november-2026-rebuilt-11-november-2026'),
    (r'notes/lucretius/make_home\.py', 'Writes the Lucretius band of the home page from the first four sentences.', 'notes/lucretius/README.md'),
    (r'notes/lucretius/make_page\.py', 'Writes public/lucretius.html: Lucretius I 146-224 in four columns (Latin, Leonard, Diels, Arabic).', 'notes/lucretius/README.md'),
    (r'notes/lucretius/poem-ar-146-224\.json', 'The Arabic of Lucretius I 146-224 (tenth version, free verse, fully vowelled), translated from the Latin for this site.', 'notes/lucretius/README.md'),
    (r'public/lucretius\.html', 'The poem page: Lucretius I 146-224 in four columns, Latin, English, German, Arabic (written by make_page.py; /de/ and /ar/ differ only in the words around the poem).', 'docs/pages.md#the-poem-page-lucretiushtml-10-november-2026-rebuilt-11-november-2026'),
    (r'public/robots\.txt', 'Instructions for search-engine crawlers.', 'docs/pages.md'),
    (r'public/cv/index\.html', 'The CV page (phyeinusul.com/cv/): both pages of the CV as images, with Open and Download PDF.', 'docs/pages.md'),
    (r'public/cv/Numa_Koudsie_CV\.pdf', 'The CV as a two-page PDF (German, then English), linked from the CV page.', 'docs/pages.md'),
    (r'public/cv/cv-(de|en)\.webp', 'One page of the CV rendered at 170 dpi, shown on the CV page.', 'docs/pages.md'),
    (r'public/simulations/double-inverted-pendulum\.html', 'Project 05 · Balancing Two Rods on a Cart (Fig. 11 from 3 to 4 November 2026), in vacuum and air since 7 November 2026: the real-time simulation, its data panel, walkthrough and lecture note; listed on the Projects page, kept at this address so that its German and Arabic pages are generated with the simulations.', 'docs/simulations/fig11-double-inverted-pendulum.md'),
    (r'public/simulations/rods-in-liquid\.html', 'Project 06 · Balancing Two Rods in a Liquid (7 November 2026): project 05\'s script with its own settings, a machine that can swing the rods up in water, glycerol and honey, a slim cart, and the controller told the flow; data panel, walkthrough dipc and lecture note.', 'docs/simulations/project06-rods-in-liquid.md'),
    # Fig. 13 (8 November 2026): the momentum-space page, the flower hunt, the dashboard and the films; English only
    (r'public/simulations/momentum-spirographs\.html', 'Fig. 13 · Spirographs in Momentum Space: a live grid of double pendulums, each kicked with the (p1, p2) of its cell, drawn as long exposures over the chaos map.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/flower-hunt\.html', 'Fig. 13 study · The Flower Hunt: closed flowers and butterflies found as periodic orbits by Newton\'s method, a test bench and study notes.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/butterfly-dashboard\.html', 'Fig. 13 dashboard · The Wave and the Circle: the complex plane of the motion, its height and sideways position against time joined by straight lines, and the paper turned until each wave is the circle again (a wheel, the butterfly).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/(bell|turning|together|dive|eye|axes|derive|ruler)\.html', lambda m: 'Fig. 13 film that plays live in the browser, generated by tools/fig13/gift/publish_films.py from tools/fig13/gift/' + {'bell': 'butterfly3d', 'turning': 'morph', 'together': 'together', 'dive': 'dive', 'eye': 'eye', 'axes': 'axes', 'derive': 'derive', 'ruler': 'ruler'}[m.group(1)] + '.html; do not edit.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/watch-wall\.html', 'Fig. 13 films 14 (One kick, one map, one book) and 15 (?which=c, A swing you can’t predict): plays the rendered MP4 from R2 under the films-panel protocol (FILM.frames, renderFrame, __ready); written by hand, not generated.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/organiser/(part5\.html|integrate\.py|part5_figures\.py|fig-width\.svg|fig-watch\.svg|fig-curveb\.svg|eye_long\.py|fig-eyelong\.svg|poster14\.html|poster15\.html|curve_b\.py|part5_check\.cjs)', lambda m: 'Fig. 13 Part V (the parting time): ' + {'part5.html': 'the source of Part V, sections 40 to 55, with @FIG_*@ slots for its SVG figures', 'integrate.py': 'puts Part V, its contents entries and film 14 into momentum-spirographs.html, each replacement asserted unique', 'part5_figures.py': 'draws Figures 50.1 and 42.1 and refits the width exponent from the stored widths (read with git show from the branch fig13-fractal-time, not copied)', 'fig-width.svg': 'Figure 50.1, width of the chaotic layer against energy', 'fig-watch.svg': 'Figure 42.1, share of the eye parted against watch length', 'poster14.html': 'the poster of film 14, rendered to public/images/fig13/films/14.webp', 'poster15.html': 'the poster of film 15 (a pendulum and its twin, integrated in the page), rendered to public/images/fig13/films/15.webp', 'curve_b.py': 'checks the 48 maps of curve B (canti48), from the stored frames.json or from the Kaggle run log, and draws Figure 53.1, the parted share along the curve', 'fig-curveb.svg': 'Figure 53.1, share of strikes parted within 31.9 s along curve B', 'part5_check.cjs': 'browser check of Part V: typesetting, equation tags 70 to 94, contents links, four film videos, film 14 in the panel', 'eye_long.py': 'checks the survey numbers of the merged 1024 eye watched to 3900 s and draws Figure 54.1, the share parted against watch time', 'fig-eyelong.svg': 'Figure 54.1, share of the 823,471 starting points parted against the time on the watch'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/orbit24\.json', 'The closed 24-petal butterfly orbit (theta1, theta2 over one period), copied from tools/fig13/gift/ by publish_films.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/dive/dive\.(json|bin)', lambda m: 'Data of the dive film, copied by publish_films.py: ' + {'json': 'the 9 x 9 grid of kicks and the butterfly\'s momenta', 'bin': 'float32 angles of the 81 pendulums, 400 samples per second for 9 s'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/chaos-map-rods-P20\.png', 'Fig. 13: the chaos map of momentum space (equal rods, P = 20 kg m^2/s), written by tools/fig13/map_png.py from chaos_map.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-engine\.js', 'Fig. 13: the general double pendulum (Hamilton\'s equations, RK4) and the long-exposure plate, shared by the Fig. 13 pages.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/(reem|farashatuki)(-night)?\.svg', lambda m: 'Fig. 13: the word ' + ('رِيمْ' if m.group(1) == 'reem' else 'فَرَاشَتُكِ') + ' as calligraphed in the gift film, ' + ('rose for the dark films panel' if m.group(2) else 'in wine') + '; written by tools/fig13/calligraphy_svg.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/films/eye-v4\.webp', 'Fig. 13: poster of Figure 20.4 (was 54.3), the film "The eye, in time" (v4), a frame of the film at 182 s.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/films/canti48\.webp', 'Fig. 13: poster of Figure 10.2, the curve-B film (canti48-kick-smooth.mp4), its frame at 5 s.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/films/(\d+)\.webp', lambda m: 'Fig. 13: still of film ' + m.group(1) + ' for the films panel, from the film itself (tools/fig13/film_posters.cjs).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/gallery\.html', 'Fig. 13: the player of the films panel, fifteen films in turn; generated by tools/fig13/gift/film_page.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/calligraphy_svg\.py', 'Fig. 13 generator: the two calligraphed words of the gift as SVG, from tools/fig13/gift/reem.json.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/layout_inventory\.cjs', 'Fig. 13 check: inventory of everything on momentum-spirographs.html (sections, headings, figures, media, inputs, links, equation numbers, text hashes, scripts, test hooks), read in headless Chromium.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/layout_diff\.py', 'Fig. 13 check: compares two layout inventories; fails if anything of the first is missing from the second, lists what was added.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/layout_check\.cjs', 'Fig. 13 check: the 81 (mu, lam) positions of the ratio figure, its scale taps and slider fill, pointer sweep, word rate, film chips, page overflow.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/film_posters\.cjs', 'Fig. 13 generator: a still and the length of each film of the films panel, in headless Chromium.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-sheet-worker\.js', 'Fig. 13: the sheet\'s worker, integrating the grid of pendulums on a second thread; rk4n and tip copied from the page (checked by tools/fig13/sheet_worker_check.cjs).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/sheet_worker_check\.cjs', 'Fig. 13 check: fails if the sheet worker\'s rk4n or tip differ from the page\'s.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-hunt-data\.js', 'Fig. 13: the flowers and butterflies of the flower hunt, written by tools/fig13/hunt_export.py; do not edit.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/(chaos_map|map_png|hunt|hunt_inspect|hunt_export|butterfly)\.py', lambda m: 'Fig. 13 generator: ' + {'chaos_map': 'the chaos map of momentum space (twin pendulums, numba)', 'map_png': 'the chaos map as a PNG in the house palette', 'hunt': 'the flower hunt: g = 0 theory, scans and Newton\'s method for closed orbits', 'hunt_inspect': 'Poincare sections and Floquet traces of the hunted orbits', 'hunt_export': 'writes public/scripts/fig13-hunt-data.js', 'butterfly': 'the butterflies (one-petal resonance) closed by Newton\'s method, with their stability'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/(orbit|dive_data|publish_films)\.py', lambda m: 'Fig. 13 films: ' + {'orbit': 'exports one closed butterfly orbit (orbit24.json) with its checks', 'dive_data': 'integrates the 9 x 9 grid of kicks of the dive film (dive.bin, regenerated, about 47 s)', 'publish_films': 'copies the films into public/simulations/fig13/ where they play live'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/(butterfly3d|morph|together|dive)\.html', lambda m: 'Fig. 13 film source (' + {'butterfly3d': 'the bell above the floor, 3-D', 'morph': 'turning the paper: a wheel, the butterfly', 'together': 'six pictures on one clock, wide and phone layouts', 'dive': 'from a kick to a butterfly, phone first'}[m.group(1)] + '); render.cjs writes its frames.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'(public/simulations/fig13|tools/fig13/gift)/reem\.json', 'Arrows (Fourier terms) and outlines of the words of the gift film, written by tools/fig13/gift/reem_data.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/reem\.html', 'Fig. 13 gift film source (For رِيمْ, phone first): the name (traced from the reference plate) and فَرَاشَتُكِ (Amiri) written by 640 turning arrows each, gold on navy or ink on paper.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/(reem_data|calligraphy)\.py', lambda m: {'reem_data': 'Fig. 13 gift: the Fourier terms of each word\'s outline (640 arrows), checked against the outline', 'calligraphy': 'Fig. 13 gift: outlines of Arabic words, shaped by HarfBuzz, flattened by fontTools'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/fonts/(NotoNastaliqUrdu-wght\.ttf|OFL-NotoNastaliqUrdu\.txt)', lambda m: 'Noto Nastaliq Urdu, the calligraphy font of the gift film (Google Fonts, SIL Open Font License 1.1): ' + ('the font' if m.group(1).endswith('ttf') else 'its licence') + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/(reem|construction|catch)\.html', lambda m: 'Fig. 13 film player (generated by tools/fig13/gift/film_page.py; do not edit): ' + {'catch': 'the catch, drawn live', 'reem': 'the eight films in order, drawn live, starting with the gift For رِيمْ (?part=k starts at part k)', 'construction': 'the butterfly built by hand, drawn live'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/catch\.html', 'Fig. 13 film source (phone first): catching the butterfly with a motor at the top pin, from chaos; the motion is computed live by pendulum.js.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/film\.html', 'Fig. 13: the whole gift as one film drawn live (generated by tools/fig13/gift/film_page.py; do not edit).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/live-(gift|construction|catch)\.html', lambda m: 'Fig. 13 live film (generated by publish_films.py; do not edit): ' + m.group(1) + ', played by film.html.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/reem\.json', 'Fig. 13: the Fourier terms of the two words, copied by publish_films.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'(public/simulations/fig13|tools/fig13/gift)/pendulum\.js', 'Fig. 13: the double pendulum and the motor controller computed live in the browser (the films reem, construction, catch); copied to the site by publish_films.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/fonts/(.+)', lambda m: 'Instrument Sans for the live films (copied by publish_films.py): ' + m.group(1) + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/butterfly-catch\.html', 'Fig. 13: catching the butterfly, the live interactive catch and its lecture note (theory and method); body from tools/fig13/catch_note_body.html.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/fig13_note\.html', 'Fig. 13: Part I of the page\'s lecture note (the sheet and the eye); build_page.py joins it with the other parts into momentum-spirographs.html.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/butterfly_note\.html', 'Fig. 13: the section of the lecture note on the butterfly as a machine (strike, speeds, forces); joined in by build_page.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/build_page\.py', 'Fig. 13: since 12 December 2026 only hands over to story_build.py (it joined five notes into the article until then); --check.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/curveb_v2/(film|contact|proof|v2)\.py', 'Fig. 13 Figure 10.2: the curve-B film repainted on colour scale v2 from the 48 stored parting-time maps (film, contact sheet, scale proof, the v2 colour function).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/films/canti48-v2\.webp', 'Fig. 13: poster of Figure 10.2, the curve-B film on colour scale v2.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/capture\.cjs', 'Fig. 13 PDF: stills of the thirteen live films, captures of the five stations and older film pages, the three subpages printed (reads the live site).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/stills\.py', 'Fig. 13 PDF: stills cut by ffmpeg from the recorded films in R2 (Film 14 v2, Film 15, Figure 10.2 v2, Film 13, Figure 20.4 v4).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/book\.cjs', 'Fig. 13 PDF: the main page printed by Chromium with cover, contents (page numbers from a second pass), film entries and station captures.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/assemble\.py', 'Fig. 13 PDF: joins the page, the subpages and the derivation PDF; bookmarks, page numbers.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/check\.py', 'Fig. 13 PDF: checks targets, figure labels, raw TeX, links and text off the page; writes page pictures to look at.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/upload\.py', 'Fig. 13 PDF: stores the checked PDF in R2 under data/fig13/pdf/<date>/ and reads it back (tools/sims/r2.py).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/shrink\.py', 'Fig. 13 PDF: shrinks the stills and captures to about 200 dpi of their printed size before printing.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/live_check\.py', 'Fig. 13 PDF: downloads each stored PDF through phyeinusul.com/r2/ and compares size and SHA-256 with the R2 index.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/names\.py', 'Fig. 13 PDF: prints the named destinations of a PDF with their pages (where each #id landed).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/films\.json', 'Fig. 13 PDF: title and what you will see for each of the fifteen films, with where the words come from.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/land\.yml', 'Fig. 13 PDF: temporary workflow for transit branches film-transit-pdf-* (never on main): build, check, and with transit/upload store in R2.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/pdf/README\.md', 'Fig. 13 PDF: how the one-file PDF of the page and its subpages is built, checked and stored.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/story_build\.py', 'Fig. 13: writes the story (chapters 0-21, appendices A-C in notes/fig13/readability/chapters/) into the article of momentum-spirographs.html, links and old anchors asserted; --check.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/story_inventory\.py', 'Fig. 13: inventory of the page (figures, films, stations, links, images, ids) and --compare of two inventories, for the story conversion.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/story_check\.cjs', 'Fig. 13: headless-Chromium check of the story page (KaTeX, raw maths, anchors, old ids, films, stations, film 14, overflow, failed requests).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/story/fig-(valley|catch-phases)\.svg', 'Fig. 13: the two SVG figures kept from the earlier article (Figure 9.1, the valley; Figure B.1, the catch phases), put in by story_build.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/catch_stats\.cjs', 'Fig. 13: the catch statistics of the lecture note from the browser\'s own pendulum.js, in Node (random starts, the basin, one strike; any step size and seed).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/(closed_map|closed_pin|closed_stability|catalogue_build)\.py', 'Fig. 13: the closed orbits of the sheet: family lines by sign changes between neighbouring strikes, exact strikes by bisection, stability index, and the catalogue data file.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-catalogue(-data)?\.js', 'Fig. 13: the catalogue of closed drawings, 228 closed orbits drawn live from their strikes, sortable, with a viewer and a push test.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/(kaggle_fractal|render_fractal|render_stability)\.py', 'Fig. 13: the chaos map fine and deep on Kaggle GPUs (whole sheet and eye at 3840 x 2160, six nested zooms to 32,768x) and the renderers for it and for the stability of the closed-orbit families.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/eye_thumb\.py', 'Fig. 13: draws the card picture images/sims/momentum-spirographs.webp, the eye of the chaos map with its energy ellipses and fold lines.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-ratios\.js', 'Fig. 13: the pendulum\'s proportions (section #ratios): two slider sets, mu and lambda (with watch and offset) and m, l, g, each showing a stored chaos map with its energy curves and fold lines drawn from the stored coefficients.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/data/fig13/ratios/index\.json', 'Fig. 13: the index of the proportions study in Cloudflare R2 (key, size and SHA-256 of the 97 pictures, maps.json, the 97 raw arrays, the Kaggle outputs and checks; written by notes/fig13/ratio-study/r2_store.py); the page checks every file against it.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/kaggle_ratio_study\.py', 'Fig. 13: the 41 chaos maps of the proportions study on Kaggle GPUs (25 over mu and lambda on spin and fold axes, two watch times, one offset, 13 over m, l, g), the measure of chaos_map.py, checked against the processor.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/ratio_study_check\.wl', 'Fig. 13: Wolfram Language check of the derivation for any two uniform rods (mass matrix, natural units, thresholds, spin and fold, shear 3/(2 lambda), streak angle).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-straight\.js', 'Fig. 13: the eye, straightened: the chaos map as struck, on spin and fold axes, and unrolled by direction and energy, with explanations and a pinned strike.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/eye-(struck|spin-fold|unrolled)\.webp', 'Fig. 13: pictures of section #straight, written by tools/fig13/spin_fold.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-families\.js', 'Fig. 13: where the repeating motions live (family lines by kind and by stability, the fine chaos map) and the zoom into the fractal border; shows stored pictures and explains them.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/images/fig13/(families-(petals|stability)|chaos-(sheet|eye)-fine|chaos-zoom\d)\.webp', 'Fig. 13: pictures of section #families: family lines of closed orbits by petals and by stability, the fine GPU chaos maps and six zooms into the border.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'notes/fig13/derivation/(straightening\.md|straightening\.pdf|build\.cjs)', 'Fig. 13: the lecture notes on the eye in three acts (what the map is, why it leans and how to read it straight, why 60 degrees) with a summary answering seven questions: source, typeset 17-page PDF, and the build script (KaTeX, Latin Modern, numbered sections, equations and figures).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/spin_fold_check\.wl', 'Fig. 13: symbolic check (Wolfram Language) of the spin and fold transformation, its inverse, its shear, and the 60 degree streaks.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/spin_fold\.py', 'Fig. 13: the eye redrawn in spin and fold coordinates, where the energy ellipses are circles and the streaks sit at 60 degrees.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/derivation_numbers\.py', 'Fig. 13: every number of the lecture notes on the eye (straightening.md), computed exactly in SymPy with checks that raise if a formula fails.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/derivation_figs\.py', 'Fig. 13: the figures of the lecture notes on the eye as SVG, drawn from the formulas; with --page the same drawings written inline into the Fig. 13 page.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/families_ground\.py', 'Fig. 13: shares of stable, neutral and unstable closed orbits and how many of each lie on chaotic ground.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/scripts/fig13-eye\.js', 'Fig. 13: how the eye is built, an animation in five steps and the graph of chaos against energy, both read from the chaos map.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/catch_targets\.cjs', 'Fig. 13: the catch measured for every pattern of PEND.TARGETS (ten flowers, four butterflies) from the browser\'s own pendulum.js, in Node: held or not, time from the press, hold torque.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/release_check\.py', 'Fig. 13: how long released pendulums stay on the butterfly, by DOP853, from the runs written by catch_stats.cjs.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/catch_note_body\.html', 'Fig. 13: the body of butterfly-catch.html (the catch lecture note); assembled with the house head and header.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/film_page\.py', 'Fig. 13: writes public/simulations/fig13/film.html, the whole gift drawn live.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/construction\.html', 'Fig. 13 film source (phone first): the construction by ruler of a wheel and of the butterfly from h(t) and x(t), the two time axes joined by a mitre.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/fonts/(Amiri-Regular\.ttf|OFL-Amiri\.txt)', lambda m: 'Amiri (Khaled Hosny; SIL Open Font License 1.1), the Naskh of فَرَاشَتُكِ in the gift film and the master model of qalam2/3.py: ' + ('the font' if m.group(1).endswith('ttf') else 'its licence') + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/(qalam|qalam2|qalam3|skeleton|ref_trace|plate)\.py', lambda m: 'Fig. 13 gift calligraphy: ' + {'qalam': 'a simulated reed pen and a first hand-made sketch of the name (superseded)', 'qalam2': 'reed strokes over a master model, a mirror composition (rejected by Numa)', 'qalam3': 'reed re-inking of a whole word (falls short of the model; kept as a record)', 'skeleton': 'centre lines of a word in a model font', 'ref_trace': 'vector outlines of the ink in the reference plate Numa chose', 'plate': 'the traced word as gold-on-navy and paper plates'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/farashatuki\.json', 'The outlines of فَرَاشَتُكِ traced from the Diwani plate Numa chose on 9 November 2026 (farashatuki_trace.py); the source of the word in the gift film.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/(farashatuki|farashatuki_v2|farashatuki_trace)\.py', lambda m: 'Fig. 13 gift: ' + {'farashatuki': 'فَرَاشَتُكِ written in the hand of the traced رِيمْ (rejected by Numa: disconnected letters)', 'farashatuki_v2': 'three compositions of فَرَاشَتُكِ in that hand (shown, not used)', 'farashatuki_trace': 'traces فَرَاشَتُكِ from the Diwani plate Numa chose (gold on a dark board) into farashatuki.json'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/fonts/(instrument-sans-400\.woff2|instrument-sans-500\.woff2|OFL-InstrumentSans\.txt)', lambda m: 'Instrument Sans (SIL Open Font License 1.1), the labels and numbers of the gift and construction films at Numa\'s request (9 November 2026), digits made tabular: ' + ('its licence' if m.group(1).endswith('txt') else 'weight ' + m.group(1)[16:19]) + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/(butterfly_physics|butterfly_control)\.py', lambda m: 'Fig. 13: ' + {'butterfly_physics': 'the butterfly studied physically (the strike, speeds, the pull on the top pin, exact Floquet multipliers, twins, long runs, a map of strikes)', 'butterfly_control': 'a motor at the top pin catches the pendulum and holds it on the butterfly (periodic LQR along the orbit; pump, wait, catch)'}[m.group(1)] + '.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/reem_ref\.json', 'The outlines of رِيمْ traced from the reference plate Numa chose (ref_trace.py); the source of the name in the gift film.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'\.claude/skills/([a-z-]+)/(.+)', lambda m: 'Skill ' + m.group(1) + ': ' + m.group(2) + ' (a method written down for Claude sessions; the family of explainer-film, see its SKILL.md).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/straightening-derivation\.pdf', 'Fig. 13: the lecture notes on the eye as a 17-page PDF, linked from sections #eye and #straight; a copy of notes/fig13/derivation/straightening.pdf.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/act1\.html', 'Fig. 13 film A, "What the map is" (Act I, 1080 x 1920): a strike sets two angular momenta, the twin test, every strike, where gravity is, gravity off as an air-hockey table. Awaiting a verdict; not on the site.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/act2\.html', 'Fig. 13 film B, "Why it leans" (Act II): the tie, the lean, the two pushes by energy, the other angles, spin and fold, the strikes renamed, the striking machine, the machine with no tie. Awaiting a verdict; not on the site.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/act3\.html', 'Fig. 13 film C, "Why 60 degrees" (Act III): the folded stick, the valley of the elbow, 55 and 65 degrees, the border on the sheet, gravity back on, the whole eye. Awaiting a verdict; not on the site.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/derive2\.html', 'Fig. 13 film D, "The eye, derived" in seven chapters that follow the lecture notes. Awaiting a verdict; not on the site.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/derive\.html', 'Fig. 13 film "The eye, derived step by step" (1080 x 1920): the derivation of the momentum map and its straightening in 48 steps, with typeset equations.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/axes\.html', 'Fig. 13 film "Spin and fold in a real pendulum" (1080 x 1920): what the straightened axes mean for real pendulums, gravity off and on, and the machine with no tie.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/ruler\.html', 'Fig. 13 film 13 source, "A ruler for the pendulum" (1080 x 1920, 40 scenes, 9:03): the ellipse, dome and islands films in one story, with the algebra computed on screen and the Jacobi metric derived step by step; reads islands_combined.json; 57 checks.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/fig13/ruler/islands_combined\.json', 'Data of film 13 (A ruler for the pendulum), copied by publish_films.py: the Kaggle output fig-13-islands-film-data v4 (rows every 0.01 s for the two kicks, strobe points of 290 motions, the Jacobi bend test, neighbours and curvature).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/eye\.html', 'Fig. 13 film "Why the map is an eye" (1080 x 1920): one strike as a point, the twin test, the map filling dot by dot, pupil and iris, then the exact shear, stretch and turn to spin and fold, and back.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/render\.cjs', 'Fig. 13 films: renders a film page frame by frame in headless Chromium (needs a local server on port 8766).', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/orbit24\.json', 'The closed 24-petal butterfly orbit, written by orbit.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/dive/dive\.json', 'The dive film\'s grid of kicks and the butterfly\'s momenta, written by dive_data.py.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'tools/fig13/gift/dive/\.gitignore', 'Keeps dive.bin (regenerated by dive_data.py) out of the repository.', 'docs/simulations/fig13-momentum-spirographs.md'),
    (r'public/simulations/.+\.html',
     lambda m: ('Fig. %d · %s: the simulation, its data panel, walkthrough and lecture note.' if 'double-inverted' not in m.group(0) else 'Fig. %d · %s: the real-time simulation, its walkthrough and lecture note (no data panel).') % SIMS[m.group(0)][::2]
     if m.group(0) in SIMS else 'Simulation page not registered in catalog.js.',
     lambda m: sim_doc(SIMS[m.group(0)][0], SIMS[m.group(0)][1]) if m.group(0) in SIMS else None),
    # shared scripts and styles
    (r'public/scripts/sim\.js', 'Shared helpers of the simulation pages: KaTeX typesetting of the notes, the walkthrough engine.', 'docs/scripts/sim.md'),
    (r'public/scripts/dataset\.js', 'Sim.dataset(): the one named data store each simulation writes its numbers into.', 'docs/scripts/dataset.md'),
    (r'public/scripts/dp-film\.js', 'Fig. 2b, the double pendulum\u2019s flip-time film: plays the film computed on Kaggle (read from R2 through simdata.js), pins a start, reads its stored map value, checks it with the page\u2019s own RK4 and the film pixel, and hands the start to the live simulation.', 'docs/simulations/fig02-double-pendulum.md'),
    (r'public/scripts/simdata\.js', 'SimData: the one loader of stored simulation data for every page: newest live generation of a simulation and format, files from the repository or R2, byte ranges, SHA-256 checked, once per visit, report for the live check.', 'docs/scripts/simdata.md'),
    (r'tools/sims/test_simdata\.cjs', 'Test of simdata.js: a local server with stored generations and headless Chromium, 14 cases (choice of generation, addresses, files, parts, fingerprints, cache, retry, report).', 'docs/scripts/simdata.md'),
    (r'public/scripts/twoway\.js', 'The solved, two-way fluid of projects 05 and 06 (offered on 06 since 7 November 2026): a tank as deep as the cart (its size set by the page through setCart), 2D Navier–Stokes on a MAC grid, the cart coupled through the pressure, the rods as lines of forces; runs the page\'s 1 ms machine steps inside its 20 ms fluid steps.', 'docs/scripts/twoway.md'),
    (r'public/scripts/curve\.js', 'Parameter curves: a knob that moves by itself along a chosen or drawn curve while the figure runs; writes every number into the page\'s store.', 'docs/scripts/curve.md'),
    (r'public/scripts/datalog\.js', 'The data panel as a bookkeeper: headline, ledger table, books, Read values, Check, Record one round, Save (.npz + CSV).', 'docs/scripts/datalog.md'),
    (r'public/scripts/ledger/([a-z0-9-]+)\.js', lambda m: 'The data panel\'s ledger of %s: headline, sections in causal order, books, checks of the numbers copied from the run.' % m.group(1), 'docs/scripts/datalog.md'),
    (r'public/scripts/fold\.js', 'Fold-out sections on every page: pinned header bands, remembered state, Expand/Collapse all.', 'docs/scripts/fold.md'),
    (r'public/scripts/catalog\.js', 'The registry of simulations (SIMULATIONS, SIM_FIELDS, SIM_TOOLS) that the catalog page draws.', 'docs/scripts/catalog.md'),
    (r'public/scripts/walk/([a-z0-9-]+)\.js',
     lambda m: ('"From symbols to code" for Fig. %d · %s.' % WALKS[m.group(1)]) if m.group(1) in WALKS
     else 'Walkthrough file that no simulation page names in data-walk.', 'docs/scripts/walk.md'),
    (r'public/styles/site\.css', 'Design of the home, catalog and Portfolios pages: tokens, top bar, sections, cards.', 'docs/styles.md'),
    (r'public/styles/sim\.css', 'Design of the simulation pages: stage, controls, readouts, walkthrough; imports paper.css and KaTeX.', 'docs/styles.md'),
    (r'public/styles/paper\.css', 'Lecture notes set like LaTeX: Latin Modern, numbered equations, figures, abstract box.', 'docs/styles.md'),
    (r'public/styles/catalog\.css', 'The catalog entries (paper abstracts) on the simulations page.', 'docs/styles.md'),
    (r'public/styles/data\.css', 'The data panel (headline, ledger table, books) and the Read values strip.', 'docs/styles.md'),
    (r'public/styles/fold\.css', 'The fold-out sections: cards, header bands, toggles, Expand/Collapse all.', 'docs/styles.md'),
    (r'public/styles/portfolio\.css', 'The project cards and figure plates of the Portfolios page.', 'docs/styles.md'),
    # vendor, fonts, images
    (r'public/vendor/three/three\.module\.min\.js', 'three.js 0.170.0, the WebGL 3D library (ES module), for the lit views of Fig. 14.', 'docs/assets.md'),
    (r'public/vendor/three/MarchingCubes\.js', 'three.js 0.170.0 addon MarchingCubes, here for its edge and triangle tables (import path set to the local three.module.min.js).', 'docs/assets.md'),
    (r'public/vendor/three/LICENSE', 'The MIT licence of three.js.', 'docs/assets.md'),
    (r'public/vendor/katex/katex\.min\.js', 'KaTeX 0.16.11, the maths typesetter.', 'docs/assets.md'),
    (r'public/vendor/katex/katex\.min\.css', 'KaTeX glyph layout and font rules (woff2 only).', 'docs/assets.md'),
    (r'public/vendor/katex/contrib/auto-render\.min\.js', 'KaTeX extension that typesets every \\( \\) and \\[ \\] in a part of the page.', 'docs/assets.md'),
    (r'public/vendor/katex/fonts/KaTeX_.+\.woff2', 'A KaTeX typeface (woff2).', 'docs/assets.md'),
    (r'public/vendor/katex/LICENSE', 'MIT licence of KaTeX.', 'docs/assets.md'),
    (r'public/fonts/lm/lmroman10-.+\.woff2', 'A face of Latin Modern Roman, the typeface of the lecture notes.', 'docs/assets.md'),
    (r'public/fonts/lm/GUST-FONT-LICENSE\.TXT', 'Licence of Latin Modern (GUST Font License 1.0).', 'docs/assets.md'),
    (r'public/fonts/plex\.css', 'IBM Plex Mono, Sans and Serif, served by the site itself: the @font-face rules site.css imports.', 'docs/assets.md'),
    (r'public/fonts/instrument-plex\.css', 'Instrument Serif, IBM Plex Sans and Mono, served by the site itself: the @font-face rules sim.css, catalog.css and the project copies import.', 'docs/assets.md'),
    (r'public/fonts/OFL-IBM-Plex\.txt', 'Licence of IBM Plex (SIL Open Font License 1.1).', 'docs/assets.md'),
    (r'public/fonts/OFL-Instrument-Serif\.txt', 'Licence of Instrument Serif (SIL Open Font License 1.1).', 'docs/assets.md'),
    (r'public/fonts/arabic\.css', 'Amiri and Noto Naskh Arabic, served by the site itself: the @font-face rules of the Arabic pages.', 'docs/assets.md'),
    (r'public/fonts/OFL-Amiri\.txt', 'Licence of Amiri (SIL Open Font License 1.1).', 'docs/assets.md'),
    (r'public/fonts/OFL-Noto-Naskh-Arabic\.txt', 'Licence of Noto Naskh Arabic (SIL Open Font License 1.1).', 'docs/assets.md'),
    (r'public/fonts/amiri/amiri-(400|700)-arabic\.woff2', lambda m: 'Amiri %s, cut to the Arabic blocks.' % m.group(1), 'docs/assets.md'),
    (r'public/fonts/noto-naskh-arabic/noto-naskh-arabic-wght-arabic\.woff2', 'Noto Naskh Arabic, variable weight 400 to 700, cut to the Arabic blocks.', 'docs/assets.md'),
    (r'public/fonts/(ibm-plex-mono|ibm-plex-sans|ibm-plex-serif|instrument-serif)/.+\.woff2',
     lambda m: 'A face of ' + {'ibm-plex-mono': 'IBM Plex Mono', 'ibm-plex-sans': 'IBM Plex Sans', 'ibm-plex-serif': 'IBM Plex Serif',
                               'instrument-serif': 'Instrument Serif'}[m.group(1)] + ' for one script range (name: weight, i for italic, range).', 'docs/assets.md'),
    (r'public/images/fig11/fig-(machine|ends|strut|motor)\.webp',
     lambda m: 'Figure of Double Pendulum under Control, rendered in Blender by tools/fig11/: ' + {'machine': 'the whole machine', 'ends': 'the strut\u2019s two joints', 'strut': 'the strut cut open', 'motor': 'the magnet track and the coil'}[m.group(1)] + '.', 'docs/simulations/fig11-pendulum-control.md'),
    (r'tools/fig11/rig\.py', 'Blender scenes for Double Pendulum under Control: the whole machine, the strut cut open, the motor (bpy 5.2).', 'docs/simulations/fig11-pendulum-control.md'),
    (r'tools/fig11/joints\.py', 'Blender scenes for Double Pendulum under Control: the strut\u2019s two joints, exploded (bpy 5.2).', 'docs/simulations/fig11-pendulum-control.md'),
    (r'public/scripts/stout-cart\.js', 'Fig. 12: the solver: 3D Navier–Stokes for the stout in the glass by APIC on a MAC grid (cut-cell wall, ghost-fluid surface, half glass by symmetry), the road, the one-wheel cart, and their two-way coupling.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/simulations/guinness-kaggle\.html', 'Fig. 12, computed on Kaggle: the page that plays the stored rides of the pint on the cart in 3D.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/data/fig12/[0-9-]+/rides\.json', 'Fig. 12 rides computed on Kaggle, named by the date of generation: per frame the cart state, lean, spill and the stout surface on the 17 x 64 polar grid (uint8, zlib, base64).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/data/fig12/[0-9-]+/index\.json', 'Fig. 12 Kaggle data index: generation date, Kaggle notebook and version, solver, measured times, SHA-256 of each file.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/data/fig12/[0-9a-z-]+/index-jax\.json', 'Fig. 12 in JAX: the list of rides computed on Kaggle\u2019s GPU that the page plays (label, default, size, SHA-256, frames, measured times), with the notebook, its version and the code commit', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/data/fig12/[0-9a-z-]+/(ride_\w+|free_\w+?_[0-9.]+)\.json', 'Fig. 12 in JAX: one ride or free swing computed on Kaggle\u2019s GPU, packed by pack_ride.py: per stored frame the stout\u2019s surface on the solver\u2019s columns, the head\u2019s thickness, drops, lumps of head, and the cart; from run 8 also the stout and the head in the glass and spilled (the books) and the controllers\u2019 plant', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/guinness-jax-play\.js', 'Fig. 12 in JAX: plays the stored rides listed in index-jax.json in real time through StoutView2 (no interpolation, no slowing, each file checked against its SHA-256), the ride chooser, the road strip and the readings; computes nothing physical', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/stout-view2\.js', 'Fig. 12 in JAX: unpacks a stored ride (StoutRide) and draws the glass from its stored fields (StoutView2, on StoutView\u2019s cart, road and camera): the stout\u2019s body, the head of the stored thickness, drops and lumps of head, the lettering on the glass; computes nothing physical', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/stout-view\.js', 'Fig. 12: draws the cart, the road and the pint on a canvas from the solver\u2019s state; the head of the stout is drawn, not computed.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/check\.cjs', 'Fig. 12: offline checks of the stout solver (rest, free sloshing frequency, tilt under a steady push); prints measured numbers.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/clip\.html', 'Fig. 12: page that renders the clip of the pint on the cart frame by frame, for clip.cjs.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/clip\.cjs', 'Fig. 12: renders a clip (PNG frames and MP4) of the pint on the cart in headless Chromium.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/test\.cjs', 'Fig. 12: browser test of the page on desktop and phone: the run advances, the push works, no errors, no sideways scroll.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/panel-test\.cjs', 'Fig. 12: every check and read-back of the data panel, run in Chromium; the panel opened.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/panel-test2\.cjs', 'Fig. 12: data panel on a bump at three widths, Read values, one round, Save, the panel idle.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/stout-pool\.js', 'Fig. 12: shares four loops of the stout solver over worker threads with shared memory; identical numbers.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/stout-worker\.js', 'Fig. 12: one worker thread of the stout solver: waits for a task, does its share of a loop.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/serve\.cjs', 'Fig. 12: serves public/ with the headers public/_headers gives each path (as Cloudflare does), for the browser tests with threads.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/threads-test\.cjs', 'Fig. 12: in Chromium, the threaded solver must print the single-thread fingerprint to the last digit.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/cart_damping\.cjs', 'Fig. 12 computed on Kaggle: the reduced sloshing model on the same cart and road as the Kaggle rides, with and without the stout\u2019s own damping, so the cart\u2019s share of the swing\u2019s damping can be measured (output in the temporary folder).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/solver\.py', 'Fig. 12 computed on Kaggle: the GPU solver v2 (Taichi): the stout as APIC particles on a 1.5 mm grid with a ghost-fluid free surface and free-slip glass faces, the wall\u2019s boundary layer and the foam as drags, coupled both ways to the port of the site\u2019s cart; the notebooks download it at a pinned commit', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/jax/view-test\.html', 'Fig. 12 in JAX: test page (not on the site) that draws one stored frame of a packed ride with stout-view2.js', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/jax/shots\.cjs', 'Fig. 12 in JAX: screenshots of that test page for chosen frames (Playwright)', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/research/verification\.md', 'Fig. 12: the parent session\u2019s verification of the research note (what was read, independent Wolfram checks, the falsification test of the foam wall-friction law against Viola 2016) and the model taken into the solver', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/research/guinness-materials\.md', 'Fig. 12: research note on the stout, its head and the boundary layers with the glass: facts with sources, derivations, parameter tables, video catalogue (13 November 2026).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/research/sources/.+\.txt', 'Fig. 12: verbatim extract of one source (citation, URL, licence, passages with page numbers) for guinness-materials.md.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/research/wolfram/.+\.wl', 'Fig. 12: Wolfram Language derivation for guinness-materials.md (slosh damping, bubbles, the head as a soft solid).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/research/wolfram/.+\.out\.txt', 'Fig. 12: saved output of the Wolfram derivation of the same name.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/research/sympy/.+\.py', 'Fig. 12: SymPy check of the Wolfram derivations for guinness-materials.md.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/research/sympy/.+\.out\.txt', 'Fig. 12: saved output of the SymPy check of the same name.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/nb/run_b_cell\.py', 'Fig. 12 in JAX: the one cell of the Kaggle notebook guinness-on-a-cart-stout-in-jax (version 1): checks the GPU, fetches stout_jax.py and run_b.py at a pinned commit, runs them', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/pack_ride\.py', 'Fig. 12 in JAX: packs one ride computed on Kaggle (.npz) into the page\u2019s file (surface on the solver\u2019s columns, head thickness, drops, lumps of head, the cart, stout and head in the glass) and lists it in index-jax.json with its SHA-256; computes nothing', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/gate_rest\.py', 'Fig. 12 in JAX: the free check before any GPU launch: the full model at rest for one second on a coarse grid, with the checks that would have caught run 2\u2019s coding faults (executed 13 November 2026); see notes/fig12/handoff-jax/02-launch-gates.md', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/stout_jax\.py', 'Fig. 12 in JAX on Kaggle\u2019s GPU: the stout (APIC particles, cut-cell glass, level-set free surface with ghost-fluid pressure, wall and foam friction, the head\u2019s weight and, from run 8, its mass), the drops that leave over the rim, and the cart, all computed on the GPU and coupled both ways; the algorithm of solver.py written again in JAX', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/run_b\.py', 'Fig. 12 in JAX on Kaggle\u2019s GPU: what a run computes and stores: the pint at rest first, with a guard that stops the session if it is not flat and full, then the rides, the free swing with and without the head; RUNSET=run8 designs the controllers on the swing it measures and checks the books of every frame; each task only if the measured time says it ends inside the budget', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/portcheck/cart_js\.cjs', 'Fig. 12 in JAX: the site\u2019s Cart of stout-cart.js on one road with a rigid load and a prescribed probe signal, the reference for the JAX port of the controllers', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/portcheck/cart_jax\.py', 'Fig. 12 in JAX: the JAX cart with each controller (speed, preview, skyhook, slosh LQR, joint) against the JS reference, every 2 ms for 3 s on the kerb; output in notes/fig12/handoff-jax/portcheck.txt', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/portcheck/case\.json', 'Fig. 12 in JAX: the road, load, plant and probe signal both carts of the port check run on', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/check_run\.py', 'Fig. 12 in JAX: the result checks of gate E on one downloaded run (lists never full, pressure residual, energy books, the books of stout and head in every frame, impulse against momentum, the free swing against theory and, with the head\u2019s mass, against 2.957 Hz); reads what Kaggle stored, computes no physics', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/rides\.py', 'Fig. 12 computed on Kaggle: drives the pint over the road at each speed with solver v2 and writes rides.json in the page\u2019s format, saved after every ride', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/free_params\.py', 'Fig. 12 computed on Kaggle: the parameters and the progress log shared by the free-swing tests and the rides', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/env\.py', 'Fig. 12 computed on Kaggle: installs Taichi, stops if no GPU, fetches the glass profile and drawing code at a pinned commit', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/free_swing\.py', 'Fig. 12 computed on Kaggle: the free-swing test of solver v2 (glass held still, one push), per grid and piece of physics', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/free_swing_fit\.py', 'Fig. 12 computed on Kaggle: fits the damping ratio and frequency of every stored free swing', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle/store_rides\.py', 'Fig. 12 computed on Kaggle: stores a generation of rides in public/data/fig12/<date>/ with index.json (notebook, version, code commit, measured times, SHA-256)', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/data/fig12/2026-11-12/free_swing_v2(_repair)?\.json', 'Fig. 12 computed on Kaggle: free swings of solver v2 on a glass held still (energy, surface, damping), the test behind the numerical share of the stored damping', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/data/fig12/generations\.json', 'Fig. 12 computed on Kaggle: the list of stored generations of rides, newest last, with the solver of each', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/derive\.wl', 'Fig. 12 with control, Stage A, second route: the same numbers as derive.py evaluated in Wolfram Language (RiccatiSolve, MatrixExp, Bessel zeros).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/derive\.wl\.out\.txt', 'Fig. 12 with control, Stage A: the Wolfram output of derive.wl (13 November 2026), equal to derive.py to the digits printed.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/ref_series\.(cjs|json)', 'Fig. 12 with control, Gate B1: reference rides of the site\u2019s reduced model (stout-cart.js, linear live model) over one 10 mm bump under six controllers, one row per 5 ms fluid step, for the JAX port to reproduce.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/derive_physics\.wl', 'Fig. 12 with control, Stage A in Wolfram: the sloshing mode from its Lagrangian, cart and mode as one Lagrangian, the motor loop as one sampled system with its margins, the heave threshold, the cart integrator\u2019s error.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/derive_physics\.out\.txt', 'Fig. 12 with control, Stage A: output of derive_physics.wl and the published sources each result was checked against.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/cartctl\.py', 'Fig. 12 with control, Stage B1: the cart, its drive, sensors, Kalman filter and every controller in JAX (float64, lax.scan, differentiable), a line-by-line port of stout-cart.js, with the linear three-mode stout.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/b1_run\.py', 'Fig. 12 with control, Gate B1 on Kaggle: the JAX port against ref_series.json for six controllers, time per ride, and a gradient through a whole ride checked by finite differences.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/(build_b1\.py|b1\.ipynb|b1_cell\.py)', 'Fig. 12 with control, Gate B1: the builder of the one-cell Kaggle notebook (fetches the code at a pinned commit), the notebook and its cell.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/derive\.py', 'Fig. 12 with control, Stage A: derives with SymPy and SciPy the first sloshing mode, its coupling to the cart’s push, the damping numbers, what each actuator can reach, the slosh and suspension LQR gains and the Kalman filter’s discrete matrices, and compares each with the number the site’s code prints; exits 1 if one differs.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control/derive\.out\.txt', 'Fig. 12 with control, Stage A: the saved output of derive.py (13 November 2026: every site number reproduced).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/cart_damping\.cjs','Fig. 12 computed on Kaggle: the reduced sloshing model on the same cart and road as the Kaggle rides, with and without the stout\u2019s own damping, so the cart\u2019s share of the swing\u2019s damping can be measured (output in the temporary folder).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/kaggle_decay\.py', 'Fig. 12 computed on Kaggle: measures from the stored rides the first mode\u2019s frequency and how fast its swing dies after the last bump (a direct fit of the free decay, self-tested), and how far the wall lean drifts at steady speed.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/profile\.cjs', 'Fig. 12: times one fluid step of the stout solver by phase (level set, transfers, pressure, advection).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/theory\.cjs', 'Fig. 12: the closed-form numbers of the lecture note from the page\u2019s constants: sloshing frequency and equivalent mass, dimensionless groups and damping, quarter car, drive, PI loop, skyhook.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/linearity\.cjs', 'Fig. 12: both fluid models from rest under the same half-sine push, no cart: where the linear modes fail (lean, swing, spill).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/linfit\.cjs', 'Fig. 12: fits the free swing (amplitude, frequency) in the files linearity.cjs saves.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/study\.cjs', 'Fig. 12: one run of the parameter study through World.advance (bump height, speed loop, suspension): lean, accelerations, spill.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/energy\.cjs', 'Fig. 12: the cart\u2019s energy book over a bump: constant without losses, changed by exactly the work of dampers, drag and motor.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/figures\.cjs', 'Fig. 12: writes the two inline SVG figures of the lecture note (the glass section; one bump, open loop against speed control).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/control\.cjs', 'Fig. 12: the controllers against either fluid model through the wall probes and the Kalman filter (bump or push, controller switched on while swinging); fits the decay.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/observer\.cjs', 'Fig. 12: the numbers of the note\u2019s Kalman-filter section: plant, LQR gains and poles, discrete matrices, settled gain, probe noise at rest.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/ident\.cjs', 'Fig. 12: fits one oscillator (frequency, damping, coupling) to the 3D solver\u2019s runs from rest.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/calm-shots\.cjs', 'Fig. 12: screenshots of the 3D stout swinging, then calmed by the slosh feedback switched on, at 1280 and 390 px.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/nm_coeffs\.py', 'Fig. 12: derives the Narimanov\u2013Moiseev five-mode sloshing coefficients of a cylinder from the multimodal integrals (Faltinsen, Lukovsky & Timokha 2016) and checks them against their Table 1.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/note-shots\.cjs', 'Fig. 12: opens the lecture note at 1280 and 390 px: KaTeX errors, sideways scroll, over-wide equations, screenshots of \u00a78.5.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/stout-nm\.js', 'Fig. 12: the coefficients of the nonlinear (Narimanov\u2013Moiseev) live model, written by tools/fig12/nm_coeffs.py; do not edit.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/swirl\.cjs', 'Fig. 12: shakes the nonlinear live model along the road at frequencies near resonance and prints whether it swirls.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/swirl-shots\.cjs', 'Fig. 12: screenshots of the nonlinear live model swirling, at 1280 and 390 px.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/roads\.cjs', 'Fig. 12: the cart on the rough roads (ISO 8608 classes, washboard, setts): vertical shaking at twice the swing frequency, lean, spill, wheel off the road, grip limit.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/stout-gpu\.js', 'Fig. 12: the 3D stout solver on the graphics chip (WebGPU compute shaders): the whole glass, APIC on a MAC grid, level set, Jacobi-preconditioned CG; batches of steps with one read-back.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/stout-gpu-view\.js', 'Fig. 12: draws the GPU solver\u2019s stout on the graphics chip (screen-space fluid rendering: sphere depth, bilateral smoothing, thickness for Beer\u2013Lambert, the head as the top 12 mm).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/gpu-linearity\.cjs', 'Fig. 12: the GPU solver from rest in headless Chromium (pushes, steady tilt, rest), the experiment of linearity.cjs; saves series for linfit.cjs.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/gpu-study\.cjs', 'Fig. 12: the cart over a bump or a rough road with the GPU solver (World.advanceGpu) in headless Chromium, in batches; lean, accelerations, spill, controllers.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/coffee\.cjs', 'Fig. 12: a mug of coffee beside the pint (note \u00a714): f11, wall and foam damping, the push to the rim, and both carried by a walking hand through the nonlinear live model.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/springs\.cjs', 'Fig. 12: what each controller does to the suspension spring (stroke, active force, heave, lean, spill) on bumps and rough roads; the joint motor and suspension design.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/gpu-page-test\.cjs', 'Fig. 12: the page on the GPU solver in headless Chromium with WebGPU: starts, runs, no errors, screenshots at 1280 and 390 px.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/road-shots\.cjs', 'Fig. 12: screenshots of the live model on a rough road with and without the slosh feedback, and what spilled.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/ctrl-shots\.cjs', 'Fig. 12: screenshots of the live model over a 25 mm bump with each controller, and the largest lean the page read.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/same\.cjs', 'Fig. 12: fingerprint (SHA-256) of the solver state after 1 s with a push; a speed-up must leave it unchanged.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'public/scripts/guinness-glass\.js', 'Fig. 12: inner radius of the Guinness tulip pint every 0.5 mm, written by tools/fig12/glass_profile.py; do not edit.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/glass_profile\.py', 'Fig. 12: measures the inner outline of the tulip from dimensions.com\u2019s dimensioned section and scales it to 160 x 85 mm; writes glass_profile.json and guinness-glass.js.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/glass_profile\.json', 'Fig. 12: the measured inner radius every 0.5 mm with its scaling, written by glass_profile.py.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig12/irish-imperial-pint\.svg', 'Fig. 12: dimensions.com\u2019s dimensioned elevation and section of the tulip pint glass (source of the profile).', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12/spill-test\.cjs', 'Fig. 12: drives a hard bump in open loop until the stout spills, then runs every data-panel check.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'notes/fig12-restart/BRIEF\.md', 'Fig. 12: the hand-over brief of 6 November 2026 from the session whose Fig. 12 was rejected; history only.', 'docs/simulations/fig12-beer-slosh.md'),
    (r'tools/fig11/figs\.py', 'Composes the Blender renders of tools/fig11/ into the four figures with numbered balloons (Pillow).', 'docs/simulations/fig11-pendulum-control.md'),
    (r'public/images/sims/([a-z0-9-]+)\.webp',
     lambda m: ('Thumbnail of Fig. %d · %s, 800 × 500 px.' % BY_ID[m.group(1)]) if m.group(1) in BY_ID
     else 'Thumbnail with no simulation of that id.', 'docs/assets.md'),
    # the Droplet Collection study: working notes in notes/droplets/, source in portfolios-src/droplets/ (README.md)
    (r'notes/droplets/status\.md', 'Status of the Droplet Collection study: Fermi estimate, queue, done list with evidence, decisions for Numa. Read first.', None),
    (r'notes/droplets/done\.md', 'Definition of done of the Droplet Collection study, as a checklist; only Numa may change it.', None),
    (r'notes/droplets/contract-L(\d+)\.md', lambda m: 'Gate 1 contract of model level L' + m.group(1) + ': question, picture, model, assumptions with their numbers, predictions, answers to the skeptic.', 'notes/droplets/status.md'),
    (r'notes/droplets/check-steps-r3\.md', 'Independent check of the step-by-step passages of sections 6.3, 6.4, 9 and 10.1 to 10.3 (11 November 2026): equations re-derived, numbers recomputed, method boxes compared with the code.', 'notes/droplets/status.md'),
    (r'notes/droplets/check-steps\.md', 'Independent check of the step-by-step derivations, method boxes and examples of 11 November 2026: each equation re-derived, each method box compared with its function in physics.cjs.', 'notes/droplets/status.md'),
    (r'notes/droplets/check-L(\d+)\.md', lambda m: 'Gate 2 check of level L' + m.group(1) + ': each equation re-derived by two routes.', 'notes/droplets/status.md'),
    (r'notes/droplets/dossier-([a-z-]+)\.md', lambda m: 'Scout dossier on ' + m.group(1) + ': primary sources read for the study.', 'notes/droplets/status.md'),
    (r'notes/droplets/skeptic-(G\d)-(L[0-9L]+)-r(\d)\.md', lambda m: 'Blind skeptic report, gate ' + m.group(1)[1:] + ', level ' + m.group(2) + ', round ' + m.group(3) + '.', 'notes/droplets/status.md'),
    (r'notes/droplets/skeptic-(G\d)-(.+)\.md', lambda m: 'Blind skeptic report, gate ' + m.group(1)[1:] + ': ' + m.group(2) + '.', 'notes/droplets/status.md'),
    (r'notes/droplets/review-answers-r(\d)\.md', lambda m: 'Answers to the independent reviews of Part IV, round ' + m.group(1) + '.', 'notes/droplets/status.md'),
    (r'notes/droplets/review-([a-z]+)-(.+)\.md', lambda m: 'Independent review (' + m.group(1) + ') of ' + m.group(2) + '.', 'notes/droplets/status.md'),
    (r'notes/droplets/gate3-answers-r(\d)\.md', lambda m: 'Answers to the Gate 3 skeptic, round ' + m.group(1) + '.', 'notes/droplets/status.md'),
    (r'notes/droplets/gate2/(.+)', lambda m: 'Gate 2 checker script or output: ' + m.group(1) + '.', 'notes/droplets/status.md'),
    (r'portfolios-src/electron-beam/PLAN\.md', 'Plan and brief of project 07, the electron beam from tip to measurement: aim, chapters, contract, sessions and file ownership.', 'docs/portfolios.md'),
    # --- electron-beam librarian (session S2, branch eb/librarian): sources and digitised data of project 07 ---
    (r'portfolios-src/electron-beam/sources/bibliography\.md', 'Project 07 bibliography: for each formula family the book or paper, section and page, marked READ or LOCATED, with what is still unopened.', 'portfolios-src/electron-beam/sources/bibliography.md'),
    (r'portfolios-src/electron-beam/sources/drive-inventory\.md', "Project 07: every file listed in Numa's Drive folders (EP4, Oldenburg), what the read-only connector could and could not read.", 'portfolios-src/electron-beam/sources/bibliography.md'),
    (r'portfolios-src/electron-beam/sources/applied-public\.md', "Project 07: Applied Materials' public statements (PROVision, SEMVision pages, press release) quoted as public claims only.", 'portfolios-src/electron-beam/sources/bibliography.md'),
    (r'portfolios-src/electron-beam/data/(ch\d\d)/README\.md', lambda m: 'Provenance of the published data digitised for chapter ' + str(int(m.group(1)[2:])) + ' of project 07: source, figure or table, how digitised, SI conversion, uncertainty.', 'portfolios-src/electron-beam/sources/bibliography.md'),
    (r'portfolios-src/electron-beam/data/(ch\d\d)/(.+)\.csv', lambda m: 'Published measurement digitised for chapter ' + str(int(m.group(1)[2:])) + ' of project 07: ' + m.group(2) + ' (provenance in the README beside it).', 'portfolios-src/electron-beam/sources/bibliography.md'),
    (r'notes/electron-beam/librarian-status\.md', 'Project 07 librarian status: what sources and data are ready for the chapter sessions, what is missing.', 'portfolios-src/electron-beam/sources/bibliography.md'),
    (r'notes/electron-beam/S2-report\.md', 'Project 07 librarian final report: sources, data, gaps, handles for every claim.', 'portfolios-src/electron-beam/sources/bibliography.md'),
    # --- end electron-beam librarian ---
    (r'portfolios-src/electron-beam/README\.md', "Project 07's source: every file, the chapter format, how a chapter plugs in, the commands and the checks.", 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/(\.gitignore|package\.json)', 'Keeps out/ and caches out of git; marks the .js files of this folder as CommonJS so Node can load them.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/contract\.json', 'The hand-over contract: every symbol with its SI unit, range and default, and the inputs and outputs of each stage.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/(build\.py|eb_lib\.py|guide_default\.py)', lambda m: {'build.py': 'Generates public/portfolios/electron-beam/index.html (--site) or a stand-alone page in out/.', 'eb_lib.py': 'Loads the chapters, numbers equations and figures, resolves references, computes every quoted number, typesets with KaTeX, validates the contract.', 'guide_default.py': 'The reading guide shown until text/guide.py exists.'}[m.group(1)], 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/template\.html', "The page template: house design, reading guide, contents list, chapter slots, simulation slots.", 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/app\.js', "The page's script: binds each simulation slot's sliders (contract symbols) to its physics module and draws it.", 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/bridge\.cjs', 'Runs the page JavaScript in Node for the build and the checks: module list, compute, constants, number format, KaTeX (the site vendor copy).', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/physics/core\.js', 'Shared physics core: CODATA 2018 constants, unit helpers, number format, seeded random numbers; the pattern every chapter module follows.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/physics/ch(\d\d)\.js', lambda m: 'Chapter %d solver: a pure module that runs in the page and in Node.' % int(m.group(1)), 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/ref/(__init__|core)\.py', 'Python reference package: constants, units and number format mirroring physics/core.js.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/ref/ch(\d\d)\.py', lambda m: 'Chapter %d NumPy reference solver, mirrors physics/ch%s.js.' % (int(m.group(1)), m.group(1)), 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/text/ch(\d\d)\.py', lambda m: 'Words, figures and numbers of chapter %d (a dict CH).' % int(m.group(1)), 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/text/guide\.py', 'The reading guide for the reviewer.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/derive/.+', 'SymPy derivation script of a chapter; its output is shown on the page.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/sources/.+', 'Bibliography and provenance of the published data used by the chapters.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/data/.+', 'Published data digitised for an overlay, with its provenance.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/checks/(check_parity\.py|check_numbers\.py|check_page\.cjs|selftest\.py)', lambda m: {'check_parity.py': 'Check: each physics/chNN.js against ref/chNN.py on the same inputs, and the constants and number format.', 'check_numbers.py': 'Check: every number quoted in the text is computed, and no typed measurement is left in the prose.', 'check_page.cjs': 'Check: the built page in Chromium at 360, 390, 1024 and 1440 px (KaTeX, errors, scroll, requests, fonts, simulations), with screenshots.', 'selftest.py': 'Self-test of the scaffold: the build accepts a good chapter and refuses each broken one.'}[m.group(1)], 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/checks/check_figures\.cjs', 'Check: every SVG figure and simulation canvas of the built page at four widths and every slider end, for labels on labels, lines through labels, labels off the edge and text too small.', 'docs/portfolios.md'),
    (r'portfolios-src/electron-beam/figkit\.py', 'Layout kit of the inline SVG figures: label widths in the house fonts, a label placer that avoids what is drawn, a wide and a narrow drawing per figure.', 'docs/portfolios.md'),
    (r'portfolios-src/electron-beam/checks/fixtures/.+', 'Fixture chapter for the self-test (good, or broken in one way); not project text.', 'portfolios-src/electron-beam/README.md'),
    (r'public/portfolios/electron-beam/index\.html', 'Generated page of project 07: lecture notes in chapters with running simulations (portfolios-src/electron-beam/build.py --site).', 'docs/portfolios.md'),
    (r'public/portfolios/electron-beam/fig/.+', 'Plate of the Portfolios page entry of project 07.', 'docs/portfolios.md'),
    (r'notes/electron-beam/ch01/(check_thomson_vs_librarian\.py|contract-ch01\.patch)', lambda m: {'check_thomson_vs_librarian.py': "Chapter 1 session's cross-check of its Thomson 1897 transcription against the librarian's digitisation.", 'contract-ch01.patch': 'The contract change chapter 1 asked for (applied by the finisher).'}[m.group(1)], 'portfolios-src/electron-beam/README.md'),
    (r'notes/electron-beam/ch02/(.+)', lambda m: "Chapter 2 session's preview harness, written before the scaffold existed: " + m.group(1) + ' (superseded by build.py and checks/).', 'portfolios-src/electron-beam/README.md'),
    (r'notes/electron-beam/shots/(.+)\.png', lambda m: 'Screenshot of project 07 in Chromium: ' + m.group(1) + '.', 'portfolios-src/electron-beam/README.md'),
    (r'notes/electron-beam/tools/check_projects\.cjs', "The finisher's check of the Projects page entry of project 07 in English, German and Arabic at 390 and 1100 px.", 'portfolios-src/electron-beam/README.md'),
    (r'notes/electron-beam/tools/plates\.cjs', "The finisher's helper: captures the Projects-page plates of project 07 from the built page's own figures.", 'portfolios-src/electron-beam/README.md'),
    (r'notes/electron-beam/editing/stats\.py', "The editing team's sentence statistics of one chapter's prose (mean length, sentences over 30 and 40 words).", 'notes/electron-beam/editing/PLAN-TREE.md'),
    (r'notes/electron-beam/tools/shot\.cjs', "The finisher's helper: screenshot one element of the built project-07 page.", 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/checks/list_legacy_numerals\.py', 'Check: lists every numeral typed into the text of chapter 2 (written before the scaffold), for the audit.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/electron-beam/physics/ch02_ui\.js', "Chapter 2's live figure in the browser: four canvases and the controls; reads physics/ch02.js and writes every number into its store.", 'portfolios-src/electron-beam/README.md'),
    (r'notes/electron-beam/(S1-report|requests|status)\.md', lambda m: {'S1-report': 'Report of the scaffold session S1: what exists, how chapters plug in, commands, what was verified.', 'requests': 'Requests from chapter sessions for a change in a shared file (template, core, contract).', 'status': 'Status of project 07.'}[m.group(1)], 'portfolios-src/electron-beam/README.md'),
    (r'notes/electron-beam/.+\.md', 'Working note of project 07.', 'portfolios-src/electron-beam/README.md'),
    (r'portfolios-src/droplets/README\.md', "The study's source: every folder, how the served page is built, the three checks.", 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/\.gitignore', 'Keeps the stand-alone build (out/) out of git.', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/physics\.cjs', 'The model, L0 to L10: fall speeds, trajectories, kernel, collection equation, exact stochastic process, turbulence, energy ledger, maximum entropy, a cloud with a shape (super-droplets with a stochastic element); runs in the page and in Node.', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/chart\.cjs', 'House-style SVG line charts for the figures and the page.', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/app\.js', "The page's script: tabs, hash routes, the five simulation panels, and the store (dataset) that panels 3 and 4 write.", 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/datahooks\.js', "The data panel's hooks for panels 4 and 3 (Sim.data: Read values, Check, read-back, the books, one round = five cloud-minutes).", 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/template\.html', 'The page template: house design, tabs, placeholders filled by the build.', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/text/book-(\d\d)\.src\.html', lambda m: 'Symbols and sources (appendix A).' if m.group(1) == '99' else 'Lecture notes, chapter ' + str(int(m.group(1))) + '.', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/text/([a-z]+)\.src\.html', lambda m: 'Words of the ' + m.group(1) + ' tab.', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/data/(.+)', lambda m: 'Data written by the model\'s run tools: ' + m.group(1) + '.', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/derive/(.+)', lambda m: 'Derivation or number script behind a Gate 1 contract: ' + m.group(1) + '.', 'notes/droplets/status.md'),
    (r'portfolios-src/droplets/checks/(.+)', lambda m: 'Check: ' + m.group(1) + ' (see the README).', 'portfolios-src/droplets/README.md'),
    (r'portfolios-src/droplets/tools/(.+)', lambda m: 'Build or run tool: ' + m.group(1) + ' (see the README).', 'portfolios-src/droplets/README.md'),
    (r'public/portfolios/droplet-collection/fig/plate-([a-z]+)\.svg', lambda m: 'Plate of the Portfolios page article (' + m.group(1) + '), written by the Droplet Collection build.', 'docs/portfolios.md'),
    # the source of Iron, Cotton and the Head (not served): portfolios-src/impact/, explained in its README.md
    (r'portfolios-src/impact/README\.md', "The study's source: every file, how the two pages are generated, the checks.", 'portfolios-src/impact/README.md'),
    (r'portfolios-src/impact/\.gitignore', 'Keeps the stand-alone build (out/) and screenshots out of git.', 'portfolios-src/impact/README.md'),
    (r'portfolios-src/impact/physics\.c?js', 'The model: Morse-bonded iron, fibre-network cotton, the head and scale, energy books (.cjs: the same file for the Node checks).', 'portfolios-src/impact/README.md'),
    (r'portfolios-src/impact/template\.html', 'The page template: layout, the store filled by record(), drawing, playback, gauges, plots.', 'portfolios-src/impact/README.md'),
    (r'portfolios-src/impact/datahooks\.js', "The data panel's hooks for the study (Sim.data: Read values, Check, read-back, one round = one drop).", 'docs/portfolios.md'),
    (r'portfolios-src/impact/text_(en|de|ar)\.py', lambda m: 'Every word of the %s page.' % {'en': 'English', 'de': 'German', 'ar': 'Arabic'}[m.group(1)], 'portfolios-src/impact/README.md'),
    (r'portfolios-src/impact/build\.py', 'Generates public/portfolios/impact/index.html, de.html and ar.html (--site), or stand-alone pages in out/.', 'portfolios-src/impact/README.md'),
    (r'portfolios-src/impact/checks/([a-z_0-9]+)\.cjs', lambda m: 'Check script %s (see the README).' % m.group(1), 'portfolios-src/impact/README.md'),
    # Rotor Pendula: the served page's source (portfolios-src/rotor-pendula/, README.md) and its model record (notes/rotor-pendula/)
    (r'public/portfolios/rotor-pendula/index\.html', 'Generated page: the lecture notes, the simulation and the wind in three tabs (portfolios-src/rotor-pendula/tools/build_combined.py).', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/sol\.html', "Entry page of Sol's app copy (formerly index.html), copied unchanged by build_combined.py.", 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/LICENSE-fonts\.txt', 'Licences of the fonts the generated page uses.', 'docs/portfolios.md'),
    (r'portfolios-src/rotor-pendula/README\.md', "The study's source: what it is, how the served page is generated, the checks.", 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/rotor_notes\.html', 'A Second Blade on a Turning Blade, the lecture notes (chapters 1-9, the double pendulum held by the wind); generated by tools/build_theory.py.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/rotor_sim\.html', 'The simulation page: physics block, solve-then-playback, Read values, worked solutions.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/rotor_wind\.html', 'The wind page: a turbulent field synthesised in the browser (IEC Kaimal, Veers), the rotor and the second blade in it, data panel.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/numbers\.json', 'Every computed number and table of the notes, written by tools/make_numbers.py.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/check_physics\.py', 'Independent checks: SymPy derivations and SciPy re-integration with retyped constants.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/sol/index\.html', "Source copy of the entry page of Sol's app, served as sol.html.", 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/theory/(\d\d)_([a-z]+)\.src\.html', lambda m: 'Source of the notes, part %s (%s): HTML with LaTeX maths and number placeholders.' % (m.group(1), m.group(2)), 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/data/.+', 'Model output copied from notes/rotor-pendula/derive/, read by the number script or the simulation build.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/fonts/.+', 'Font subsets and their @font-face rules, embedded by the build scripts.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/tools/(build_[a-z]+)\.py', lambda m: 'Build script: %s (see README.md).' % m.group(1), 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/tools/(check_[a-z_]+)\.(py|js)', lambda m: 'Check script: %s (see README.md).' % m.group(1), 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/tools/make_numbers\.py', 'Computes every number and table of the notes from data/.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/tools/typed_numbers\.py', 'The numbers typed by hand in the notes, each with its reason, for check_numbers.py.', 'portfolios-src/rotor-pendula/README.md'),
    (r'portfolios-src/rotor-pendula/tools/.+', 'Build helper of the study (KaTeX, physics block, worked solutions, template).', 'portfolios-src/rotor-pendula/README.md'),
    (r'notes/droplets/baseline/.+', "Text of the Droplet Collection app pages before its study, kept for comparison.", 'docs/portfolios.md'),
    (r'notes/droplets/brief\.md', 'The brief of the Droplet Collection study.', 'docs/portfolios.md'),
    (r'notes/rotor-pendula/derive/.+', 'Rotor Pendula model or model run (L0-L6): script, its output or its log; see the script header.', 'docs/portfolios.md'),
    (r'notes/rotor-pendula/baseline/.+', "Text of Sol's app pages before this study, kept for comparison.", 'docs/portfolios.md'),
    (r'notes/rotor-pendula/teaching/export_notes\.py', 'Exports the Rotor Pendula lecture notes as plain text, numbers filled in, for a blind reader.', 'docs/portfolios.md'),
    (r'notes/rotor-pendula/.+\.md', 'Rotor Pendula study record: brief, status, contracts, skeptic and referee reports, dossiers.', 'docs/portfolios.md'),
    # the Hydraulic Press Study's source (not served): portfolios-src/hydraulics/, explained in its README.md
    (r'portfolios-src/hydraulics/README\.md', "The study's source: what it is, how the served page is generated, the four checks.", 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/\.gitignore', 'Keeps the files the checks and the standalone build write out of git.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/package\.json', "Declares the study's Node scripts CommonJS (the site root declares ES modules).", 'docs/portfolios.md'),
    (r'portfolios-src/hydraulics/hydraulic_control\.html', 'The servo press: animation, controller, gauges, time traces, loop analysis, worked solutions. Edited directly.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/hydraulic\.html', "Pascal's ideal press, animated from its Lagrangian. Edited directly.", 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/hydraulic_theory\.html', 'Hydraulics from First Principles, the 23-chapter text; generated by tools/build_theory.py.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/theory/(\d\d)_([a-z]+)\.src\.html', lambda m: 'Source of the text, part %s (%s): HTML with LaTeX maths.' % (m.group(1), m.group(2)), 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/check_physics\.py', "Checks the ideal press's physics against an independent Python model.", 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/check_control\.py', "Checks the servo press's physics and loop analysis against an independent SciPy/SymPy model.", 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/dump_(runs|control)\.js', lambda m: "Runs the %s page's physics block in Node for its check script." % ('ideal press' if m.group(1) == 'runs' else 'servo press'), 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/check_data_panel\.cjs', 'Checks the data panel inside the ideal and servo frames in a real browser.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/build_combined\.py', 'Generates public/portfolios/hydraulics/index.html from the three pages (--site).', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/build_theory\.py', 'Builds hydraulic_theory.html from theory/*.src.html, typesetting every formula with KaTeX.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/build_fonts\.py', 'Downloads the font subsets in fonts/ and writes their @font-face rules.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/render_page_math\.py', 'Typesets the equation blocks inside the two simulation pages.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/page_equations\.py', 'The TeX of the equation blocks on the two simulation pages.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/katex_render\.js', 'Typesets one batch of formulas with KaTeX for the build scripts.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/check_combined\.py', 'Browser check of the served page: 33 checks of completeness, working controls, links, layout.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/check_theory_numbers\.js', "Recomputes the 52 numbers the text quotes from the page's models.", 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/theory_template\.html', 'The page the text is set into.', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/tools/package(-lock)?\.json', lambda m: 'Pins KaTeX 0.16.11 for the build scripts' + (' (lockfile).' if m.group(1) else '.'), 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/fonts/LICENSE-fonts\.txt', 'Licences of the embedded fonts (OFL 1.1; MIT for KaTeX).', 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/fonts/fonts-(embedded|linked)\.css', lambda m: 'The @font-face rules of the study, fonts ' + ('as data: addresses.' if m.group(1) == 'embedded' else 'linked as files.'), 'portfolios-src/hydraulics/README.md'),
    (r'portfolios-src/hydraulics/fonts/[a-z0-9-]+\.woff2', 'A subset of IBM Plex Sans, IBM Plex Mono or Instrument Serif embedded in the study.', 'portfolios-src/hydraulics/README.md'),
    # the Hydraulic Press Study: one generated page, not an app build
    (r'public/portfolios/hydraulics/index\.html', 'The whole Hydraulic Press Study: tab bar and three embedded pages, generated from portfolios-src/hydraulics/.', 'docs/portfolios.md'),
    (r'public/portfolios/hydraulics/(de|ar)\.html', lambda m: 'The Hydraulic Press Study in ' + {'de': 'German', 'ar': 'Arabic'}[m.group(1)] + ', generated by tools/i18n/hydraulics.py from the English source and i18n/' + m.group(1) + '/hydraulics*.json.', 'docs/i18n.md'),
    (r'public/portfolios/hydraulics/LICENSE-fonts\.txt', 'Licences of the fonts the study uses (OFL 1.1; MIT for KaTeX).', 'docs/portfolios.md'),
    (r'public/portfolios/hydraulics/fig/0([1-4])_[a-z]+\.webp',
     lambda m: 'Plate %s of the study on the Portfolios page, 600 px high.' % m.group(1), 'docs/portfolios.md'),
    # Iron, Cotton and the Head: two generated pages, English and Arabic
    (r'public/portfolios/impact/index\.html', 'Iron, Cotton and the Head in English, generated from portfolios-src/impact/ by build.py --site.', 'docs/portfolios.md'),
    (r'public/portfolios/impact/ar\.html', 'Iron, Cotton and the Head in Arabic, generated from portfolios-src/impact/ by build.py --site.', 'docs/portfolios.md'),
    (r'public/portfolios/impact/de\.html', 'Iron, Cotton and the Head in German, generated from portfolios-src/impact/ by build.py --site.', 'docs/portfolios.md'),
    (r'public/portfolios/impact/fig/0([1-4])_[a-z]+\.webp',
     lambda m: 'Plate %s of the study on the Portfolios page, a screenshot of its English page, 600 px high.' % m.group(1), 'docs/portfolios.md'),
    # the two app copies
    (r'public/portfolios/[a-z-]+/index\.html', 'Entry page of the project copy: module script and stylesheet loader.', 'docs/portfolios.md'),
    (r'public/portfolios/[a-z-]+/static/index-[^/]+\.js', 'The whole project application, built and minified.', 'docs/portfolios.md'),
    (r'public/portfolios/[a-z-]+/static/index-[^/]+\.css', "The project's stylesheet, built.", 'docs/portfolios.md'),
    (r'public/portfolios/[a-z-]+/static/worker-[^/]+\.js', "The project's Web Worker: its solver, off the main thread.", 'docs/portfolios.md'),
    (r'public/portfolios/[a-z-]+/static/KaTeX_[^/]+', 'A KaTeX font inside the project build.', 'docs/portfolios.md'),
    (r'public/portfolios/[a-z-]+/fig/[^/]+\.svg', 'A vector figure of the project.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/report\.pdf', "Sol's 14-page corrected report.", 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/report\.tex', 'LaTeX source of the report.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/wind_pendulum\.zip', 'The complete delivery: code, data, figures, fonts, sources.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/README\.md', 'Where to start reading the study.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/STATUS\.md', 'What the study computed, derived, did not measure, and assumes.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/CHANGES\.md', 'The corrections C1–C14, old → new.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/FILE_INVENTORY\.csv', 'Every file of the full delivery with its size.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/code/README\.md', 'How to regenerate the study, command by command.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/code/requirements\.txt', 'The pinned Python packages.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/data/summary\.csv', 'One row per computed case.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/data/all_results\.json', 'All 160 cases with full parameters.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/data/audit\.json', 'Audit numbers: RK4 cross-checks, energy identity, sensor budget.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/sources/README\.md', 'The two datasheets behind the sensor budget, with checksums.', 'docs/portfolios.md'),
    (r'public/portfolios/rotor-pendula/study/sources/access\.json', 'The same two sources as data.', 'docs/portfolios.md'),
]

# Folder sections in reading order; a file goes to the first whose prefix it starts with. A file in no section is an error, as
# a file without a description is (public/cv/ had none and was silently left out of docs/files.md until 31 October 2026).
SECTIONS = [
    ('', 'Repository root', lambda p: '/' not in p),
    ('public/', 'Pages under public/', lambda p: p.startswith('public/') and p.count('/') == 1),
    ('public/de/', 'German pages (generated)', None), ('public/ar/', 'Arabic pages (generated)', None),
    ('public/simulations/', 'Simulation pages', None),
    ('public/scripts/walk/', 'Walkthroughs', None), ('public/scripts/ledger/', 'Ledgers of the data panel', None), ('public/scripts/', 'Shared scripts', None),
    ('public/data/', 'Computed data played back by the pages (named by date of generation)', None),
    ('public/styles/', 'Stylesheets', None),
    ('public/vendor/katex/', 'KaTeX', None), ('public/vendor/three/', 'three.js', None), ('public/fonts/lm/', 'Latin Modern', None),
    ('public/fonts/', 'IBM Plex, Instrument Serif, and the Arabic faces', None),
    ('public/data/', 'Stored simulation data (computed on Kaggle)', None),
    ('public/images/sims/', 'Thumbnails', None),
    ('public/images/fig11/', 'Figures of Double Pendulum under Control', None),
    ('public/images/', 'Logo', None),
    ('public/cv/', 'The CV page', None),
    ('public/portfolios/droplet-collection/', 'Project copy: Droplet Collection', None),
    ('public/portfolios/rotor-pendula/', 'Project copy: Rotor Pendula', None),
    ('public/portfolios/hydraulics/', 'Project copy: Hydraulic Press Study', None),
    ('public/portfolios/impact/', 'Iron, Cotton and the Head', None),
    ('public/portfolios/electron-beam/', 'Project 07: The Electron Beam, from Tip to Measurement', None),
    ('public/portfolios/pendulum-control/', 'Project: Double Pendulum under Control', None),
    ('portfolios-src/hydraulics/', 'Source of the Hydraulic Press Study (not served)', None),
    ('portfolios-src/rotor-pendula/', 'Source of Rotor Pendula (not served)', None),
    ('portfolios-src/impact/', 'Source of Iron, Cotton and the Head (not served)', None),
    ('portfolios-src/rotor-pendula/', 'Source of the Rotor Pendula notes (not served)', None),
    ('portfolios-src/droplets/', 'Source of the Droplet Collection study (not served)', None),
    ('portfolios-src/electron-beam/', 'Source of project 07, the electron beam (not served)', None),
    ('portfolios-src/', 'Shared by the portfolio sources (not served)', lambda p: p.startswith('portfolios-src/') and p.count('/') == 1),
    ('src/', 'Template sources', None),
    ('worker/', 'The site\u2019s Worker (Cloudflare)', None),
    ('.github/workflows/', 'GitHub Actions workflows', None),
    ('.github/actions/', 'GitHub Actions building blocks used by the workflows', None),
    ('docs/', 'Documentation', None), ('tools/', 'Tools', None), ('media/', 'Lists of films stored in R2 (no media files in git)', None),
    ('i18n/', 'Translation tables', None),
    ('.claude/settings.json', 'Claude Code project settings', None),
    ('.claude/agents/', 'Agents of the lecture-note review', None),
    ('.claude/skills/', 'Skills: methods written down for Claude sessions in this repository', None),
    ('notes/electron-beam/', 'Working notes of project 07, the electron beam', None), ('notes/rotor-pendula/', 'Working notes of the Rotor Pendula study', None), ('notes/droplets/', 'Working notes of the Droplet Collection study', None),
    ('notes/', 'Record of the lecture-note review', None),
]
FOLD_OVER = 12  # a run of more than this many files with the same description is folded into <details>


def describe(path):
    for pattern, text, doc in RULES:
        m = re.fullmatch(pattern, path)
        if m:
            text = text(m) if callable(text) else text
            doc = doc(m) if callable(doc) else doc
            return text, doc or path
    return None


def size(path):
    n = os.path.getsize(os.path.join(ROOT, path))
    return '%d B' % n if n < 1000 else '%.1f kB' % (n / 1e3) if n < 1e6 else '%.2f MB' % (n / 1e6)


def link(target, label=None):
    """A Markdown link from docs/files.md to a repository path."""
    return '[%s](%s)' % (label or target, os.path.relpath(target, 'docs').replace(' ', '%20'))


def render(paths):
    groups, missing = {}, []
    for p in paths:
        d = describe(p)
        if d is None:
            missing.append(p)
            continue
        for prefix, title, test in SECTIONS:
            if (test(p) if test else p.startswith(prefix)):
                groups.setdefault(title, []).append((p, d))
                break
        else:
            missing.append(p + ' (in no section of SECTIONS)')
    total = sum(os.path.getsize(os.path.join(ROOT, p)) for p in paths)
    out = ['# Every file', '',
           'Written by [`tools/inventory.py`](../tools/inventory.py) from the files in the repository; do not edit by hand.',
           'Run `python3 tools/inventory.py` after adding, removing or changing files, and `python3 tools/inventory.py --check`',
           'to confirm that every file is described. Sizes are those of the files when the list was written.', '',
           '%d files, %.1f MB in all. Runs of more than %d similar files are folded; open them to see each file.'
           % (len(paths), total / 1e6, FOLD_OVER), '']
    out += ['| Folder | Files |', '|---|---|']
    for _, title, _ in SECTIONS:
        if title in groups:
            out.append('| [%s](#%s) | %d |' % (title, re.sub(r'[^a-z0-9 -]', '', title.lower()).replace(' ', '-'),
                                               len(groups[title])))
    for _, title, _ in SECTIONS:
        if title not in groups:
            continue
        out += ['', '## ' + title]
        rows, table = groups[title], []
        head = ['', '| File | Size | What it is | Explained in |', '|---|---|---|---|']

        def row(p, text, doc):
            sz = 'this file' if p == OUT else size(p)
            return '| %s | %s | %s | %s |' % (link(p, '`%s`' % p), sz, text.replace('|', '\\|'),
                                             link(doc, os.path.basename(doc)))
        i = 0
        while i < len(rows):
            j = i
            while j < len(rows) and rows[j][1] == rows[i][1]:
                j += 1
            if j - i > FOLD_OVER:  # a long run of alike files: close the open table, fold the run
                if table:
                    out += head + table
                    table = []
                out += ['', '<details><summary>%d files: %s</summary>' % (j - i, rows[i][1][0])] + head
                out += [row(p, *d) for p, d in rows[i:j]] + ['', '</details>']
            else:
                table += [row(p, *d) for p, d in rows[i:j]]
            i = j
        if table:
            out += head + table
    return '\n'.join(out).rstrip() + '\n', missing


def main():
    check = '--check' in sys.argv[1:]
    text, missing = render(files())
    for p in missing:
        print('no description for: ' + p, file=sys.stderr)
    if check:
        try:
            same = read(OUT) == text
        except FileNotFoundError:
            same = False
        if not same:
            print(OUT + ' is out of date: run python3 tools/inventory.py', file=sys.stderr)
        sys.exit(1 if missing or not same else 0)
    if missing:
        sys.exit(1)
    with open(os.path.join(ROOT, OUT), 'w', encoding='utf-8') as f:
        f.write(text)
    print('wrote %s: %d files' % (OUT, text.count('\n| [`')))


if __name__ == '__main__':
    main()
