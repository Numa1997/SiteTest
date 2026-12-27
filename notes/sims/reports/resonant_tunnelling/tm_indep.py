# Independent transfer-matrix (piecewise-constant V, hbar=m=1) packet average of the transmission, written for this audit.
# Run from the repository root: python3 notes/sims/reports/resonant_tunnelling/tm_indep.py
import json,numpy as np,sys
d=json.load(open('public/data/resonant-tunnelling/2026-11-18/kaggle/index.json'))
def T_of_k(k,faces,Vs,b):
    E=0.5*k*k; VR=-b
    # start with transmitted wave in right lead, integrate (psi,psi') back to the left face
    kR=np.sqrt(2*(E-VR)+0j); psi=np.ones_like(k,complex); dpsi=1j*kR
    for (a,c),V in zip(zip(faces[:-1],faces[1:])[::-1] if False else list(zip(faces[:-1],faces[1:]))[::-1],Vs[::-1]):
        q=np.sqrt(2*(E-V)+0j); q=np.where(np.abs(q)<1e-9,1e-9,q); L=c-a
        cs,sn=np.cos(q*L),np.sin(q*L)
        psi,dpsi=cs*psi-sn/q*dpsi, q*sn*psi+cs*dpsi
    A=(psi+dpsi/(1j*k))/2          # incident amplitude
    return (kR.real/k)/np.abs(A)**2
def structure(s,nsl=4000):
    N,P,D,V0,b=s['N'],s['P'],s['D'],s['V0'],s['bias']
    for c0 in (0.0,0.25):
        cs=[c0+(i-(N-1)/2)*P for i in range(N)]
        if all(abs((f-.25)/.5-round((f-.25)/.5))<1e-9 for c in cs for f in (c-D/2,c+D/2)): break
    xl,xr=cs[0]-D/2,cs[-1]+D/2
    inside=lambda x:any(abs(x-c)<D/2 for c in cs)
    fs=sorted({c+s_*D/2 for c in cs for s_ in (-1,1)})
    if b:
        g=sorted(set(np.round(np.linspace(xl,xr,int((xr-xl)/0.005)+1),9))|set(np.round(fs,9))); fs=g
    Vs=[(V0 if inside((a+c)/2) else 0)-(b*((a+c)/2-xl)/(xr-xl) if b else 0) for a,c in zip(fs[:-1],fs[1:])]
    return fs,Vs
res=[]
for r in d['runs']:
    s=r['spec']
    if s['shape']!='flat': continue
    k0=np.sqrt(2*s['E']); sk=1/(2*s['sx'])
    k=np.linspace(max(2e-4,k0-7*sk),k0+7*sk,3001)
    w=np.exp(-2*s['sx']**2*(k-k0)**2)
    fs,Vs=structure(s)
    T=float((w*T_of_k(k,fs,Vs,s['bias'])).sum()/w.sum())
    res.append((abs(T-r['T_ref']),T,r['T_ref'],r['status'],r['file'],s['bias']))
res.sort(reverse=True)
for st in ('kept','rebuilt'):
    for bi in (False,True):
        v=[x for x in res if x[3]==st and bool(x[5])==bi]
        if v:
            a=np.array([x[0] for x in v]); print(st,'bias' if bi else 'no bias',len(v),'max |T_mine-T_ref| %.2e'%a.max(),'median %.2e'%np.median(a),'worst',v[0][4],v[0][1],v[0][2])
