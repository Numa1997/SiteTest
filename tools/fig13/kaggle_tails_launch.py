# Fig. 13: launch the full tails on Kaggle (7 December 2026; run card notes/fig13/collection/films/runcard-full-tails.md).
# Builds the mask of starts that were never watched past 300 units (95.8 s) although shown black, from the stored arrays, puts it into
# tools/fig13/kaggle_fractal_deep.py (VERSION line and MASK_B64), and writes the Kaggle save request (two T4, internet on, private).
#   python3 tools/fig13/kaggle_tails_launch.py eye  EYE_T.npy T1_INDEX.npy  half(1|2)  SLUG OUT.json
#   python3 tools/fig13/kaggle_tails_launch.py r200 TSTAR_S.npy B_INDEX.npy             SLUG OUT.json
# Inputs (R2, checked against notes/fig13/runs/r2/): eye_t_3000.npy and F_E1_eye4k_tail3000_index.npy (derived-deep, kaggle-t1);
# F_R1_rings200_tstar_s.npy and F_R1_rings200_B_index.npy (kaggle-r1). Mask: not parted within 300 units (t* < 0 or > 95.8317 s) and not
# in the stored tail index. The push is one curl to api.kaggle.com (kernels.KernelsApiService/SaveKernel), done by hand after reading OUT.
import sys, os, json, zlib, base64
import numpy as np
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W300 = 114998 * (0.05 / 120 * 2)                               # 300 units at the stored step: 95.83166 s
kind = sys.argv[1]
t = np.load(sys.argv[2]); tail = np.load(sys.argv[3]).astype(np.int64)
notp = ((t < 0) | (t > W300 * (1 + 1e-9))).ravel()
followed = np.zeros(t.size, bool); followed[tail] = True
assert not (followed & ~notp).any(), 'a followed start counts as parted within 300 units'
m = notp & ~followed; sel = np.flatnonzero(m)
if kind == 'eye':
    half = int(sys.argv[4]); slug, out = sys.argv[5:7]; cut = sel.size // 2
    part = sel[:cut] if half == 1 else sel[cut:]; mm = np.zeros(t.size, bool); mm[part] = True; version = f'f-eye{half}'
    print(f'eye: {notp.sum()} not parted at 300 units, {followed.sum()} followed by t1, {sel.size} never followed; this half: {part.size}')
elif kind == 'r200':
    slug, out = sys.argv[4:6]; mm = m; version = 'f-r200'
    print(f'rings200: {notp.sum()} not parted at 300 units, {followed.sum()} followed by r1 pass B, {sel.size} never followed')
else: raise SystemExit('kind: eye or r200')
b64 = base64.b64encode(zlib.compress(np.packbits(mm).tobytes(), 9)).decode()
src = open(os.path.join(REPO, 'tools/fig13/kaggle_fractal_deep.py')).read()
line = [l for l in src.splitlines() if l.startswith('VERSION = ')][0]
src = src.replace(line, f"VERSION = '{version}'", 1).replace("'@@MASK_B64@@'", repr(b64), 1)
compile(src, 'kernel', 'exec')
json.dump(dict(slug=slug, text=src, language='python', kernelType='script', isPrivate=True, enableGpu=True, enableInternet=True,
               machineShape='NvidiaTeslaT4', sessionTimeoutSeconds=43200, kernelExecutionType='SaveAndRunAll', newTitle=slug.split('/')[-1]), open(out, 'w'))
print(out, version, int(mm.sum()), 'starts,', len(src), 'characters')
