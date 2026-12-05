# Independent re-derivation of the numbers of plot set A (skeptic pass, 5 December 2026). Reads deep/eye_t_3000.npy only.
import numpy as np, math, json, sys
SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
T = np.load(SCR + '/deep/eye_t_3000.npy').astype(np.float64)
NY, NX = T.shape; W = 300 * math.sqrt(1 / 9.8)
p1 = -14.4 + (np.arange(NX) + .5) / NX * 28.8; p2 = 8.1 - (np.arange(NY) + .5) / NY * 16.2
P1, P2 = np.meshgrid(p1, p2)
K = (6/7)*P1**2 - (18/7)*P1*P2 + (24/7)*P2**2                    # energy from the stated formula
X = math.sqrt(3)/4*(P1+P2); Y = math.sqrt(3/7)/4*(11*P2-5*P1)
PHI = np.degrees(np.arctan2(Y, X)); PAR = (T >= 0) & (T <= W)
out = {}
out['dtype'] = str(np.load(SCR + '/deep/eye_t_3000.npy').dtype); out['shape'] = T.shape
out['frac_neg'] = float((T < 0).mean()); out['max_t'] = float(T.max())
out['share_window'] = float(PAR.mean())
# rays: K at which the ray phi leaves the window
def exitK(phi):
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    sx, rx = c / (math.sqrt(3)/4), s / (math.sqrt(3/7)/4); q2 = (rx + 5*sx)/16; q1 = sx - q2
    return min(14.4/abs(q1) if q1 else 1e9, 8.1/abs(q2) if q2 else 1e9) ** 2, (q1, q2)
out['ray_exit_K'] = {f'{a}': exitK(a) for a in (0, 30, 45, 60, 62, 66, 90, 96, 120, -60, -61)}
# lowest parted
k = K[PAR]; out['lowest_parted_K'] = float(k.min())
j = np.argmin(np.where(PAR, K, 1e9)); out['lowest_parted'] = dict(K=float(K.flat[j]), phi=float(PHI.flat[j]), t=float(T.flat[j]))
# bands
for lo, hi in ((0, 9.8), (9.8, 29.4), (29.4, 39.2), (39.2, 77.76)):
    m = (K >= lo) & (K < hi)
    tt = T[m]
    out[f'band {lo}-{hi}'] = dict(n=int(m.sum()), share=float(PAR[m].mean()), median_t=float(np.median(T[m & PAR])),
        together=[float(1 - ((tt >= 0) & (tt <= x)).mean()) for x in (1, 3, 10, 30, W)])
# shells 4.24..9.8
for lo, hi in ((4.24, 9.8), (5, 9.8), (7, 9.8), (8, 9.8)):
    m = (K >= lo) & (K < hi); out[f'share {lo}-{hi}'] = float(PAR[m].mean())
# 160-bin onset
kb = np.geomspace(0.1, 720, 161); kc = np.sqrt(kb[:-1]*kb[1:]); idx = np.clip(np.digitize(K.ravel(), kb) - 1, 0, 160); idx[K.ravel() < 0.1] = 160
n = np.bincount(idx, minlength=161)[:160].astype(float)
def sh(tw):
    m = ((T >= 0) & (T <= tw)).ravel(); return np.bincount(idx[m], minlength=161)[:160] / np.maximum(n, 1)
for tw in (3, 10, 30, W):
    s = sh(tw); g = n >= 50
    out[f'onset tw={tw:.2f}'] = {lv: (float(kc[np.where(g & (s >= lv))[0][0]]) if (g & (s >= lv)).any() else None) for lv in (0.01, 0.1, 0.5, 0.9)}
    if tw == W:
        out['peak'] = (float(np.max(s[g & (kc < 77.76)])), float(kc[g & (kc < 77.76)][np.argmax(s[g & (kc < 77.76)])]))
        out['peak_all'] = (float(np.max(s[g])), float(kc[g][np.argmax(s[g])]))
        # last crossing below / monotonic?
        out['share_bins_5_12'] = [(round(float(a), 2), round(float(b), 4)) for a, b in zip(kc, s) if 5 < a < 16]
# medians
Tf = T.ravel(); Pf = PAR.ravel()
meds = []
for b in range(160):
    v = Tf[(idx == b) & Pf]
    if v.size >= 20: meds.append((round(float(kc[b]), 2), round(float(np.median(v)), 2)))
out['median_t_by_bin'] = [m for m in meds if 4 < m[0] < 80]
print(json.dumps(out, indent=0, default=str))
np.save(SCR + '/plots/A-energy-anatomy/_K.npy', K.astype(np.float32)); np.save(SCR + '/plots/A-energy-anatomy/_PHI.npy', PHI.astype(np.float32))
