import numpy as np
z=np.load('iris.npz'); a=z['a']; d=np.linalg.norm(z['a']-z['b'],axis=1)
A,B,C=4/3,1/3,1/2
def w(s):
    th1,th2,p,q=s.T; c=np.cos(th1-th2); det=A*B-C*C*c*c
    return (B*p-C*c*q)/det,(A*q-C*c*p)/det
w1,w2=w(a)
t=np.arange(len(d))/2400
# envelope: running max over 0.2 s window
env=np.array([d[max(0,i-240):i+1].max() for i in range(0,len(d),24)])
tt=t[::24]
for i in range(0,len(tt),10):
    j=i*24
    print('t=%.2f  logd_env=%6.2f  th1=%7.1f deg th2=%7.1f deg  w1=%6.2f w2=%6.2f'%(tt[i],np.log10(env[i]),np.degrees(np.arctan2(np.sin(a[j,0]),np.cos(a[j,0]))),np.degrees(np.arctan2(np.sin(a[j,1]),np.cos(a[j,1]))),w1[j],w2[j]))
    if tt[i]>3.2: break
