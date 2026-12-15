# sympy check: joint viscous friction on the Fig. 13 double pendulum (read-only study, CPU, seconds)
import sympy as sp
th1,th2,p1,p2,m1,m2,l1,l2,g,n1,n2,t=sp.symbols('th1 th2 p1 p2 m1 m2 l1 l2 g nu1 nu2 t',positive=True)
A=(m1/3+m2)*l1**2; B=m2*l2**2/3; C=m2*l1*l2/2
D=th1-th2
M=sp.Matrix([[A,C*sp.cos(D)],[C*sp.cos(D),B]])
Dm=sp.Matrix([[n1+n2,-n2],[-n2,n2]])        # Rayleigh matrix: friction torque on rod1: -n1 w1 - n2 (w1-w2); rod2: -n2 (w2-w1)
Minv=M.inv()
div=sp.simplify(-(Dm*Minv).trace())          # d(pdot_i)/d(p_i) summed; Hamiltonian part is divergence free
print("flow divergence = -tr(D M^-1) =",div)
# check positivity
import numpy as np
d=sp.Symbol('d')
f=sp.lambdify(d,div.subs({m1:1,m2:1,l1:1,l2:1,n1:1,n2:1}).subs(th1-th2,d).subs(th1,d+th2),'numpy')
x=np.linspace(0,np.pi,7); print("div(Delta) at nu=1,m=l=1:",np.round(f(x),4))
# dimensionless damping eta = nu/sqrt(B U2)
U2=m2*l2*g/2
eta=sp.simplify(n2/sp.sqrt(B*U2))
print("eta = nu2/sqrt(B U2) =",eta, " numeric (m=l=1,g=9.8) per unit nu2:",float(eta.subs({m2:1,l2:1,g:9.8,n2:1})))
# energy law dE/dt = -v^T D v  (<=0) : D is PSD
print("D eigenvalues (nu1=nu2=1):",Dm.subs({n1:1,n2:1}).eigenvals())
