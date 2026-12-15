import numpy as np
def wr(mu_,lam_):
    A_=(1+3*mu_)/3; B_=mu_*lam_**2/3; C_=mu_*lam_/2
    U1_=(1+2*mu_)/2; U2_=mu_*lam_/2
    M=np.array([[A_,C_],[C_,B_]]); K=np.diag([U1_,U2_])
    w=np.sort(np.linalg.eigvals(np.linalg.solve(M,K)).real); return np.sqrt(w[1]/w[0]), w
mus=np.geomspace(1e-2,1e2,201); lams=np.geomspace(1e-2,1e2,201)
R=np.array([[wr(a,b)[0] for b in lams] for a in mus])
i,j=np.unravel_index(R.argmin(),R.shape); print('global min ratio',R.min(),'at mu,lam',mus[i],lams[j]); print('max',R.max())
print('limits: mu=1e-2,lam=1',wr(1e-2,1)[0],' mu=1e2,lam=1',wr(1e2,1)[0],' mu=1,lam=1e-2',wr(1,1e-2)[0],' mu=1 lam=1e2',wr(1,1e2)[0])
print('ratio<1.3 anywhere?',(R<1.3).any())
for units in (100,300,3000):
    n=units*np.sqrt(1/9.8)/(0.05/120)
    print(units,'units ->',round(n),'steps/kick; 1280x720 map',round(921600*n/5.24e8),'s ; 480x270',round(129600*n/5.24e8),'s ; 17x17 grid of 480x270:',round(289*129600*n/5.24e8/3600,2),'h (no early removal)')
