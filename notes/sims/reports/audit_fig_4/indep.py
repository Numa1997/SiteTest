# Independent check: written from the physics, imports nothing from the model; 80-bit long double.
import numpy as np, json, struct
L=np.longdouble; pi=np.arccos(L(-1))
def read(n):
    b=open('data/'+n,'rb').read(); h=struct.unpack('<I',b[4:8])[0]; hd=json.loads(b[8:8+h]); off=8+h; out={}
    for a in hd['arrays']:
        c=int(np.prod(a['shape'])); out[a['name']]=np.frombuffer(b,'<f8',c,off).reshape(a['shape']); off+=8*c
    assert off==len(b); return out
X=[]
for N in range(10,41): X+= [L(i)*640/(N-1) for i in range(N)]
X+=[L(x) for x in range(0,640,3)]+[L(640)]+[L(i)*10 for i in range(65)]
X=np.array(X,L); C=read('common.bin')
worst={}
def up(k,v): worst[k]=max(worst.get(k,0),float(v))
up('X',np.abs(C['X']-X).max())
wt=np.arange(3600,dtype=L)*2*pi/3600
up('phase',max(np.abs(C['sin_phase']-np.sin(wt)).max(),np.abs(C['cos_phase']-np.cos(wt)).max()))
f=np.arange(2,41,dtype=L)/20
up('omega',np.abs(C['omega']-2*pi*f).max()); up('T',np.abs(C['T']-1/f).max())
j=0; A=np.arange(5,41,dtype=L)
for fi in range(30):
    t=read('kx_%d.bin'%(100+10*fi))
    for r in range(t['k'].size):
        lam=L(1000+j)/10; k=2*pi/lam; j+=1
        up('k',abs(t['k'][r]-k)); up('cap',abs(t['cap'][r]-L(4)/5*lam/(2*pi))); up('Loverlam',abs(t['L_over_lambda'][r]-640/lam))
        up('sin',np.abs(t['sin_kx'][r]-np.sin(k*X)).max()); up('cos',np.abs(t['cos_kx'][r]-np.cos(k*X)).max())
        up('slope',np.abs(t['slope_deg'][r]-np.arctan2(A*k,1)*180/pi).max())
print('wavelengths',j,worst)
# mass conservation by counting: many particles x = X + A_L sin(kX - wt) binned; compare 1/(1+A_L k cos)
for lam,A_,w in [(220,40,1.3),(100,5,4.0),(400,40,0.2),(163,26,2.5)]:
    k=2*np.pi/lam; AL=min(A_,0.8*lam/(2*np.pi)); Xs=np.arange(-200,840,2e-5); x=Xs+AL*np.sin(k*Xs-w)
    h,e=np.histogram(x,bins=np.arange(0,640.5,0.5)); rho=h*2e-5/0.5
    mid=(e[1:]+e[:-1])/2; X0=np.interp(mid,x,Xs); model=1/(1+AL*k*np.cos(k*X0-w))
    crest=(((np.pi/2+w)/k)%lam); comp=(((np.pi+w)/k)%lam)
    g=np.arange(0,lam,1e-3)
    print('lam',lam,'density max rel err %.1e'%np.max(np.abs(rho/model-1)),'crest err %.1e'%abs(g[np.argmax(np.sin(k*g-w))]-crest),
      'compression err %.1e'%abs(g[np.argmax(1/(1+AL*k*np.cos(k*g-w)))]-comp))
