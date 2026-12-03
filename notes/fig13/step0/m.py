import numpy as np
from PIL import Image
im=np.asarray(Image.open('/home/claude/SiteTest/public/images/fig13/chaos-map-rods-P20.png'))
print(im.shape, im.dtype)
v=(im[...,3]/255.0)**(1/0.8)
MW,MH,PW,PH=1280,720,20*16/9,20
x=(np.arange(MW)+.5)/MW-.5; y=.5-(np.arange(MH)+.5)/MH
P1,P2=np.meshgrid(x*2*PW,y*2*PH)
K=6/7*P1**2-18/7*P1*P2+24/7*P2**2
print('overall: dark v<0.2 %.1f%%, red 0.2-0.6 %.1f%%, bright >0.6 %.1f%%'%(100*(v<.2).mean(),100*((v>=.2)&(v<.6)).mean(),100*(v>=.6).mean()))
print('lowest-energy pixel with v>0.5: %.2f J; with v>0.2: %.2f J'%(K[v>.5].min(),K[v>.2].min()))
for lo,hi in [(0,9.8),(9.8,19.6),(19.6,29.4),(29.4,39.2),(39.2,78.4),(78.4,196),(196,500),(500,1e5)]:
    m=(K>=lo)&(K<hi)
    if m.sum()==0: continue
    print('K %6.1f-%7.1f J: %7d px, bright(v>.5) %5.1f%%, red(.2-.6) %5.1f%%, mean v %.2f'%(lo,hi,m.sum(),100*(v[m]>.5).mean(),100*((v[m]>=.2)&(v[m]<.6)).mean(),v[m].mean()))
# along single ellipses: variation of v with direction
ang=np.arctan2(P2,P1)
for k0 in [12,25,35,60,150]:
    m=np.abs(K-k0)<k0*0.01
    a=np.degrees(ang[m]); vv=v[m]; order=np.argsort(a)
    print('ellipse K=%g J: %d px, min v %.2f max v %.2f, share bright %.0f%%'%(k0,m.sum(),vv.min(),vv.max(),100*(vv>.5).mean()))
# far lines: strikes with p1 = k p2 (fold lines)
for k in [0.6697,37.33]:
    print('fold line k=%g'%k)
