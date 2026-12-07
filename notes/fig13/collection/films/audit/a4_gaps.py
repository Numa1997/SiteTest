import sys, numpy as np, numba as nb, math; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); from mypend import *
H = 1/1200
@nb.njit
def gaps(p1, p2, nmax, every):
    a0=0.;a1=0.;a2=p1;a3=p2;b0=1e-4;b1=0.;b2=p1;b3=p2; out=np.zeros(nmax//every)
    for k in range(1, nmax+1):
        a0,a1,a2,a3=step(a0,a1,a2,a3,H); b0,b1,b2,b3=step(b0,b1,b2,b3,H)
        if k % every == 0: out[k//every-1]=math.sqrt((a0-b0)**2+(a1-b1)**2+(a2-b2)**2+(a3-b3)**2)
    return out
c1 = -14.4 + (2453+.5)/3840*28.8; c2 = 8.1 - (1480+.5)/2160*16.2   # the film's calm pixel
g = gaps(c1, c2, 1149978, 1200); t = np.arange(1, g.size+1)*1.0
print('calm pixel', c1, c2, 'E', energy(0,0,c1,c2), 'max gap', g.max())
for T in (1,10,100,300,958): print('  t=%4d s  envelope(max so far)=%.2e' % (T, g[:T].max()))
env = np.maximum.accumulate(g); m = t > 20
b = np.polyfit(t[m], env[m], 1); bl = np.polyfit(np.log(t[m]), np.log(env[m]), 1)
print('  linear fit of envelope: slope %.2e per s;  log-log slope %.2f  -> gap 0.1 reached at about %.0f s (%.1f h) if linear' % (b[0], bl[0], (0.1-b[1])/b[0], (0.1-b[1])/b[0]/3600))
w1 = -14.4 + (1120+.5)/3840*28.8; w2 = 8.1 - (813+.5)/2160*16.2; gw = gaps(w1, w2, 7191, 12)   # wild pixel, every 0.01 s
tw = np.arange(1, gw.size+1)*0.01; L = np.log(gw); s = np.polyfit(tw, L, 1)
print('wild pixel', w1, w2, 'gap at end', gw[-1], ' least-squares slope of ln gap: %.3f /s -> ln(1000)/slope = %.2f s; t* stored 5.9925 s; residual sd of ln gap %.2f' % (s[0], math.log(1000)/s[0], np.std(L-np.polyval(s,tw))))
