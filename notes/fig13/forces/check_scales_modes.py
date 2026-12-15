import sympy as sp, numpy as np
m1,m2,l1,l2,g,mu,lam=sp.symbols('m1 m2 l1 l2 g mu lam',positive=True)
th1,th2,p1,p2=sp.symbols('th1 th2 p1 p2',real=True)
A=m1*l1**2/3+m2*l1**2; B=m2*l2**2/3; C=m2*l1*l2/2
U1=g*l1*(m1/2+m2); U2=g*m2*l2/2
sub={m2:mu*m1,l2:lam*l1}
# 1. equal rods m=l=1
print('A,B,C,U1,U2 (m=l=1,g=9.8):',[sp.nsimplify(x.subs({m1:1,m2:1,l1:1,l2:1,g:sp.Rational(98,10)})) for x in (A,B,C,U1,U2)])
# 2. dimensionless ratios
for name,expr in [('A/B',A/B),('C/B',C/B),('U1/U2',U1/U2)]:
    print(name,'=',sp.simplify(expr.subs(sub)))
# 3. g=0 integral
d=th1-th2; c=sp.cos(d); det=A*B-C**2*c**2
H0=(B*p1**2+A*p2**2-2*C*c*p1*p2)/(2*det)
pb=lambda f,h: sp.diff(f,th1)*sp.diff(h,p1)-sp.diff(f,p1)*sp.diff(h,th1)+sp.diff(f,th2)*sp.diff(h,p2)-sp.diff(f,p2)*sp.diff(h,th2)
print('{H(g=0), p1+p2} =',sp.simplify(pb(p1+p2,H0)))
H=H0-U1*sp.cos(th1)-U2*sp.cos(th2)
print('{H, p1+p2} =',sp.simplify(pb(p1+p2,H)),' (= -(U1 sin th1 + U2 sin th2)? check)', sp.simplify(pb(p1+p2,H)+U1*sp.sin(th1)+U2*sp.sin(th2)))
# 4. normal modes
w2=sp.symbols('w2')
M0=sp.Matrix([[A,C],[C,B]]); K=sp.diag(U1,U2)
eq=sp.expand((K-w2*M0).det())
sols=sp.solve(eq.subs({m1:1,m2:1,l1:1,l2:1,g:1}),w2)
print('equal uniform rods w^2 l/g:',[sp.simplify(s) for s in sols],[float(s) for s in sols])
print('Acheson (3±6/sqrt7)^(1/2)? w^2=',[float(x) for x in (3+6/np.sqrt(7), 3-6/np.sqrt(7))],'/? factor')
# numeric: w2 = (3±6/√7)/ (something)
# 5. threshold energies (rel. to minimum): 2U2, 2U1, 2U1+2U2 ; swap when U1=U2
print('U1=U2 =>',sp.solve(sp.Eq((U1/U2).subs(sub),1),lam))
# 6. exchange symmetry A=B & U1=U2 ?
s=sp.solve([sp.Eq((A/B).subs(sub),1),sp.Eq((U1/U2).subs(sub),1)],[mu,lam],dict=True)
print('A=B and U1=U2 positive solutions:',[x for x in s if all(v.is_positive for v in x.values())], s)
# 7. frequency ratio map on (mu,lam) grid
def wr(mu_,lam_):
    A_=(1+3*mu_)/3; B_=mu_*lam_**2/3; C_=mu_*lam_/2  # l1=m1=1
    U1_=(1+2*mu_)/2; U2_=mu_*lam_/2
    M=np.array([[A_,C_],[C_,B_]]); Kk=np.diag([U1_,U2_])
    w=np.sort(np.linalg.eigvals(np.linalg.solve(M,Kk)).real)
    return np.sqrt(w[1]/w[0])
print('ratio w+/w- at mu=lam=1:',wr(1,1),' 1+sqrt2=',1+2**.5)
mus=np.geomspace(.25,4,17)
print('ratio table rows mu, cols lam (1/4..4, 17 pts each; showing every 4th):')
lams=np.geomspace(.25,4,17)
R=np.array([[wr(a,b) for b in lams] for a in mus])
print(np.round(R[::4,::4],3)); print('min,max',R.min(),R.max())
# contours where ratio = 3 (strongest 1:3 resonance) and 2
for target in (2,3):
    cnt=0; pts=[]
    for a in mus[::2]:
        # find lam in [1/4,4] where ratio crosses target
        ls=np.geomspace(.25,4,400); r=np.array([wr(a,x) for x in ls])
        idx=np.where(np.diff(np.sign(r-target))!=0)[0]
        pts.append((round(a,3),[round(ls[i],3) for i in idx]))
    print('ratio=',target,'crossings (mu: lam):',pts)
# 8. kick-energy thresholds in kick units for the repo's page: K thresholds /U2
print('threshold ratios 2U2:2U1:2(U1+U2) for mu=lam=1:',2*U2.subs({m1:1,m2:1,l1:1,l2:1,g:1}),2*U1.subs({m1:1,m2:1,l1:1,l2:1,g:1}))
