# Fig. 13, film "The eye, straight, in time": build the Kaggle script from tools/fig13/eye_time/kaggle_eyetime.py and the stored eye.
#   python3 tools/fig13/eye_time/eyetime_launch.py <eye_t_full.npy> <slug> <out dir>
# Writes <out dir>/eyetime_inputs.npz (to be stored in R2 at KEY before the run), kernel.py (the script with its URL and SHA-256) and
# request.json (the Kaggle save request: two T4, internet on, private).
# Masks (np.packbits):
#   EYE  : kicks of the 3840 x 2160 eye under a pixel of either view (inner 1024 x 1024 at R = 9.6, wide 1536 x 1536 at R = sqrt(600), K <= 600 J)
#          that had not parted within 958.315 s: they run again to 2000 s.
#   WIDE : pixels of the wide view with K <= 600 J outside the stored window: one fresh kick each.
#   CHECK: 512 eye kicks that parted (indices and their stored steps), recomputed on the GPU as a check.
# A pixel lies in the window when its centre falls in a stored kick's cell: col = floor((p1 + 14.4)/28.8 * 3840), row = floor((8.1 - p2)/16.2 * 2160).
import sys, os, json, zlib, base64, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SRC, SLUG, OD = sys.argv[1:4]; os.makedirs(OD, exist_ok=True)
KEY = 'data/fig13/fractal-time/runs/kaggle/eyetime1/eyetime_inputs.npz'
A, B, C = 4 / 3, 1 / 3, 1 / 2; Mi = np.linalg.inv(np.array([[A, C], [C, B]])); Is = A + B + 2 * C; mu = (A * B - C * C) / Is
TM = np.vstack([np.array([1, 1]) / np.sqrt(2 * Is), np.sqrt(mu / 2) * (Mi[1] - Mi[0])]); TI = np.linalg.inv(TM)
t = np.load(SRC); H, W = t.shape; HX, HY = 14.4, 8.1; STEP = 0.05 / 120 * 2
def view(N, R):
    xs = -R + (np.arange(N) + .5) / N * 2 * R; GX, GY = np.meshgrid(xs, -xs)
    q1 = TI[0, 0] * GX + TI[0, 1] * GY; q2 = TI[1, 0] * GX + TI[1, 1] * GY
    col = np.floor((q1 + HX) / (2 * HX) * W).astype(np.int64); row = np.floor((HY - q2) / (2 * HY) * H).astype(np.int64)
    ins = (col >= 0) & (col < W) & (row >= 0) & (row < H); return ins, row * W + col, GX ** 2 + GY ** 2
i1, f1, _ = view(1024, 9.6); i2, f2, K2 = view(1536, math.sqrt(600)); d2 = K2 <= 600
used = np.unique(np.concatenate([f1[i1], f2[i2 & d2]])); rerun = used[t.ravel()[used] < 0]
eye = np.zeros(t.size, bool); eye[rerun] = True; wide = (~i2 & d2).ravel()
par = np.flatnonzero(t.ravel() >= 0); rng = np.random.default_rng(11); cs = np.sort(rng.choice(par, 512, replace=False))
steps = np.round(t.ravel()[cs].astype(np.float64) / STEP).astype(np.int64)
assert np.allclose(steps * STEP, t.ravel()[cs], rtol=0, atol=1e-4)
import hashlib
np.savez(os.path.join(OD, 'eyetime_inputs.npz'), eye=np.packbits(eye), wide=np.packbits(wide), check_idx=cs, check_step=steps)
sha = hashlib.sha256(open(os.path.join(OD, 'eyetime_inputs.npz'), 'rb').read()).hexdigest()
src = open(os.path.join(HERE, 'kaggle_eyetime.py')).read().replace('@@URL@@', 'https://phyeinusul.com/r2/' + KEY, 1).replace('@@SHA@@', sha, 1)
compile(src, 'kernel', 'exec'); open(os.path.join(OD, 'kernel.py'), 'w').write(src)
json.dump(dict(slug=SLUG, text=src, language='python', kernelType='script', isPrivate=True, enableGpu=True, enableInternet=True,
               machineShape='NvidiaTeslaT4', sessionTimeoutSeconds=43200, kernelExecutionType='SaveAndRunAll', newTitle=SLUG.split('/')[-1]), open(os.path.join(OD, 'request.json'), 'w'))
print(dict(eye_rerun=int(eye.sum()), used_eye_kicks=int(used.size), wide_fresh=int(wide.sum()), check=int(cs.size), key=KEY, sha256=sha,
           bytes=os.path.getsize(os.path.join(OD, 'eyetime_inputs.npz')), chars=len(src)))
