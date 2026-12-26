"""Fig. 10: the page's rotor model (RK4, h = 10 ms), vectorised in numpy. Blending error between stored neighbours and sizes."""
import numpy as np, zlib
RHO,R,J,TMAX,WN,ZC = 1.225,40.0,4.0e6,1.2e6,0.6,0.8; AREA=np.pi*R*R; H,TEND = 0.01,120.0
PH=np.array([3.9276,5.6374,4.8738,1.4150,1.8860,5.4887,0.0331,5.1599,5.0081,2.9401,1.9040,1.7494,1.6014,2.7965,3.1702,3.4777])
TF=0.005*100**(np.arange(16)/15); TA=TF**(-1/3); TN=np.sqrt((TA*TA/2).sum())
def cp(l):
    with np.errstate(divide='ignore',invalid='ignore',over='ignore'):
        inv=1/l-0.035; v=0.5176*(116*inv-5)*np.exp(-21*inv)+0.0068*l
    return np.where((l<=0.05)|(inv<=0),0.0,np.maximum(0,v))
ls=np.arange(0.5,14,0.001); c_=cp(ls); LOPT=ls[c_.argmax()]; KOPT=0.5*RHO*np.pi*R**5*c_.max()/LOPT**3
def tau_a(w,v): return np.where(w>1e-6, 0.5*RHO*AREA*v**3*cp(w*R/v)/np.maximum(w,1e-6), 0.0)
def shape(prof,t):
    if prof=='gust':
        s=t-30; return -0.37*np.sin(3*np.pi*s/10.5)*(1-np.cos(2*np.pi*s/10.5)) if 0<=s<=10.5 else 0.0
    if prof=='step': return min(1,max(0,(t-30)/2))
    if prof=='turb': return float((TA*np.sin(2*np.pi*TF*t+PH)).sum()/TN)
    return 0.0
def run(prof,v0,dv,rpm,every=2):
    """rpm = nan: follow the wind. Returns arrays (samples, runs): omega, I, theta, E_gen"""
    v0,dv,rpm=np.broadcast_arrays(np.asarray(v0,float),np.asarray(dv,float),np.asarray(rpm,float))
    opt=np.isnan(rpm); wref=np.where(opt,1.0,rpm*2*np.pi/60)
    def wind(t):
        v=v0+dv*shape(prof,t); return np.maximum(0.5,v) if prof=='turb' else v
    tau0=tau_a(wref,wind(0)); d=(tau_a(wref+1e-4,v0)-tau_a(wref-1e-4,v0))/2e-4; Kp=2*ZC*WN*J+d; Ki=J*WN*WN
    def rates(v,w,I):
        e=w-wref; raw=tau0+Kp*e+Ki*I
        g=np.where(opt, np.minimum(TMAX,KOPT*w*w), np.minimum(TMAX,np.maximum(0,raw)))
        dI=np.where(opt|((raw<=0)&(e<0))|((raw>=TMAX)&(e>0)),0.0,e)
        return (tau_a(w,v)-g)/J, dI, g*w
    w=np.where(opt,LOPT*wind(0)/R,wref); I=np.zeros_like(w); th=np.zeros_like(w); Eg=np.zeros_like(w)
    n=int(round(TEND/H)); out=np.empty((4,n//every+1,w.size))
    va=wind(0.0)
    for s in range(n+1):
        if s%every==0: out[:,s//every]=(w,I,th,Eg)
        if s==n: break
        t=s*H; vm=wind(t+H/2); vb=wind(t+H)
        a=rates(va,w,I); b=rates(vm,w+H/2*a[0],I+H/2*a[1]); c=rates(vm,w+H/2*b[0],I+H/2*b[1]); e=rates(vb,w+H*c[0],I+H*c[1])
        th=th+H/6*(w+2*(w+H/2*a[0])+2*(w+H/2*b[0])+(w+H*c[0]))
        w=w+H/6*(a[0]+2*b[0]+2*c[0]+e[0]); I=I+H/6*(a[1]+2*b[1]+2*c[1]+e[1]); Eg=Eg+H/6*(a[2]+2*b[2]+2*c[2]+e[2]); va=vb
    return out
RPM=60/(2*np.pi)
rng=np.random.default_rng(2)
def blend_error(prof, step_v, step_d, step_r, n=300, follow=False):
    """random half-grid points (the worst place) against the linear blend of the stored neighbours, in rpm and kW"""
    v=4+step_v*(rng.integers(0,int(round(10/step_v)),n)+0.5); d=step_d*(rng.integers(0,int(round(4/step_d)),n)+0.5)
    r=np.full(n,np.nan) if follow else 8+step_r*(rng.integers(0,int(round(13/step_r)),n)+0.5)
    def speed_power(o, rr, vv):
        w,I=o[0],o[1]
        return w*RPM, o
    truth=run(prof,v,d,r); axes=[(0,step_v),(1,step_d)]+([] if follow else [(2,step_r)])
    blend=0
    for m in range(2**len(axes)):
        p=[v.copy(),d.copy(),r.copy()]
        for k,(i,s) in enumerate(axes): p[i]=p[i]+(s/2 if m>>k&1 else -s/2)
        blend=blend+run(prof,*p)/2**len(axes)
    eh=np.abs(blend[0]-truth[0]).max(0)*RPM
    return np.quantile(eh,[.5,.99,1.0])

# 1. blending between stored neighbours

for steps in [(0.5,0.5,1.0),(0.2,0.2,0.5),(1.0,1.0,1.0)]:
    for prof in ['turb','step','gust']:
        for fol in [False,True]:
            q=blend_error(prof,*steps,follow=fol)
            print('steps v0 %.1f dv %.1f rpm %.1f %-5s %s: speed error median %.4f  99%% %.4f  max %.4f rpm' % (*steps,prof,'follow' if fol else 'hold  ',*q),flush=True)

# 2. where blending fails; 3. what fewer stored frames cost; 4. compressed bytes
for prof in ['turb','step','gust']:
    n=1500; sv,sd,sr=0.2,0.2,0.5
    v=4+sv*(rng.integers(0,50,n)+0.5); d=sd*(rng.integers(0,20,n)+0.5); r=8+sr*(rng.integers(0,26,n)+0.5)
    truth=run(prof,v,d,r); blend=0
    for m in range(8):
        blend=blend+run(prof,v+(sv/2 if m&1 else -sv/2), d+(sd/2 if m&2 else -sd/2), r+(sr/2 if m&4 else -sr/2))/8
    e=np.abs(blend[0]-truth[0]).max(0)*RPM
    lam=r/RPM*R/v
    print(prof,'share over 0.1 rpm %.3f, over 1 rpm %.3f'%((e>0.1).mean(),(e>1).mean()), flush=True)
    for lo,hi in [(0,3),(3,4),(4,5),(5,6),(6,8),(8,12),(12,30)]:
        m=(lam>=lo)&(lam<hi)
        if m.sum(): print('   target tip-speed ratio %d..%d: %d runs, share over 0.1 rpm %.3f, max %.3f rpm'%(lo,hi,m.sum(),(e[m]>0.1).mean(),e[m].max()))
# fewer frames: 4-point cubic between stored times
def cubic_err(o, k):
    y=o[:,::k]; nf=o.shape[1]; n=y.shape[1]
    i=np.clip(np.arange(nf)//k-1,0,n-4); t=np.arange(nf)/k-i
    w=[-(t-1)*(t-2)*(t-3)/6, t*(t-2)*(t-3)/2, -t*(t-1)*(t-3)/2, t*(t-1)*(t-2)/6]
    return np.abs(sum(w[m][None,:,None]*y[:,i+m] for m in range(4))-o)
n=600; v=4+rng.integers(0,101,n)*0.1; d=rng.integers(0,41,n)*0.1; r=8+rng.integers(0,27,n)*0.5; r[::5]=np.nan
for prof in ['turb','step','gust']:
    o=run(prof,v,d,r)
    for k,hz in [(10,5),(25,2),(50,1)]:
        e=cubic_err(o,k)
        print('%s %d Hz: speed max %.4f rpm (99%% %.4f), angle of rotor max %.2f deg'%(prof,hz,e[0].max()*RPM,np.quantile(e[0].max(0),.99)*RPM,np.degrees(e[2].max())), flush=True)
# compressed size per run at 2 Hz and 5 Hz, columns omega, I, E_gen (int16, delta, zlib)
o=run('turb',v,d,r)
for k,hz in [(1,50),(10,5),(25,2)]:
    tot=0
    for j in range(200):
        for c in (0,1,3):
            y=o[c,::k,j]; q=np.round(y/max(1e-12,np.abs(y).max())*32767).astype(np.int16)
            tot+=len(zlib.compress(np.diff(q,prepend=np.int16(0)).tobytes(),6))
    print('%d Hz: compressed %.0f bytes a run of %d raw'%(hz,tot/200,o[:,::k,0].shape[1]*6))
