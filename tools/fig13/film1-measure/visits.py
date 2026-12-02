import numpy as np
z=np.load('iris.npz'); a=z['a']; d=np.linalg.norm(z['a']-z['b'],axis=1); n=len(d)
env=np.array([d[max(0,i-240):i+1].max() for i in range(n)])
near=np.cos(a[:,1])<-0.7; e=np.diff(near.astype(int)); st=np.where(e==1)[0]; en=np.where(e==-1)[0]
for s,b in list(zip(st,en))[:4]:
    print('lower rod near top %.2f-%.2f s (%.2f s): gap %.2g -> %.2g, x%.1f'%(s/2400,b/2400,(b-s)/2400,env[s],env[b],env[b]/env[s]))
print('gap at 0.25, 1.1, 2.14 s:',env[600],env[2640],env[int(2.14*2400)])
z=np.load('high.npz'); a=z['a'];
w=np.gradient(np.unwrap(a[:,0]))*2400; print('high: upper rod speed at top mean %.1f rad/s'%np.abs(w[np.cos(a[:,0])<-0.7]).mean(), 'turns in 6.67 s: %.1f'%((np.unwrap(a[:,0])[-1]-a[0,0])/(2*np.pi)))
