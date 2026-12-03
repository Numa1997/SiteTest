import numpy as np
exec(open('d.py').read().split('h=0.05')[0])
h=0.05/120; N=16000
cases=[(25,5),(25,30),(25,15)]
P=[];lab=[]
for K0,deg in cases:
    ph=np.radians(deg); u=np.array([np.cos(ph),np.sin(ph)]); s=np.sqrt(K0/(u@M@u)); P.append(u*s); lab.append('%g J dir %d'%(K0,deg))
P=np.array(P).T; n=P.shape[1]
a=np.zeros((4,n)); a[2:]=P; b=a.copy(); b[0]+=1e-4
marks=[int(t/h) for t in (1,2,3,4,5,6,6.6)]; rec=[]
for k in range(1,N+1):
    for s in (a,b):
        k1=f(s);k2=f(s+h/2*k1);k3=f(s+h/2*k2);k4=f(s+h*k3); s+=h/6*(k1+2*k2+2*k3+k4)
    if k in marks: rec.append(np.linalg.norm(a-b,axis=0))
rec=np.array(rec)
print('t (s):     ', '  '.join('%7s'%t for t in (1,2,3,4,5,6,6.6)))
for i in range(n): print('%-16s'%lab[i],'  '.join('%7.1e'%x for x in rec[:,i]))

