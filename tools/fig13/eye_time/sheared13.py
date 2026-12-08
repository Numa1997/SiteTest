# The stored eye (sheared, 3840 x 2160, every second pixel) painted on the Fig. 13 colour scale v2 of 8 Dec 2026 (Numa):
# tools/fig13/scale/fig13_scale_v2.py -> fig13-scale-v2.json (R2 data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json): s from 64 knots in ln t
# up to 2000 s, s = 0.06 / (1 + log10(t / 2000 s)) after; colour from the 1024-entry CIELAB table at round(s * 1023); never parted = black.
# Parting times: the stored eye to 958 s, with the eye kicks rerun to 2000 s in Kaggle run eyetime1 (as tools/fig13/eye_time/eye_time_data.py).
# Usage: python3 sheared13.py eye_t_full.npy RUN_DIR fig13-scale-v2.json OUT.png
import sys, os, json, math, numpy as np
from PIL import Image
def fig13_rgb(t, SC):
    t = np.asarray(t, np.float64); k = np.array(SC['knots']); lut = np.array(SC['lut_1024'], np.uint8)
    lt = np.log(np.maximum(t, k[0, 0])); s = np.interp(lt, np.log(k[:, 0]), k[:, 1])
    tail = t > SC['t_end']; s[tail] = SC['s_tail'] / (1 + np.log10(t[tail] / SC['t_end']))
    out = lut[np.clip(np.round(s * 1023), 0, 1023).astype(int)]; out[~(t >= 0)] = 0; return out
if __name__ == '__main__':
    SRC, RUN, SCF, OUT = sys.argv[1:5]; SC = json.load(open(SCF)); flat = np.load(SRC).astype(np.float64).ravel()
    M = json.load(open(os.path.join(RUN, 'ET.json'))); h = M['step_s']
    ei = np.load(os.path.join(RUN, 'ET_eye_index.npy')).astype(np.int64); es = np.load(os.path.join(RUN, 'ET_eye_tsteps.npy')).astype(np.int64)
    flat[ei] = np.where(es >= 0, es * h, -1.0); t = flat.reshape(2160, 3840)
    Image.fromarray(fig13_rgb(t[::2, ::2], SC)).save(OUT); print('saved', OUT, 'parted shown', int((t[::2, ::2] >= 0).sum()))
