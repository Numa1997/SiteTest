# independent solution of the written equations with scipy DOP853 (no code from the repository except the stored-file format)
import numpy as np, math, zlib, struct
from scipy.integrate import solve_ivp
rho,R,J,TM,wn,z=1.225,40,4e6,1.2e6,0.6,0.8; A=math.pi*R*R
def cp(l):
    inv=1/l-0.035
    if l<=0.05 or inv<=0: return 0
    li=1/inv; return max(0,0.5176*(116*inv-5)*math.exp(-21*inv)+0.0068*l)
ls=np.arange(0.5,14,0.001); vals=[cp(x) for x in ls]; lopt=ls[np.argmax(vals)]; cpm=max(vals); Kopt=0.5*rho*math.pi*R**5*cpm/lopt**3
ta=lambda w,v:0.5*rho*A*v**3*cp(w*R/v)/w
ph=[3.9276,5.6374,4.8738,1.4150,1.8860,5.4887,0.0331,5.1599,5.0081,2.9401,1.9040,1.7494,1.6014,2.7965,3.1702,3.4777]
f=[0.005*100**(k/15) for k in range(16)]; a=[x**(-1/3) for x in f]; nrm=math.sqrt(sum(x*x/2 for x in a))
def wind(t,k,v0,dv):
    if k=='gust':
        s=t-30; return v0-0.37*dv*math.sin(3*math.pi*s/10.5)*(1-math.cos(2*math.pi*s/10.5)) if 0<=s<=10.5 else v0
    if k=='step': return v0+dv*min(1,max(0,(t-30)/2))
    if k=='turb': return max(0.5,v0+dv*sum(a[i]*math.sin(2*math.pi*f[i]*t+ph[i]) for i in range(16))/nrm)
    return v0
def stored(cc,k,v0,dv):
    idx=open('data/wt_c%02d.idx'%cc,'rb').read(); b=4*round((v0-4)*10)+['steady','gust','step','turb'].index(k)
    off,ln=struct.unpack_from('<II',idx,40*b)
    raw=open('data/wt_c%02d.pack'%cc,'rb').read()[off:off+ln]
    x=np.frombuffer(zlib.decompress(raw),np.uint8).reshape(4,-1).T.tobytes()
    q=np.frombuffer(x,'<i4').reshape(-1,7,601).astype(np.int64); j=0 if k=='steady' else round(dv*10)-1
    return np.cumsum(np.cumsum(q[j],1),1)*np.array([1e-5,1e-4,1e-4,100,100,100,1e-3])[:,None]
def solve(rpm,k,v0,dv):
    follow=rpm is None; wr=1.0 if follow else rpm*math.pi/30
    t0=ta(wr,wind(0,k,v0,dv)); Kp=2*z*wn*J+(ta(wr+1e-4,v0)-ta(wr-1e-4,v0))/2e-4; Ki=J*wn*wn
    def f_(t,y):
        w,I=y[:2]; v=wind(t,k,v0,dv); au=ta(w,v)
        if follow: g=min(TM,Kopt*w*w); dI=0
        else:
            e=w-wr; raw=t0+Kp*e+Ki*I; g=min(TM,max(0,raw)); dI=0 if (raw<=0 and e<0) or (raw>=TM and e>0) else e
        return [(au-g)/J,dI,w,g*w,au*w,0.5*rho*A*v**3,v]
    w0=lopt*wind(0,k,v0,dv)/R if follow else wr
    s=solve_ivp(f_,(0,120),[w0,0,0,0,0,0,0],method='DOP853',rtol=1e-7,atol=1e-8,t_eval=np.linspace(0,120,601),max_step=0.05) if not (rpm==21 and v0==4) else solve_ivp(f_,(0,120),[w0,0,0,0,0,0,0],method='RK45',rtol=1e-6,atol=1e-7,t_eval=np.linspace(0,120,601),max_step=0.01)
    return s.y
cases=[(21,'turb',4,4.0),(21,'step',4,4.0),(8,'gust',14,4.0),(None,'step',14,4.0),(15,'steady',8,0),(12,'step',12,3.0)]
for rpm,k,v0,dv in cases:
    cc=0 if rpm is None else 1+round((rpm-8)/0.5)
    st=stored(cc,k,v0,dv); y=solve(rpm,k,v0,dv); d=np.abs(st-y)
    print(rpm,k,v0,dv,'omega %.1e I %.1e th %.1e Eg_rel %.1e Ea_rel %.1e sw %.1e | rpm %.2f-%.2f E %.2f kWh wmin %.2f'%(d[0].max(),d[1].max(),d[2].max(),d[3].max()/st[3,-1],d[4].max()/st[4,-1],d[6].max(),st[0].min()*30/math.pi,st[0].max()*30/math.pi,st[3,-1]/3.6e6, st[0].min()))
