// Fig. 11: recompute the numbers the lecture note quotes, with the page's own functions (node notes/fig11/voice_check.cjs)
const fs = require('fs'), src = fs.readFileSync('public/simulations/pendulum-control.html', 'utf8');
const body = src.slice(src.indexOf('/* ---------- the rig:'), src.indexOf('/* ---------- solve the whole run'));
const api = new Function(`var M1=.5,M2=.5,L1=.5,L2=.5,MC=1,H_RAIL=1.65,G=9.81,KST=2e4,CST=40,LMIN=.5,LMAX=.95,TEND=30,KAPPA=10;
var rig_unused; ${body.replace(/function rig\(\)[\s\S]*?\n        }\n/, '')}
return {design, control, run, energy, strut, accel, equilibrium, linearise, lqr, eig, rankOf};`)();
const P = o => { const p = Object.assign({N0:3, ks:100, Imax:3, r:0.3, on:true, qa:5, qx:5, qv:5, rho:Math.pow(10,-1.7)}, o); p.ell0=1.65-1; p.L0=p.ell0-p.N0/p.ks; p.Fmax=10*p.Imax; return p; };
const deg = 180/Math.PI;
for (const o of [{}, {ks:1000}, {r:0}, {r:0, N0:0}, {r:0, on:false}]) {
  const p = P(o), d = api.design(p);
  console.log(JSON.stringify(o), 'th', (d.eq.y[0]*deg).toFixed(2), (d.eq.y[1]*deg).toFixed(2), 'F', d.eq.F.toFixed(3), 'N', d.eq.N.toFixed(3), 'rank', d.rank);
  console.log(' K', d.K.map(x=>x.toFixed(2)).join(' '));
  console.log(' open', d.open.map(z=>z.map(x=>x.toFixed(2)).join('+')+'i').join(' '));
  console.log(' closed', d.closed.map(z=>z.map(x=>x.toFixed(2)).join('+')+'i').join(' '));
}
console.log('side rest N0=-2: X=', Math.sqrt((0.65+0.02)**2-0.65**2).toFixed(3));
// the energies of §1.4 come from notes/fig11/energy_path.py
{ const q = P({r:0, N0:0}), e = api.design(q); console.log('N0=0 B', e.B.map(r=>r[0]), 'A rows 3-5', e.A.slice(3).map(r=>r.slice(0,3).map(x=>x.toExponential(2)))); }
