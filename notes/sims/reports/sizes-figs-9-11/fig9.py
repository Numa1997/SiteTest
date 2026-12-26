"""Fig. 9: blending error and size of a table of the mother response g over (alpha, kappa). Local study, numpy only.
x(t) is exactly linear in G, G', G'' where G solves G''' + al G'' + G' + ka G = 0, G=G'=0, G''=1, tau = sqrt(k+Kp) t,
al = (c+Kd)/sqrt(k+Kp), ka = Ki/(k+Kp)^1.5, c = 2 zeta sqrt(k) (m = 1 kg)."""
import numpy as np, zlib, sys
rng = np.random.default_rng(1)
def sample(n):
    """slider states drawn uniformly on every slider; half of them with Ki = 0"""
    k = rng.uniform(1.5, 90, n); z = rng.uniform(0.01, 0.9, n); Kp = rng.uniform(0, 60, n); Kd = rng.uniform(0, 12, n)
    Ki = rng.uniform(0, 60, n) * (rng.random(n) < 0.5)
    b = k + Kp; a = 2*z*np.sqrt(k) + Kd
    return a/np.sqrt(b), Ki/b**1.5, b
def run(al, ka, taus):
    """G, G', G'' for arrays of (al, ka) at the taus (uniform), by the exact matrix step"""
    n = al.size; A = np.zeros((n,3,3)); A[:,0,1]=1; A[:,1,2]=1; A[:,2,0]=-ka; A[:,2,1]=-1; A[:,2,2]=-al
    M = A*(taus[1]-taus[0]); s = max(0,int(np.ceil(np.log2(max(1e-9,np.abs(M).sum(2).max())/0.5)))); M = M/2**s
    E = np.broadcast_to(np.eye(3),(n,3,3)).copy(); T = E.copy()
    for q in range(1,16): T = T@M/q; E = E+T
    for _ in range(s): E = E@E
    y = np.zeros((n,3)); y[:,2]=1; out = np.empty((taus.size,n,3))
    with np.errstate(over='ignore', invalid='ignore'):
        for i in range(taus.size): out[i]=y; y = np.einsum('nij,nj->ni',E,y)
    return out
def outputs(Y, al):
    """the three dimensionless free responses: x from a unit x0, from a unit v0 (times sqrt b), from a unit integral drive"""
    return np.stack([Y[...,2]+al*Y[...,1], Y[...,1], Y[...,0]])
def rate(al, ka):
    return np.array([np.roots([1,a,1,k]).real.max() for a,k in zip(al,ka)])
A0, R0 = 0.02, 0.001                     # node spacing: uniform in asinh(alpha/A0) and asinh(rho/R0), rho = Ki/(a b)
TOP = np.arcsinh(1/R0)                   # rho = 1, the stability edge, is a grid line
def stencil(f, i, order):
    if order == 1: return i, [0,1], [1-f, f]
    j = np.maximum(i-1,0); t = f + (i-j)
    return j, [0,1,2,3], [-(t-1)*(t-2)*(t-3)/6, t*(t-2)*(t-3)/2, -t*(t-1)*(t-3)/2, t*(t-1)*(t-2)/6]
def study(du, dw, order, al, ka, b, taus):
    """largest error of the three responses over 60 s when blending the neighbouring nodes"""
    truth = outputs(run(al,ka,taus), al)
    dw = TOP/np.ceil(TOP/dw); u, w = np.arcsinh(al/A0)/du, np.arcsinh(ka/al/R0)/dw
    iu, iw = np.floor(u).astype(int), np.floor(w).astype(int)
    bi, oi, wu = stencil(u-iu, iu, order); bj, oj, ww = stencil(w-iw, iw, order); blend = 0
    for i,a_ in zip(oi,wu):
        for j,b_ in zip(oj,ww):
            an = A0*np.sinh((bi+i)*du); kn = an*R0*np.sinh(np.minimum((bj+j)*dw, TOP))
            blend = blend + (a_*b_)[None,None,:]*outputs(run(an,kn,taus),an)
    mask = taus[:,None] <= np.sqrt(b)[None,:]*60
    return (np.abs(blend-truth)*mask[None]).max((0,1))
al, ka, b = sample(20000); rho = ka/al
print('alpha %.4f..%.2f over slider samples; share of states that grow (rho > 1): %.4f' % (al.min(), al.max(), (rho>1).mean()))
idx = np.where(rho<=1)[0][:600]; taus = np.arange(0, 735.01, 0.25)
for du,dw,order in [(0.25,0.5,1),(0.125,0.25,1),(0.25,0.5,3),(0.125,0.25,3),(0.09,0.18,3)]:
    e = study(du,dw,order,al[idx],ka[idx],b[idx],taus)
    print('du %.3f dw %.3f order %d: max %.4f  99%% %.5f  median %.6f' % (du,dw,order,e.max(),np.quantile(e,.99),np.median(e)), flush=True)

# ---- the 81 x 44 table itself: bytes, and the error of reading between stored times ----
import zlib
du, dw, R0 = 0.09, 0.18, 0.001
nu = int(np.ceil(np.arcsinh(11.7/A0)/du))+2; top = np.arcsinh(1/R0); nw = int(np.ceil(top/dw))+1
an = A0*np.sinh(np.arange(nu)*du); rn = R0*np.sinh(np.arange(nw)*top/(nw-1))
for dt in (0.25, 0.125):
    taus = np.arange(0, 735.01, dt); raw = 0; comp = 0; lens = []
    for i in range(nu):                                    # one row of nodes at a time
        a = np.full(nw, an[i]); Y = outputs(run(a, an[i]*rn, taus), a)        # 3, T, nw
        for j in range(nw):
            y = Y[:,:,j]; live = np.nonzero((np.abs(y - y[:,-1:]) > 2e-4).any(0))[0]
            L = min(taus.size, (live[-1] if live.size else 0)+2); lens.append(L)
            y = y[:,:L]; q = np.round(y/np.abs(y).max(1, keepdims=True)*32767).astype('<i2')
            raw += q.nbytes + 12; comp += len(zlib.compress(np.diff(q, axis=1, prepend=0).astype('<i2').tobytes(), 6)) + 12
    print('dtau %.3f: %d x %d = %d nodes, raw %.1f MB, delta+zlib %.1f MB, median node %d samples, largest %d' % (dt, nu, nw, nu*nw, raw/1e6, comp/1e6, np.median(lens), max(lens)), flush=True)
# error of reading between stored times (4-point cubic), against a 8x finer solve
al, ka, b = sample(400); keep = ka <= al; al, ka, b = al[keep], ka[keep], b[keep]
for dt in (0.25, 0.125):
    fine = np.arange(0, 60.0001, dt/8); Y = outputs(run(al, ka, fine), al); c = Y[:, ::8, :]
    n = c.shape[1]; k = np.arange(fine.size)//8; k = np.clip(k-1, 0, n-4); t = np.arange(fine.size)/8 - k
    w = [-(t-1)*(t-2)*(t-3)/6, t*(t-2)*(t-3)/2, -t*(t-1)*(t-3)/2, t*(t-1)*(t-2)/6]
    e = np.abs(sum(w[m][None,:,None]*c[:, k+m, :] for m in range(4)) - Y).max((0,1))
    print('time step %.3f: max %.2e  99%% %.2e' % (dt, e.max(), np.quantile(e,.99)))
