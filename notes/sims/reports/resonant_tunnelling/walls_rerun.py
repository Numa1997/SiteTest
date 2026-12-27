# Independent 1D recomputation of stored wall runs (my own split-step, fine grid) compared with the stored frames.
import zipfile,json,struct,zlib,numpy as np,sys,time
exec(open(sys.argv[1]).read().split("res=[]")[0])   # structure() and d from tm_indep.py
z=zipfile.ZipFile(sys.argv[2]); R={r['file']:r for r in d['runs']}
def V_cell(s,x,dx):
    fs,_=structure(dict(s,bias=0)); xl,xr=fs[0],fs[-1]
    N,P,D,V0=s['N'],s['P'],s['D'],s['V0']; V=np.zeros_like(x)
    for a,c in zip(fs[:-1],fs[1:]):
        # barrier segments are those of length D
        if abs((c-a)-D)<1e-9: V+=V0*np.clip(np.minimum(x+dx/2,c)-np.maximum(x-dx/2,a),0,None)/dx
    if s['bias']: V=V-s['bias']*np.clip((x-xl)/(xr-xl),0,1)
    return V,xl
for f in sys.argv[3:]:
    r=R[f]; s=r['spec']; b=z.read((r.get('runs_base') or d['runs_base'])+f); H=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+H]); raw=zlib.decompress(b[8+H:])
    n,nxs,nr,nx=h['n'],h['nxs'],h['nr'],h['prof_nx']; a=n*nxs*nr
    amp=np.frombuffer(raw,np.uint8,a,0).reshape(n,nxs,nr); ph=np.frombuffer(raw,np.uint8,a,a).reshape(n,nxs,nr); prof=np.frombuffer(raw,np.float32,n*nx,2*a).reshape(n,nx)
    t0=time.time(); dx=1/32; T=h['t_end']; vmax=np.sqrt(2*s['E'])+4/s['sx']
    L=max(400.0,0.75*vmax*T+100); M=int(2**np.ceil(np.log2(2*L/dx))); x=(np.arange(M)-M//2)*dx; k=2*np.pi*np.fft.fftfreq(M,dx)
    V,xl=V_cell(s,x,dx); x0=xl-max(14.0,4*s['sx']); sx=s['sx']; k0=np.sqrt(2*s['E'])
    psi=(2*np.pi*sx*sx)**-.25*np.exp(-(x-x0)**2/(4*sx*sx)+1j*k0*(x-x0))
    psi*=np.exp(1j*k0*x0)          # same phase convention: e^{i k0 x}
    xo=h['x_first']+np.arange(nxs)*0.5; io=np.round((xo-x[0])/dx).astype(int)
    xp=h['prof_x_first']+np.arange(nx)*0.5; ip=np.round((xp-x[0])/dx).astype(int)
    y=np.arange(nr)*0.5
    ep=0; ef=0; dt0=0.01; fdt=h['frame_dt']; nsub=int(np.ceil(fdt/dt0)); dt=fdt/nsub
    ev=np.exp(-0.5j*V*dt); ek=np.exp(-0.5j*k*k*dt)
    for fr in range(n):
        if fr:
            for _ in range(nsub): psi=ev*np.fft.ifft(ek*np.fft.fft(ev*psi))
        if fr%20 and fr!=n-1: continue
        tt=fr*fdt
        ep=max(ep,float(np.abs(np.abs(psi[ip])**2-prof[fr]).max()))
        al=1+1j*tt/(2*s['sp']**2); hy=(2*np.pi*s['sp']**2)**-.25*al**-.5*np.exp(-y**2/(4*s['sp']**2*al))
        mine=psi[io][:,None]*(hy*hy[0])[None,:]
        pk=h['peaks'][fr]*h['peak0']; st=amp[fr]/255*pk*np.exp(1j*(ph[fr]/255*2*np.pi-np.pi))
        ef=max(ef,float(np.abs(mine-st).max()/(max(h['peaks'])*h['peak0'])))
    print(f"{f} [{r['status']}]: profile max diff {ep:.2e} (profile peak {prof.max():.3f}); plane psi max diff {ef:.4f} of the run's peak; dt={dt:.4f} {time.time()-t0:.0f} s",flush=True)
