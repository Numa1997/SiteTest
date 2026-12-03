import numpy as np
exec(open('d.py').read().split('h=0.05')[0])
h=0.05/120; N=16000
cases=[(25,70),(25,100),(150,60),(150,90),(5,45)]
P=[];lab=[]
for K0,deg in cases:
    ph=np.radians(deg); u=np.array([np.cos(ph),np.sin(ph)]); s=np.sqrt(K0/(u@M@u)); P.append(u*s); lab.append('%g J dir %d'%(K0,deg))
P=np.array(P).T; n=P.shape[1]
a=np.zeros((4,n)); a[2:]=P; b=a.copy(); b[0]+=1e-4
marks=[int(t/h) for t in (0.5,1,2,3,4,5,6,6.67)]; rec=[]
for k in range(1,N+1):
    for s in (a,b):
        k1=f(s);k2=f(s+h/2*k1);k3=f(s+h/2*k2);k4=f(s+h*k3); s+=h/6*(k1+2*k2+2*k3+k4)
    if k in marks: rec.append(np.linalg.norm(a-b,axis=0))
rec=np.array(rec)
print('t (s):     ', '  '.join('%7s'%t for t in (0.5,1,2,3,4,5,6,6.67)))
for i in range(n): print('%-16s'%lab[i],'  '.join('%7.1e'%x for x in rec[:,i]))
# map: high energy bright pixels near fold lines
from PIL import Image
im=np.asarray(Image.open('/home/claude/SiteTest/public/images/fig13/chaos-map-rods-P20.png')); v=(im[...,3]/255.0)**(1/0.8)
MW,MH,PW,PH=1280,720,20*16/9,20
x=(np.arange(MW)+.5)/MW-.5; y=.5-(np.arange(MH)+.5)/MH; P1,P2=np.meshgrid(x*2*PW,y*2*PH)
K=6/7*P1**2-18/7*P1*P2+24/7*P2**2
ang=np.degrees(np.arctan2(P2,P1))%180
fl=[np.degrees(np.arctan2(1,k))%180 for k in (19-4*np.sqrt(21),19+4*np.sqrt(21))]
print('fold-line directions (deg):',np.round(fl,2))
dist=np.min([np.minimum(abs(ang-q),180-abs(ang-q)) for q in fl],axis=0)
m=K>196; br=m&(v>.5)
print('K>196 J: area within 3 deg of a fold line %.1f%%; bright pixels within 3 deg: %.1f%%'%(100*(dist[m]<3).mean(),100*(dist[br]<3).mean()))
