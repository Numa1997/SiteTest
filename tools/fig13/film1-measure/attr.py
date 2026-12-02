import numpy as np
for name in ['low','iris','high']:
    z=np.load(name+'.npz'); a=z['a']; d=np.linalg.norm(z['a']-z['b'],axis=1)
    n=len(d); W=240
    env=np.array([d[max(0,i-W):i+1].max() for i in range(n)])
    L=np.log(np.minimum(env,1))
    up=(np.cos(a[:,0])<0)|(np.cos(a[:,1])<0)
    dL=np.diff(L); u=up[1:]
    stop=np.argmax(env>=0.3) if (env>=0.3).any() else n-1
    sl=slice(0,stop)
    print(name,'time above horizontal %.0f%%'%(100*up.mean()),
      ' growth until gap 0.3 (t=%.2f s): total %.2f e-folds, while a rod is above horizontal %.2f, below %.2f'%(stop/2400,dL[sl].sum(),dL[sl][u[sl]].sum(),dL[sl][~u[sl]].sum()))
    # passes above horizontal: durations
    e=np.diff(up.astype(int)); st=np.where(e==1)[0]; en=np.where(e==-1)[0]
    if len(en) and len(st) and en[0]<st[0]: en=en[1:]
    m=min(len(st),len(en)); dur=(en[:m]-st[:m])/2400
    if m: print('   passes above horizontal: %d, mean %.2f s, longest %.2f s'%(m,dur.mean(),dur.max()))
