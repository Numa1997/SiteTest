# Fig. 13: the published machine (mu = lam = 1 exactly) on the sweeps' own grids, on the CPU, with the sweep kernel's own cpu_frame.
# The sweeps lam48 and mu48 are log-spaced and have no frame at exactly 1 (nearest 0.9705 and 1.0304); films start from this frame.
#   python3 tools/fig13/sweep_shape1.py <out dir>      writes S_one_kick.npy, S_one_angle.npy (float32 t* s, -1 = not within 100 units), S_one.json
import sys, os, json, math, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
os.environ['FIG13_SMOKE'] = '1'; os.environ['NUMBA_ENABLE_CUDASIM'] = '1'; os.environ['FIG13_OUT'] = OUT
src = open(os.path.join(HERE, 'kaggle_sweep.py')).read().replace("\nmain()", "\n")
g = {'__name__': 'sweep'}; exec(compile(src, 'kaggle_sweep.py', 'exec'), g)
RUN = g['RUN']; RUN.update(px_kick=[960, 540], px_angle=[720, 720], watch_units=100.0)        # the real sweep's grids and watch, not the smoke test's
h = RUN['h0'] * RUN['step_mult']; nstep = int(math.ceil(RUN['watch_units'] * math.sqrt(1 / g['G']) / h)); P = g['machine'](1.0, 1.0)
meta = dict(note='mu = lam = 1 exactly, CPU (numba), same grids, step and watch as sweeps lam48/mu48', RUN=RUN, g=g['G'], nstep=nstep, h=h, frames=[])
for kind in ('angle', 'kick'):
    T1, T2, P1, P2, gm = g['grid'](kind, P); t = time.time()
    TS = g['cpu_frame'](T1, T2, P1, P2, nstep, h, RUN['thr'] ** 2, P['A'], P['B'], P['C'], P['U1'], P['U2'], RUN['twin'])
    W, H = gm['px']; np.save(os.path.join(OUT, f'S_one_{kind}.npy'), np.where(TS >= 0, TS * h, -1.0).astype(np.float32).reshape(H, W))
    meta['frames'].append(dict(file=f'S_one_{kind}.npy', kind=kind, k=-1, mu=1.0, lam=1.0, **P, grid=gm, parted=float((TS >= 0).mean()), seconds=time.time() - t))
    json.dump(meta, open(os.path.join(OUT, 'S_one.json'), 'w'), indent=1); print(kind, meta['frames'][-1]['parted'], round(time.time() - t), 's', flush=True)
