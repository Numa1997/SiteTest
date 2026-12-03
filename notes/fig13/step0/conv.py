import numpy as np
A,B,C,U1,U2=4/3,1/3,1/2,14.7,4.9
def f(s):
    a,b,p,q=s; d=a-b; c=np.cos(d); sn=np.sin(d); det=A*B-C*C*c*c
    w1=(B*p-C*c*q)/det; w2=(A*q-C*c*p)/det; e=C*w1*w2*sn
    return np.array([w1,w2,-e-U1*np.sin(a),e-U2*np.sin(b)])
def vmap(P,h,T=6.67,off=1e-4):
    N=int(round(T/h)); n=P.shape[1]; a=np.zeros((4,n)); a[2:]=P; b=a.copy(); b[0]+=off; S=np.zeros(n)
    for k in range(N):
        for s in (a,b):
            k1=f(s);k2=f(s+h/2*k1);k3=f(s+h/2*k2);k4=f(s+h*k3); s+=h/6*(k1+2*k2+2*k3+k4)
        S+=np.minimum(np.linalg.norm(a-b,axis=0),1)
    return np.clip(np.log(1000*S/N)/np.log(1000),0,1)
rng=np.random.default_rng(1)
# 600 strikes with energies 10-80 J (the chaotic zone), random directions
K=rng.uniform(10,80,600); ph=rng.uniform(0,np.pi,600); u=np.stack([np.cos(ph),np.sin(ph)])
M=np.array([[6/7,-9/7],[-9/7,24/7]]); P=u*np.sqrt(K/np.einsum('in,ij,jn->n',u,M,u))
h=0.05/120
v1=vmap(P,h); v1b=vmap(P,h); v2=vmap(P,h/2)
print('repeat identical:',np.array_equal(v1,v1b))
d=np.abs(v1-v2); print('step halved: |dv| median %.4f, 90%% %.4f, max %.3f; class (v>0.5) changed for %d of 600'%(np.median(d),np.quantile(d,.9),d.max(),((v1>.5)!=(v2>.5)).sum()))
v3=vmap(P,h,off=2e-4); print('twin offset doubled: class changed for %d of 600, median |dv| %.3f'%(((v1>.5)!=(v3>.5)).sum(),np.median(np.abs(v1-v3))))
v4=vmap(P,h,T=13.34); print('watch doubled: bright %d -> %d of 600; dark (v<0.2) %d -> %d'%((v1>.5).sum(),(v4>.5).sum(),(v1<.2).sum(),(v4<.2).sum()))
