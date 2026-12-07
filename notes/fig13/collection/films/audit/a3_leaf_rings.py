import sys, math, numpy as np, time; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from mypend import *
H = 1/1200; rng = np.random.default_rng(5)
# ---- leaf: rebuild its grid from my own energy formula and check p1 lands on E
E = 91.06026670154392; leaf = np.load('sheet_E91_4k_t.npy'); Hh, W = leaf.shape
lo, hi = -7.795, 7.795   # stored p2 range
t2 = -math.pi + (np.arange(W)+.5)/W*2*math.pi; p2 = hi - (np.arange(Hh)+.5)/Hh*(hi-lo)
def p1_of(th2, q2):       # theta1 = 0; solve E = T + V for p1 on the branch omega1 < 0
    c = math.cos(th2); m11, m22, m12 = 4/3, 1/3, c/2; det = m11*m22 - m12*m12; Ek = E - 4.9*(1 - c)
    # T = (m22 p1^2 - 2 m12 p1 p2 + m11 p2^2) / (2 det) = Ek  ->  m22 p1^2 - 2 m12 p2 p1 + (m11 p2^2 - 2 det Ek) = 0
    disc = (m12*q2)**2 - m22*(m11*q2*q2 - 2*det*Ek)
    if disc < 0: return np.nan
    r = [(m12*q2 - math.sqrt(disc))/m22, (m12*q2 + math.sqrt(disc))/m22]
    return [x for x in r if (m22*x - m12*q2)/det < 0][0]    # omega1 < 0
reach = np.argwhere(~np.isnan(leaf)); pick = reach[rng.choice(len(reach), 400, replace=False)]
T2 = t2[pick[:,1]]; P2 = p2[pick[:,0]]; P1 = np.array([p1_of(a, b) for a, b in zip(T2, P2)])
print('leaf: my p1 finite for all picked:', np.isfinite(P1).all(), ' energy check max |E-91.06|:', max(abs(energy(0, a, b, c) - E) for a, b, c in zip(T2, P1, P2)))
z = np.zeros(400); t = time.time(); k = parting(z, T2, P1, P2, H, 383326, 0.1); st = leaf[pick[:,0], pick[:,1]]
ks = np.where(st < 0, -1, np.round(st/H)).astype(int); d = k - ks
print('leaf sample n=400 (%.0fs): same step %d, verdict same %d, stored black %d' % (time.time()-t, (d==0).sum(), ((k>0)==(ks>0)).sum(), (ks<0).sum()))
# ---- rings (run r1): every start, ring energy E_i, angle phi_j
Er = np.load('kaggle_r1_F_R1_rings200_E.npy'); ph = np.load('kaggle_r1_F_R1_rings200_phi.npy'); tr = np.load('kaggle_r1_F_R1_rings200_tstar_s.npy')
print('rings array', tr.shape, 'E', Er[:3], Er[-1], 'phi n', ph.size)
ii = rng.integers(1, len(Er), 400); jj = rng.integers(0, len(ph), 400)
X = np.sqrt(Er[ii])*np.cos(ph[jj]); Y = np.sqrt(Er[ii])*np.sin(ph[jj]); RP1 = (11*X - math.sqrt(7)*Y)/(4*math.sqrt(3)); RP2 = (5*X + math.sqrt(7)*Y)/(4*math.sqrt(3))
print('rings: my energy of the kick = ring energy, max err', max(abs(energy(0,0,a,b) - e) for a, b, e in zip(RP1, RP2, Er[ii])))
st = tr[ii, jj]; t = time.time(); k = parting(z, z, RP1, RP2, H, 1149978, 0.1)
ks = np.where(st < 0, -1, np.round(st/H)).astype(int); d = k - ks
print('rings sample n=400 (%.0fs): same step %d, verdict same %d, stored black %d; disagreements:' % (time.time()-t, (d==0).sum(), ((k>0)==(ks>0)).sum(), (ks<0).sum()),
      [(float(Er[ii][q]), float(st[q]), float(k[q]*H)) for q in np.flatnonzero(d != 0)][:8])
