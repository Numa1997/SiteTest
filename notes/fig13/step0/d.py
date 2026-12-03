import numpy as np
A,B,C,U1,U2=4/3,1/3,1/2,14.7,4.9
def f(s):
    a,b,p,q=s; d=a-b; c=np.cos(d); sn=np.sin(d); det=A*B-C*C*c*c
    w1=(B*p-C*c*q)/det; w2=(A*q-C*c*p)/det; e=C*w1*w2*sn
    return np.array([w1,w2,-e-U1*np.sin(a),e-U2*np.sin(b)])
M=np.array([[6/7,-9/7],[-9/7,24/7]])
def ring(K0,n):
    ph=np.linspace(0,np.pi,n,endpoint=False); u=np.stack([np.cos(ph),np.sin(ph)])
    s=np.sqrt(K0/np.einsum('in,ij,jn->n',u,M,u)); return u*s, np.degrees(ph)
h=0.05/120; N=16000
for K0 in [25,150]:
    p,ph=ring(K0,36); n=p.shape[1]
    a=np.zeros((4,n)); a[2:]=p; b=a.copy(); b[0]+=1e-4
    S=np.zeros(n); top=np.zeros(n); flips=np.zeros(n); prev=np.cos(a[1])<0
    for k in range(N):
        for s in (a,b):
            k1=f(s);k2=f(s+h/2*k1);k3=f(s+h/2*k2);k4=f(s+h*k3); s+=h/6*(k1+2*k2+2*k3+k4)
        S+=np.minimum(np.linalg.norm(a-b,axis=0),1)
        nt=(np.cos(a[0])<-0.7)|(np.cos(a[1])<-0.7); top+=nt
    v=np.clip(np.log(1000*S/N)/np.log(1000),0,1)
    spin=p[0]+p[1]; fold=(11*p[1]-5*p[0])/16
    print('K=%g J'%K0)
    for i in range(n):
        print('  dir %5.1f deg p=(%6.2f,%6.2f) spin p_phi=%6.2f fold p_D=%6.2f  v=%.2f  time a rod within 45deg of upright %.2f s'%(ph[i],p[0,i],p[1,i],spin[i],fold[i],v[i],top[i]*h))
