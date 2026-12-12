"""Figure 10.2 (the curve-B film, R2 data/fig13/fractal-time/runs/sweeps-films-canti48/canti48-kick-smooth.mp4): which colour scale is it on?

Reads the stored parting times of the 48 maps (R2 data/fig13/fractal-time/runs/kaggle/canti48/S_canti48_kick_KK.npy, float32 t* in s,
-1 = not parted within the 31.9 s watch) and two frames cut from the MP4 at hold times, where the film shows one computed map unblended
(tools/fig13/sweep_film.py: 1.5 s hold on map 1 at the start, 1.5 s hold on map 48 at the turn, 60 frames a second):
  1.2 s  -> map 1 (k = 0),  21.5 s -> map 48 (k = 47).
For each, it paints the same t* on the 5 December scale (tools/fig13/watch_scale.py, the scale sweep_film.py imports) and on scale v2
(R2 data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json) and compares both with the film's pixels (H.264 adds a few levels of error).
  python3 tools/fig13/curveb_v2/proof.py <dir with S_canti48*.{json,npy}> <scale v2 json> <frame 1.2 s png> <frame 21.5 s png> <out.json>
"""
import json, math, os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..')); import watch_scale as WS
sys.path.insert(0, HERE); from v2 import colour as v2colour, load as v2load

D, SJ, F0, F47, OUT = sys.argv[1:6]
v2load(SJ)
M = json.load(open(os.path.join(D, 'S_canti48.json'))); watch = M['RUN']['watch_units'] * math.sqrt(1 / M['g'])
fr = sorted([f for f in M['frames'] if f['kind'] == 'kick'], key=lambda r: r['k'])
res = dict(watch_s=watch, maps={})
for k, png in ((0, F0), (47, F47)):
    t = np.load(os.path.join(D, fr[k]['file']))
    film = np.asarray(Image.open(png).convert('RGB')).astype(int)[:1080, :1920]
    mask = np.ones((1080, 1920), bool); mask[:500, :350] = False            # the pendulum inset, top left
    old = np.round(WS.colour(t, watch)).astype(int).repeat(2, 0).repeat(2, 1)
    new = v2colour(t, watch).astype(int).repeat(2, 0).repeat(2, 1)
    # spots of known parting time: the earliest and latest decile of the parted pixels, and the never-parted ones
    tt = t.repeat(2, 0).repeat(2, 1); parted = (tt >= 0) & mask
    q10, q90 = np.quantile(tt[parted], [0.1, 0.9])
    spots = {}
    for name, sel in (('early (t* <= %.2f s)' % q10, parted & (tt <= q10)), ('late (t* >= %.2f s)' % q90, parted & (tt >= q90)), ('never parted', (tt < 0) & mask)):
        spots[name] = dict(n=int(sel.sum()), film_mean=film[sel].mean(0).round(1).tolist(), old_scale_mean=old[sel].mean(0).round(1).tolist(),
                           v2_mean=new[sel].mean(0).round(1).tolist())
    e_old = np.abs(film - old)[mask]; e_new = np.abs(film - new)[mask]
    res['maps'][fr[k]['file']] = dict(frame=os.path.basename(png), mu=fr[k]['mu'], lam=fr[k]['lam'],
        old_scale=dict(mean_abs_error=round(float(e_old.mean()), 2), share_within_16=round(float((e_old.max(-1) <= 16).mean()), 4)),
        v2=dict(mean_abs_error=round(float(e_new.mean()), 2), share_within_16=round(float((e_new.max(-1) <= 16).mean()), 4)), spots=spots)
json.dump(res, open(OUT, 'w'), indent=1); print(json.dumps(res, indent=1))
