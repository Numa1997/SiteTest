import numpy as np
A,B,C,U1,U2=4/3,1/3,1/2,14.7,4.9
def f(s):
    a,b,p,q=s; d=a-b; c=np.cos(d); sn=np.sin(d); det=A*B-C*C*c*c
    w1=(B*p-C*c*q)/det; w2=(A*q-C*c*p)/det; e=C*w1*w2*sn
    return np.array([w1,w2,-e-U1*np.sin(a),e-U2*np.sin(b)])
def run(s,T=6.67,h=1/2400):
    n=int(round(T/h)); out=np.empty((n+1,4)); s=np.array(s,float); out[0]=s
    for i in range(n):
        k1=f(s);k2=f(s+h/2*k1);k3=f(s+h/2*k2);k4=f(s+h*k3); s=s+h/6*(k1+2*k2+2*k3+k4); out[i+1]=s
    return out
def K(p1,p2): return 6/7*p1*p1-18/7*p1*p2+24/7*p2*p2
import sys
for name,(p1,p2) in [('low',(3,0)),('iris',(3.03,4.03)),('high',(20,0)),('high2',(0,10))]:
    a=run([0,0,p1,p2]); b=run([1e-4,0,p1,p2]); d=np.minimum(np.linalg.norm(a-b,axis=1),1)
    t=np.arange(len(d))/2400
    v=np.clip(np.log(1000*d.mean())/np.log(1000),0,1)
    print(name,p1,p2,'K=%.2f'%K(p1,p2),'mean d=%.3g v=%.2f'%(d.mean(),v),'final d=%.3g'%d[-1])
    for T in [0.5,1,2,3,4,5,6,6.67]:
        i=int(T*2400); print('   t=%.1f d=%.3g'%(T,d[i]),end='')
    print()
    np.savez(name+'.npz',a=a,b=b,d=d)
