# Store every Fig. 13 fractal-time computation that so far lived only in a session scratchpad (5 December 2026) in R2, one group per run,
# one index per group in notes/fig13/runs/r2/<group>.json. Uses notes/fig13/fractal-time/r2_store.py (no key overwritten, every upload
# read back and compared by size and SHA-256). Usage: python3 notes/fig13/runs/store_all.py <scratchpad> [group ...]
import sys, os, glob, subprocess
SP = sys.argv[1]; ONLY = set(sys.argv[2:]); REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
BASE = 'data/fig13/fractal-time/runs/'
def files(*pats, exclude=()):
    out = []
    for p in pats:
        for f in sorted(glob.glob(os.path.join(SP, p), recursive=True)):
            if os.path.isfile(f) and not any(x in f for x in exclude): out.append(f)
    return out
G = [  # (group, sub-prefix, root for relative names, file list, note)
 ('kaggle-A1', 'kaggle/A1/', 'kA1', files('kA1/*'), 'Kaggle run A1 (kaggle_fractal_time.py first version): eye, sheet and six zooms, t* in seconds at thresholds 0.01/0.1/1, watch 100 units'),
 ('kaggle-A2', 'kaggle/A2/', 'kA2', files('kA2/*'), 'Kaggle run A2: map 1920x1080, eye 3840x2160, six zooms; t* and flip time, threshold 0.1, watch 100 units'),
 ('kaggle-ft1', 'kaggle/ft1/', 'ft1', files('ft1/*'), 'First fractal-time Kaggle run (data of the 141 s film): map, eye, six zooms, t* in seconds, watch 100 units, uncertainty measures'),
 ('kaggle-v3', 'kaggle/v3/', 'kV3', files('kV3/*'), 'Kaggle run v3 (kaggle_fractal_deep.py): zoom 4 watched long, CPU eye sample check'),
 ('kaggle-v4', 'kaggle/v4/', 'kV4', files('kV4/*'), 'Kaggle run v4: the eye 3840x2160, centre (0,0), 28.8 kg m2/s wide, 300 units; tsteps int32 (H,W,2) thresholds 0.01/0.1, gapmax at 10/30/100/300 units'),
 ('kaggle-v5', 'kaggle/v5/', 'kV5', files('kV5/*'), 'Kaggle run v5: three nested border windows (widths 1, 1/8, 1/64), 3840x2160 each, 300 units'),
 ('kaggle-s1', 'kaggle/s1/', 'kS1', files('kS1/*'), 'Kaggle run s1: the leaf (Poincare section theta1 = 0) at E = 91.06 J, 3840x2160, watched to 1000 units'),
 ('kaggle-t1', 'kaggle/t1/', 'kT1', files('kT1/*'), 'Kaggle run t1: tail of the v4 eye to 3000 units for kicks not parted at 300 units with a parted kick within 8 pixels'),
 ('kaggle-t2', 'kaggle/t2/', 'kT2', files('kT2/*'), 'Kaggle run t2: tails of border windows 3 and 2 to 3000 units (every second kick not parted at 300 units)'),
 ('derived-deep', 'derived/deep/', 'deep', files('deep/*.npy', 'deep/*.npz', 'deep/*.json', 'deep/*.html'),
  'Merged and derived arrays: eye_t_3000 (v4 + t1, t* s, watch 958 s), border1-3_t (v5, 300 units), border2/3_t3000 (t2 merged), z4_t, cuts, read-back proofs, run cards'),
 ('derived-indicator', 'derived/deep/indicator/', 'deep/indicator', files('deep/indicator/**/*', exclude=('papers',)), 'CPU studies of chaos indicators (classification, Jacobians, shadowing, laws)'),
 ('derived-longwatch', 'derived/deep/longwatch/', 'deep/longwatch', files('deep/longwatch/**/*', exclude=('papers',)), 'CPU long-watch studies: gap growth, MEGNO, kappa, pilots, triple offsets'),
 ('derived-num', 'derived/deep/num/', 'deep/num', files('deep/num/**/*'), 'Numerical kernel tests (threshold, never, hit cases)'),
 ('pictures-deep', 'pictures/deep/', 'deep/png', files('deep/png/*'), 'Pictures painted from the deep runs (eye, borders, zooms, 300 vs 3000 units)'),
 ('pictures-ft1', 'pictures/ft1/', 'png', files('png/*'), 'Pictures of the first fractal-time run'),
 ('derived-leaf', 'derived/leaf/', 'leaf', files('leaf/*.npy', 'leaf/*.npz', 'leaf/*.png'), 'The leaf at 91.06 J: t* array (s1), CPU section, crops'),
 ('derived-master', 'derived/master/', 'ratio', files('ratio/*.npz', 'ratio/*.json', 'ratio/out/*'), 'Master-picture experiments: angle map, winding, itinerary, rescaled 81-map stack, overlay, slices'),
 ('derived-shell3d', 'derived/shell3d/', 'shell3d', files('shell3d/*.mp4', 'shell3d/*.json'), 'Energy shell at 8 J in 3-D'),
 ('derived-bigspaceX', 'derived/bigspace/X/', 'bigspace/X', files('bigspace/X/*'), 'The X as two periodic families: data and pictures'),
 ('live-tiles', 'live/tiles-300/', 'live', files('live/*'), 'Stored layer of the live page (300 units), every second kick of v4 eye and v5 borders, int32 steps'),
 ('live-tiles-3000', 'live/tiles-3000/', 'live3000', files('live3000/*'), 'Stored layer of the live page to 3000 units: v4+t1 eye, v5 border1 (300 units only), v5+t2 borders 2 and 3; every second kick, int32 steps, codes in tiles.json'),
 ('live-tests', 'live/tests-2026-12-05/', 'livetest', files('livetest/*.png'), 'Headless Chromium screenshots of the live page tests'),
]
for g, sub, root, fl, note in G:
    if ONLY and g not in ONLY: continue
    if not fl: print('EMPTY', g); continue
    idx = os.path.join(REPO, 'notes/fig13/runs/r2', g + '.json')
    if os.path.exists(idx): print('DONE', g); continue
    args = [f + '=' + os.path.relpath(f, os.path.join(SP, root)) for f in fl]
    print('GROUP', g, len(fl), 'files', sum(os.path.getsize(f) for f in fl) // 2**20, 'MB', flush=True)
    r = subprocess.run([sys.executable, os.path.join(REPO, 'notes/fig13/fractal-time/r2_store.py'), BASE + sub, idx, note, *args], capture_output=True, text=True)
    print(r.stdout[-600:], r.stderr[-600:], 'exit', r.returncode, flush=True)
