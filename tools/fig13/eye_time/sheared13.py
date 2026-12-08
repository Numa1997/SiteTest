# The stored eye (sheared, 3840 x 2160, every second pixel) painted on the Fig. 13 scale of 8 Dec 2026 (Numa): never parted = black;
# s = ln(t / 0.3 s) / ln(10000 s / 0.3 s) clamped to 0..1; stops in sRGB: s 0 #ffe94a (yellow), s 0.15 #ff6b5e (light red), s 0.40 #e00f1a (red), s 1 #6a0010 (dark red).
# Parting times: the stored eye to 958 s, with the eye kicks rerun to 2000 s in Kaggle run eyetime1 (as tools/fig13/eye_time/eye_time_data.py).
# Usage: python3 sheared13.py eye_t_full.npy RUN_DIR OUT.png
import sys, os, json, math, numpy as np
from PIL import Image
STOPS = [(0.0, (255, 233, 74)), (0.15, (255, 107, 94)), (0.40, (224, 15, 26)), (1.0, (106, 0, 16))]
def fig13_rgb(t):
    t = np.asarray(t, np.float64); s = np.clip(np.log(np.maximum(t, 1e-9) / 0.3) / math.log(10000 / 0.3), 0, 1)
    out = np.zeros(t.shape + (3,)); done = np.zeros(t.shape, bool)
    for (s0, c0), (s1, c1) in zip(STOPS[:-1], STOPS[1:]):
        m = (s >= s0) & (s <= s1) & ~done; done |= m; u = ((s - s0) / (s1 - s0))[m][:, None]; out[m] = np.array(c0) + (np.array(c1) - np.array(c0)) * u
    out = np.round(out); out[~(t >= 0)] = 0; return out.astype(np.uint8)
if __name__ == '__main__':
    SRC, RUN, OUT = sys.argv[1:4]; flat = np.load(SRC).astype(np.float64).ravel()
    M = json.load(open(os.path.join(RUN, 'ET.json'))); h = M['step_s']
    ei = np.load(os.path.join(RUN, 'ET_eye_index.npy')).astype(np.int64); es = np.load(os.path.join(RUN, 'ET_eye_tsteps.npy')).astype(np.int64)
    flat[ei] = np.where(es >= 0, es * h, -1.0); t = flat.reshape(2160, 3840)
    Image.fromarray(fig13_rgb(t[::2, ::2])).save(OUT); print('saved', OUT, 'parted shown', int((t[::2, ::2] >= 0).sum()))
