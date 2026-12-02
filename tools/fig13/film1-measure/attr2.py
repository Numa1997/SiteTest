import numpy as np
for name in ['low','iris','high']:
    z=np.load(name+'.npz'); a=z['a']; d=np.linalg.norm(z['a']-z['b'],axis=1); n=len(d)
    env=np.array([d[max(0,i-240):i+1].max() for i in range(n)]); L=np.log(np.minimum(env,1)); dL=np.diff(L)
    stop=np.argmax(env>=0.3) if (env>=0.3).any() else n-1
    for r in (0,1):
        near=np.cos(a[:,r])<-0.7          # within 45.6 deg of upright
        e=np.diff(near.astype(int)); st=list(np.where(e==1)[0]); en=list(np.where(e==-1)[0])
        if near[0]: st=[0]+st
        if near[-1]: en=en+[n-1]
        dur=np.array([(b-s)/2400 for s,b in zip(st,en)])
        g=dL[:stop][near[1:stop+1]].sum()
        print(name,'rod',r+1,'visits near top: %d'%len(dur), 'durations', np.round(dur,2), ' growth during them (until gap 0.3): %.2f e-folds of %.2f'%(g,dL[:stop].sum()))
