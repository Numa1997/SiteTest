# Independent recomputation of disc and shell runs for this audit: Strang split, x kinetic by FFT, radial kinetic by
# Crank-Nicolson finite volumes (not the Hankel transform the stored runs use), my own potential and absorbers.
import zipfile,json,struct,zlib,numpy as np,sys,time
from scipy.linalg import solve_banded
from scipy import fft
d=json.load(open('public/data/resonant-tunnelling/2026-11-18/kaggle/index.json')); R={r['file']:r for r in d['runs']}
z=zipfile.ZipFile(sys.argv[1])
for f in sys.argv[2:]:
    r=R[f]; s=r['spec']; b=z.read((r.get('runs_base') or d['runs_base'])+f); H=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+H]); raw=zlib.decompress(b[8+H:])
    n,nxs,nr,nx=h['n'],h['nxs'],h['nr'],h['prof_nx']; a=n*nxs*nr
    amp=np.frombuffer(raw,np.uint8,a,0).reshape(n,nxs,nr); ph=np.frombuffer(raw,np.uint8,a,a).reshape(n,nxs,nr); prof=np.frombuffer(raw,np.float32,n*nx,2*a).reshape(n,nx)
    C=np.array(h['curves']); names=h['curve_names']
    t0=time.time(); dx=0.125; Nx=1536; x=(np.arange(Nx)-Nx//2)*dx; hr=0.1; Nr=700; rho=(np.arange(Nr)+0.5)*hr
    N,P,D,V0=s['N'],s['P'],s['D'],s['V0']; sub=(np.arange(6)+.5)/6-.5
    if s['shape']=='coin':
        xl,xr=h['extent']; fx=sum(np.clip(np.minimum(x+dx/2,c+D/2)-np.maximum(x-dx/2,c-D/2),0,None) for c in h['centres'])/dx
        lo,hi=rho-hr/2,rho+hr/2; fr_=np.clip((np.minimum(hi,s['R'])**2-lo**2)/(hi**2-lo**2),0,1); V=V0*np.outer(fx,fr_)
    else:
        xl,xr=h['extent']; V=np.zeros((Nx,Nr))
        for du in sub:
            for dv in sub:
                rr=np.sqrt((x[:,None]+du*dx)**2+(rho[None,:]+dv*hr)**2); ins=np.zeros(rr.shape,bool)
                for k in range(N): ins|=np.abs(rr-(s['R']+k*P))<D/2
                V+=ins*(1+dv*hr/rho[None,:])
        V*=V0/36
    if s['bias']: V=V-s['bias']*np.clip((x-xl)/(xr-xl),0,1)[:,None]
    sx=s['sx']; x0=xl-max(14.0,4*sx); k0=np.sqrt(2*s['E']); sp=s['sp']
    psi=((2*np.pi*sx*sx)**-.25*np.exp(-(x-x0)**2/(4*sx*sx)+1j*k0*x))[:,None]*((2*np.pi*sp*sp)**-.5*np.exp(-rho**2/(4*sp*sp)))[None,:]
    w=2*np.pi*rho*hr*dx; psi/=np.sqrt((np.abs(psi)**2*w).sum())
    def border(u,u0,u1):   # sin^(1/8) from 1 at u0 to 0 at u1
        q=np.clip((u1-u)/(u1-u0),0,1); return np.sin(0.5*np.pi*q)**0.125
    mx=np.where(x>0,border(x,76.8,96),border(-x,76.8,96)); mask=np.outer(mx,border(rho,54,70))
    nfr=int(np.ceil(h['frame_dt']/0.01-1e-9)); dt=h['frame_dt']/nfr
    ev=np.exp(-0.5j*V*dt); ek=np.exp(-0.5j*(2*np.pi*np.fft.fftfreq(Nx,dx))**2*dt)[:,None]
    # radial operator K u = -(1/2)(1/rho) d/drho(rho du/drho), no flux at the axis
    face=np.arange(Nr+1)*hr; lower=-0.5*face[:-1]/(rho*hr*hr); upper=-0.5*face[1:]/(rho*hr*hr); diag=-(lower+upper); lower[0]=0
    ab=np.zeros((3,Nr),complex); ab[0,1:]=0.5j*dt*upper[:-1]; ab[1]=1+0.5j*dt*diag; ab[2,:-1]=0.5j*dt*lower[1:]
    def rad(p):
        g=diag[None,:]*p; g[:,:-1]+=upper[None,:-1]*p[:,1:]; g[:,1:]+=lower[None,1:]*p[:,:-1]
        return solve_banded((1,1),ab,(p-0.5j*dt*g).T,overwrite_b=True,check_finite=False).T
    xo=h['x_first']+np.arange(nxs)*0.5; io=np.round((xo-x[0])/dx).astype(int)
    xp=h['prof_x_first']+np.arange(nx)*0.5
    # profile cell [xp-.25, xp+.25] as fine-grid sum with half weights at the two ends
    ip=np.round((xp-x[0])/dx).astype(int); W=np.clip(np.minimum(x[None,:]+dx/2,xp[:,None]+.25)-np.maximum(x[None,:]-dx/2,xp[:,None]-.25),0,None)
    y=np.arange(nr)*0.5; ext=np.r_[-rho[:3][::-1],rho]
    ep=ef=0; pk0=h['peak0']; aL=aR=aM=0.0; side=(x<xl),(x>xr)
    for fr in range(n):
        if fr:
            for _ in range(nfr):
                psi=ev*psi
                psi=fft.ifft(ek*fft.fft(psi,axis=0,workers=1),axis=0,workers=1)
                psi=rad(psi); psi=ev*psi
                q0=(np.abs(psi)**2); psi*=mask; lost=((q0-np.abs(psi)**2)*w[None,:]).sum(1); aL+=lost[side[0]].sum(); aR+=lost[side[1]].sum(); aM+=lost[~(side[0]|side[1])].sum()
        if fr%20 and fr!=n-1: continue
        line=(np.abs(psi)**2*(2*np.pi*rho*hr)).sum(1); pr=line[ip]
        ep=max(ep,float(np.abs(pr-prof[fr]).max()))
        sl=psi[io]; full=np.concatenate([sl[:,:3][:,::-1],sl],1)
        mine=np.array([np.interp(y,ext,q.real)+1j*np.interp(y,ext,q.imag) for q in full])
        st=amp[fr]/255*h['peaks'][fr]*pk0*np.exp(1j*(ph[fr]/255*2*np.pi-np.pi))
        ef=max(ef,float(np.abs(mine-st).max()/(max(h['peaks'])*pk0)))
    q=np.abs(psi)**2*w[None,:]; tot=q.sum(1); box=np.abs(x)<=48
    T=float(tot[x>xr].sum()+aR+0.5*(tot[(x>=xl)&(x<=xr)].sum()+aM))
    extra=f"norm in box {tot[box].sum():.4f} vs stored {C[-1,names.index('norm')]:.4f}"
    if s['shape']=='coin': extra+=f"; T {T:.4f} vs T_ref {r['T_ref']:.4f}"
    else:
        rr=np.sqrt(x[:,None]**2+rho[None,:]**2); Rin=s['R']-D/2; Ro=s['R']+(N-1)*P+D/2
        extra+=f"; core {q[(rr<Rin)].sum():.4f} vs {C[-1,names.index('core')]:.4f}, outside {q[(rr>Ro)&box[:,None]].sum():.4f} vs {C[-1,names.index('out')]:.4f}; T {float((q[rr>Ro].sum()+aR+aL+aM) if False else 0):.0f}"
    print(f"{f} [{r['status']}]: profile max diff {ep:.2e} (peak {prof.max():.3f}); plane max diff {ef:.4f} of peak; {extra}; {time.time()-t0:.0f} s",flush=True)
