import sys, numpy as np, time; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from mypend import *
H = 1/1200; eye = np.load('derived_deep_eye_t_3000.npy'); Hh, W = eye.shape; N = int(sys.argv[1])
p1c = -14.4 + (np.arange(W)+.5)/W*28.8; p2c = 8.1 - (np.arange(Hh)+.5)/Hh*16.2
t1 = np.load('kaggle_t1_index.npy'); intail = np.zeros(Hh*W, bool); intail[t1] = True; intail = intail.reshape(Hh, W)
black = eye < 0; print('black pixels %d (%.2f %%); watched to 958 s: %d; only to 95.8 s: %d' % (black.sum(), 100*black.mean(), (black & intail).sum(), (black & ~intail).sum()))
# outside the eye's ellipse? count black pixels by energy band
rng = np.random.default_rng(11); cand = np.argwhere(black & ~intail); pick = cand[rng.choice(len(cand), N, replace=False)]
z = np.zeros(N); t = time.time()
k = parting(z, z, p1c[pick[:,1]], p2c[pick[:,0]], H, 1149978, 0.1)
print('N=%d black-not-tailed pixels followed to 958 s in %.0f s: parted %d' % (N, time.time()-t, (k > 0).sum()), 'at t* =', sorted((k[k>0]*H).round(1).tolist()))
np.save('a2_black_%d.npy' % N, np.c_[pick, k])
