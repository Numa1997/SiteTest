import sys, numpy as np, time; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from mypend import *
H = 1/1200; eye = np.load('derived_deep_eye_t_3000.npy'); Hh, W = eye.shape
p1c = -14.4 + (np.arange(W)+.5)/W*28.8; p2c = 8.1 - (np.arange(Hh)+.5)/Hh*16.2
rng = np.random.default_rng(7)
# 1. compile + example kicks
for P in [(-6.0, 2.0), (4.0, -3.0)]:
    j = int(np.argmin(abs(p1c-P[0]))); i = int(np.argmin(abs(p2c-P[1])))
    print('example', P, 'pixel', (i, j), 'centre', (p1c[j], p2c[i]), 'stored t*', eye[i, j], 'E', energy(0,0,p1c[j],p2c[i]))
# 2. random parted pixels up to 95.8 s
par = np.argwhere((eye > 0) & (eye <= 95.83)); pick = par[rng.choice(len(par), 400, replace=False)]
z = np.zeros(400); t = time.time()
k = parting(z, z, p1c[pick[:,1]], p2c[pick[:,0]], H, 115000, 0.1)
st = eye[pick[:,0], pick[:,1]]; ks = np.round(st/H).astype(int)
d = k - ks; print('parted sample: n=400 time %.0fs, same step %d, |diff|<=1 %d, max |diff| %d' % (time.time()-t, (d==0).sum(), (abs(d)<=1).sum(), abs(d).max()))
print(' worst:', [(float(st[q]), int(k[q])*H) for q in np.argsort(-abs(d))[:5]])
np.save('a1_parted.npy', np.c_[pick, k, ks])
