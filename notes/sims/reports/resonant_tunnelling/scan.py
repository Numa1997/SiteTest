import zipfile,json,struct,zlib,hashlib,sys,os,collections,math
import numpy as np
from multiprocessing import Pool
ZIP=sys.argv[1]; F='public/data/resonant-tunnelling/'
sys.path.insert(0,'tools/kaggle/resonant-tunnelling')
d=json.load(open(F+'2026-11-18/kaggle/index.json')); old={r['file']:r for r in json.load(open(F+'2026-11-14/kaggle/index.json'))['runs']}
z=None
def one(r):
    global z
    if z is None: z=zipfile.ZipFile(ZIP)
    bad=[]; m={}
    b=z.read((r.get('runs_base') or d['runs_base'])+r['file'])
    if len(b)!=r['bytes']: bad.append('bytes')
    if hashlib.sha256(b).hexdigest()!=r['sha256']: bad.append('sha')
    H=struct.unpack('<I',b[4:8])[0]; h=json.loads(b[8:8+H]); raw=zlib.decompress(b[8+H:])
    n,nxs,nr,nx=h['n'],h['nxs'],h['nr'],h['prof_nx']; a=n*nxs*nr
    if len(raw)!=2*a+4*n*nx*(2 if h.get('has_1d') else 1): bad.append('payload length')
    for k,v in r['spec'].items():
        if h['spec'].get(k)!=v: bad.append('spec '+k)
    if abs(h['E']-r['spec']['E'])>1e-9: bad.append('E')
    amp=np.frombuffer(raw,np.uint8,a,0).reshape(n,nxs,nr)
    prof=np.frombuffer(raw,np.float32,n*nx,2*a).reshape(n,nx).astype(float)
    p1=np.frombuffer(raw,np.float32,n*nx,2*a+4*n*nx).reshape(n,nx) if h.get('has_1d') else None
    c=np.array(h['curves']); C={k:c[:,i] for i,k in enumerate(h['curve_names'])}
    if len(c)!=n or len(h['peaks'])!=n: bad.append('n')
    if not (np.isfinite(c).all() and np.isfinite(prof).all()): bad.append('nonfinite')
    if abs(C['t'][1]-C['t'][0]-h['frame_dt'])>1e-3 or abs(C['t'][-1]-(n-1)*h['frame_dt'])>1e-2: m['tdt']=float(C['t'][-1]-(n-1)*h['frame_dt']); bad.append('frame_dt vs t')
    pk=np.array(h['peaks']); mx=amp.reshape(n,-1).max(1)
    m['amp_maxmin']=int(mx.min()); m['peak_rise']=float(pk.max()/pk[0])
    m['norm0']=float(C['norm'][0]); m['norm_max']=float(C['norm'].max()); m['norm_up']=float(max(0,np.diff(C['norm']).max()))
    I=prof.sum(1)*h['step']; m['prof_norm']=float(np.abs(I-C['norm']).max())
    parts=[k for k in C if k not in('t','norm')]
    tot=sum(C[k] for k in parts); m['parts_over']=float((tot-C['norm']).max()); m['neg']=float(min(C[k].min() for k in parts+['norm']))
    s=r['spec']
    x=h['prof_x_first']+np.arange(nx)*h['step']
    if s['shape']!='shell':
        xl,xr=h['extent']
        L=prof[:,x<xl].sum(1)*h['step']; R=prof[:,x>xr].sum(1)*h['step']
        m['left_prof']=float(np.abs(L-C['left']).max()); m['right_prof']=float(np.abs(R-C['right']).max())
        inner=(nx//2-max(4,nx//10))*h['step']; Bx=prof[:,np.abs(x)>inner].sum(1)*h['step']; ok=Bx<1e-3*C['norm']
        f=int(np.argmin(ok))-1 if not ok.all() else len(ok)-1
        T=(C['right'][f]+0.5*(C['well'][f] if 'well' in C else 0))/C['norm'][f]
        if r.get('T_far'):
            m['Tfar_d']=float(abs(T-r['T_far']['value'])); m['Tfar_f']=int(f-r['T_far']['frame'])
        else: bad.append('no T_far')
    # walls: the stored plane's y=0 row must have the shape of the profile |chi|^2
    if s['shape']=='flat':
        i0=int(round((h['x_first']-h['prof_x_first'])/h['step'])); worst=0
        for f in range(0,n,20):
            u=(amp[f,:,0]/255.0*pk[f])**2; v=prof[f,i0:i0+nxs]
            if v.max()>0: worst=max(worst,float(np.abs(u/u.max()-v/v.max()).max()))
        m['plane_vs_prof']=worst
        if p1 is not None: m['twin_d']=float(np.abs(prof-p1).max()/prof.max())
    if r.get('status') in('rebuilt','recomputed'):
        if abs(h['T_ref']-r['T_ref'])>1e-6: bad.append('T_ref header')
        if h['parent']['sha256']!=old[r['file']]['sha256']: bad.append('parent sha')
    if r.get('status')=='kept':
        if r['sha256']!=old[r['file']]['sha256']: bad.append('kept sha differs from 11-14')
        if r.get('T_far') and abs(r['T_far']['value']-r['T_ref'])>max(.005,.01*abs(r['T_ref']))+2e-6: bad.append('gate')
    return dict(file=r['file'],shape=s['shape'],status=r.get('status'),bad=bad,m=m)
if __name__=='__main__':
    out=[]
    with Pool(4) as p:
        for i,o in enumerate(p.imap(one,d['runs'],chunksize=8)):
            out.append(o)
    json.dump(out,open(os.path.dirname(ZIP)+'/scan.json','w'))
    print('runs',len(out),'bad',collections.Counter(x for o in out for x in o['bad']))
    G=collections.defaultdict(list)
    for o in out: G[(o['shape'],o['status'])].append(o)
    for g,v in sorted(G.items()):
        print(g,len(v))
        keys=sorted({k for o in v for k in o['m']})
        for k in keys:
            a=np.array([o['m'][k] for o in v if k in o['m']],float); j=max((o for o in v if k in o['m']),key=lambda o:abs(o['m'][k]))
            print(f'   {k:14s} min {a.min():.6g} med {np.median(a):.3g} max {a.max():.6g}  [{j["file"]}]')
