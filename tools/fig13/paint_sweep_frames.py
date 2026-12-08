# Fig. 13, task C: paint the kick maps of a shape sweep on the fixed warm scale (tools/fig13/watch_scale.py) for the slider page
# tools/fig13/gift/shapes.html. Runs on Kaggle CPU (tools/fig13/kaggle_cpu_launch.py, --pack tools/fig13/watch_scale.py).
#   python3 paint_sweep_frames.py <in dir> <out dir>
# In: S_<sweep>.json and S_<sweep>_kick_KK.npy (float32 t* in s, -1 = not parted within the watch) of every sweep found in <in>.
# Out per sweep: <sweep>/kick_KK.png (960 x 540, one start per pixel, no smoothing; black = not parted within the 31.9 s watch) and
# <sweep>/frames.json (mu, lam, E_top, the axes window R, the parted share, the watch); every picture read back and compared with the
# colours it was painted from (proof in frames.json).
import sys, os, json, glob
import numpy as np
from PIL import Image
IN, OUT = sys.argv[1], sys.argv[2]; sys.path.insert(0, os.path.join(IN, 'scripts')); import watch_scale as WS
for meta_file in sorted(glob.glob(os.path.join(IN, 'S_*.json'))):
    M = json.load(open(meta_file)); sweep = M['sweep']; watch = M['RUN']['watch_units'] * WS.UNIT; os.makedirs(os.path.join(OUT, sweep), exist_ok=True)
    frames = []; ok_all = True
    for f in sorted((x for x in M['frames'] if x['kind'] == 'kick'), key=lambda x: x['k']):
        t = np.load(os.path.join(IN, f['file'])); rgb = np.round(WS.colour(np.nan_to_num(t, nan=-1.0), watch)).astype(np.uint8)
        name = f"kick_{f['k']:03d}.png" if 'ij' in f else f"kick_{f['k']:02d}.png"; Image.fromarray(rgb, 'RGB').save(os.path.join(OUT, sweep, name), optimize=True)
        back = np.asarray(Image.open(os.path.join(OUT, sweep, name)).convert('RGB')); ok = bool((back == rgb).all()); ok_all &= ok
        frames.append(dict(k=f['k'], file=name, mu=f['mu'], lam=f['lam'], **({'ij': f['ij']} if 'ij' in f else {}), E_top=f['E_top'], R=f['grid']['R'], X=f['grid']['X'], Y=f['grid']['Y'],
                           parted=float((t >= 0).mean()), readback=ok))
    json.dump(dict(sweep=sweep, note=M['note'], watch_s=watch, scale='tools/fig13/watch_scale.py (warm, 0.3 s to 958 s; this watch uses up to 31.9 s)',
                   axes=f['grid'].get('axes', ''), frames=frames, readback_all=ok_all), open(os.path.join(OUT, sweep, 'frames.json'), 'w'), indent=1)
    print(sweep, len(frames), 'frames, read back identical:', ok_all, flush=True)
