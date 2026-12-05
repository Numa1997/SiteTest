# Skeptic pass part 2: direction profiles (A3), onset fingers (A4), window coverage of the streak columns (A7).
import numpy as np, math, json
SCR = '/tmp/claude-0/-home-user-SiteTest/2a9bceac-491c-530e-9668-74fe2402bb3b/scratchpad'
T = np.load(SCR + '/deep/eye_t_3000.npy'); W = 300 * math.sqrt(1 / 9.8)
K = np.load(SCR + '/plots/A-energy-anatomy/_K.npy').astype(float).ravel(); PHI = np.load(SCR + '/plots/A-energy-anatomy/_PHI.npy').astype(float).ravel()
PAR = ((T >= 0) & (T <= W)).ravel(); PF = np.mod(PHI, 180)
pb = np.linspace(-180, 180, 181); pc = (pb[:-1] + pb[1:]) / 2
def prof(lo, hi, bins=pb, ph=PHI):
    m = (K >= lo) & (K < hi); n, _ = np.histogram(ph[m], bins); k, _ = np.histogram(ph[m & PAR], bins); return k / np.maximum(n, 1), n
print('--- A3 bands, 2 deg bins')
for lo, hi in ((0, 9.8), (9.8, 29.4), (29.4, 39.2), (39.2, 77.76)):
    s, n = prof(lo, hi)
    print(f'band {lo}-{hi}: share at phi 0 bin {s[90]:.3f} / -1 bin {s[89]:.3f}; at +90 {s[135]:.3f} {s[134]:.3f}; at -90 {s[45]:.3f} {s[44]:.3f}; at +60 {s[120]:.3f} {s[119]:.3f}; at -60 {s[60]:.3f} {s[59]:.3f}')
    # local minima below 0.6
    lows = [(float(pc[i]), round(float(s[i]), 3)) for i in range(180) if s[i] < 0.6 and s[i] <= s[i-1] and s[i] <= s[(i+1) % 180]]
    print('   local minima < 60 %:', lows)
    below50 = pc[s < 0.5]; print('   bins < 50 %:', below50.tolist() if below50.size < 60 else f'{below50.size} bins')
    print('   bins == 0 :', pc[s == 0].tolist() if (s == 0).sum() < 40 else (s == 0).sum())
print('--- A1b: fold wedge opening, 1 deg x shells, share in phi 70..95 vs K')
for lo, hi in ((10, 12), (12, 14), (14, 16), (16, 18), (18, 20), (20, 23), (23, 26), (26, 29.4), (29.4, 33), (33, 39.2)):
    s, n = prof(lo, hi, np.arange(-180, 181, 1.0)); c = np.arange(-179.5, 180, 1.0)
    w = (c > 60) & (c < 110); print(f'K {lo}-{hi}: min share in 60..110 {s[w].min():.3f} at {c[w][np.argmin(s[w])]}; bins<50% in 60..110:', c[w][s[w] < 0.5].tolist()[:3], '...', c[w][s[w] < 0.5].tolist()[-3:])
print('--- A4 fingers: folded 1 deg bins, 5 deg running mean; per shell peak share & direction in 0-90, 90-180 (raw and smoothed)')
kb4 = np.geomspace(3.0, 77.76, 41); fb = np.arange(0, 180.5, 1.0); fc = fb[:-1] + .5
for b in range(4, 18):
    lo, hi = kb4[b], kb4[b + 1]; s, n = prof(lo, hi, fb, PF)
    sm = np.convolve(np.r_[s[-2:], s, s[:2]], np.ones(5) / 5, 'valid')
    ia = int(np.argmax(sm[:90])); ib = 90 + int(np.argmax(sm[90:]))
    # half-max extent and plain centroid of share above 50 % of peak
    def ext(sl):
        seg = sm[sl]; j = np.argmax(seg); hm = seg[j] / 2; ii = np.where(seg >= hm)[0]; return float(fc[sl][ii.min()]), float(fc[sl][ii.max()])
    print(f'K {math.sqrt(lo*hi):6.2f} shell {PAR[(K>=lo)&(K<hi)].mean():.3f} median {np.median(sm):.3f} | A: peak {sm[ia]:.3f} at {fc[ia]} halfmax {ext(slice(0,90))} | B: peak {sm[ib]:.3f} at {fc[ib]} halfmax {ext(slice(90,180))}')
print('--- A7 coverage: in each shell, folded 0.5 deg bins with >= 150 kicks near 60 and 120')
kb7 = np.geomspace(30, 300, 41); fb7 = np.arange(30, 150.25, 0.5); fc7 = fb7[:-1] + .25
for b in range(17, 40):
    lo, hi = kb7[b], kb7[b + 1]; m = (K >= lo) & (K < hi)
    n, _ = np.histogram(PF[m], fb7); k, _ = np.histogram(PF[m & PAR], fb7)
    cov = n >= 150
    def runs(mask):
        r = []; i = 0
        while i < len(mask):
            if mask[i]:
                e = i
                while e + 1 < len(mask) and mask[e + 1]: e += 1
                r.append((float(fb7[i]), float(fb7[e + 1]))); i = e + 1
            else: i += 1
        return r
    s = np.where(cov, k / np.maximum(n, 1), np.nan)
    print(f'K {math.sqrt(lo*hi):6.1f}: covered {runs(cov)}  max share {np.nanmax(s):.3f} at {fc7[np.nanargmax(s)]}; share>=0.5 bins {runs(np.nan_to_num(s)>=0.5)}')
# any parted kick above 180 J, share above 180 J
m = K >= 183.9 * 0.97
print('K>=178 J: kicks', int(m.sum()), 'parted', int((m & PAR).sum()), 'share', float(PAR[m].mean()))
