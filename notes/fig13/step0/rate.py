import numpy as np
exec(open('d.py').read().split('h=0.05')[0])
h=0.05/120; N=16000
ph=np.radians(70); u=np.array([np.cos(ph),np.sin(ph)]); p=u*np.sqrt(25/(u@M@u))
a=np.array([0,0,p[0],p[1]],float); b=a.copy(); b[0]+=1e-4; d=[]
for k in range(N):
    for s in (a,b):
        k1=f(s);k2=f(s+h/2*k1);k3=f(s+h/2*k2);k4=f(s+h*k3); s+=h/6*(k1+2*k2+2*k3+k4)
    d.append(np.linalg.norm(a-b))
d=np.array(d); t=np.arange(1,N+1)*h
env=np.array([d[max(0,i-480):i+1].max() for i in range(N)])
for T in np.arange(.25,4.01,.25): print('t=%.2f gap=%.2e env=%.2e'%(T,d[int(T/h)-1],env[int(T/h)-1]))
m=env<0.1; i1=np.argmax(~m); sl=slice(480,i1)
c=np.polyfit(t[sl],np.log(env[sl]),1); print('fit 0.2 s .. %.2f s (env<0.1): rate %.2f /s, factor %.1f per s, e-fold %.3f s'%(t[i1],c[0],np.exp(c[0]),1/c[0]))
