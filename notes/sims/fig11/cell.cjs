// Fig. 11: the page's own physics functions, cut out of pendulum-control.html and run in node (h = 0.5 ms as on the page).
// usage: node fig11.cjs ../../../../public/simulations/pendulum-control.html blend|size|interp|lyap|region|corner [between]
const fs = require('fs'), zlib = require('zlib');
const src = fs.readFileSync(process.argv[2], 'utf8');
function cut(name) { const i = src.indexOf('function ' + name + '('); let d = 0, j = src.indexOf('{', i);
  for (; j < src.length; j++) { if (src[j] === '{') d++; else if (src[j] === '}' && --d === 0) break; } return src.slice(i, j + 1); }
const names = ['strut', 'accel', 'energy', 'equilibrium', 'zeros', 'mul', 'inv', 'rhs', 'linearise', 'lqr', 'eig', 'rankOf', 'design', 'control', 'stepRK4'];
const P = new Function(`var H=0.0005,TEND=30,EVERY=20,M1=0.5,M2=0.5,L1=0.5,L2=0.5,MC=1.0,H_RAIL=1.65,G=9.81,LMIN=0.5,LMAX=0.95,KST=2e4,CST=40,KAPPA=10;
${names.map(cut).join('\n')}
return {strut, equilibrium, design, control, stepRK4, H, L1, L2};`)();
const presets = { off: null, gentle: [5, 5, 5, -1], firm: [5, 5, 5, -1.7] };
function rig(r, name) { const w = presets[name]; const p = { N0: 3, ks: 100, Imax: 3, r, on: !!w, qa: 5, qx: 5, qv: 5, rho: w ? Math.pow(10, w[3]) : 0.02 };
  p.ell0 = 1.65 - 1.0; p.L0 = p.ell0 - p.N0 / p.ks; p.Fmax = 10 * p.Imax; return p; }
const designs = {};
function des(r, name) { const k = r.toFixed(6) + name; return designs[k] || (designs[k] = { p: rig(r, name), d: P.design(rig(r, name)) }); }
const DT = 0.05;                                   // stored / compared every 50 ms
function run(r, y0, name, T = 30, h = P.H) { const { p, d } = des(r, name); const every = Math.round(DT / h), n = Math.round(T / DT);
  const out = new Float64Array((n + 1) * 6), acc = { W: 0, Q: 0 }; let y = y0.slice(); out.set(y, 0);
  for (let i = 1; i <= n; i++) { for (let s = 0; s < every; s++) y = P.stepRK4(p, d, y, h, acc); out.set(y, i * 6); } return out; }
const ball2 = (o, i) => [0.5 * Math.sin(o[i]) + 0.5 * Math.sin(o[i + 1]), -0.5 * Math.cos(o[i]) - 0.5 * Math.cos(o[i + 1])];
function dist(a, b) { let m = 0; for (let i = 0; i < a.length; i += 6) { const p = ball2(a, i), q = ball2(b, i);
    const e = Math.max(Math.hypot(p[0] - q[0], p[1] - q[1]), Math.abs(a[i + 2] - b[i + 2])); if (e > m) m = e; } return m; }   // metres
let seed = 7; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647, U = (a, b) => a + (b - a) * rnd();
const fits = (q, r) => { const l = P.strut(des(0, 'firm').p, q, [0, 0, 0]).l; return l >= 0.5 && l <= 0.95; };
const quant = (a, q) => { const s = a.slice().sort((x, y) => x - y); return s[Math.min(s.length - 1, Math.floor(q * s.length))]; };
// three kinds of start, as the hand can make them when it grabs the chain at rest at r
function start(kind, big) { const r = U(-0.4, 0.4), eq = des(r, 'firm').d.eq.y; const A = big ? 60 : 20, deg = Math.PI / 180;
  for (;;) { const y = eq.slice();
    if (kind === 'cart') { y[2] = r + U(-0.5, 0.5); y[5] = U(-1, 1); }
    if (kind === 'ball1') { y[0] += U(-A, A) * deg; y[3] = U(-3, 3); }
    if (kind === 'ball2') { y[0] += U(-A, A) * deg; y[1] += U(-A, A) * deg; y[3] = U(-3, 3); y[4] = U(-3, 3); }
    if (kind === 'any') { y[0] += U(-A, A) * deg; y[1] += U(-A, A) * deg; y[2] = r + U(-0.5, 0.5); y[3] = U(-3, 3); y[4] = U(-3, 3); y[5] = U(-1, 1); }
    if (Math.abs(y[2]) <= 1 && fits(y.slice(0, 3), r)) return { r, y }; } }
const axes = ['r', 'th1', 'th2', 'X', 'w1', 'w2', 'vX'];

// cell test on real grid nodes (multiples of h), at a random point of the cell
const deg=Math.PI/180, [hr,ht,hx] = [+process.argv[3], +process.argv[4]*deg, +process.argv[5]];
const H4=[hr,ht,ht,hx], N=+process.argv[6]||150;
const W = { lin: t=>[[0,1-t],[1,t]], cub: t=>[[-1,-t*(t-1)*(t-2)/6],[0,(t+1)*(t-1)*(t-2)/2],[1,-(t+1)*t*(t-2)/2],[2,(t+1)*t*(t-1)/6]] };
const T=12, h=0.001, cache=new Map();
function node(ix){ const k=ix.join(); let o=cache.get(k); if(!o){ const r=ix[0]*H4[0]; o=run(r,[ix[1]*H4[1],ix[2]*H4[2],ix[3]*H4[3],0,0,0],'firm',T,h); if(cache.size<60000) cache.set(k,o);} return o; }
function blend(z, kinds, rel){ // z = (r,th1,th2,X); rel: axes are offsets from the rest at r
  const r=z[0], eq=des(r,'firm').d.eq.y, c=z.slice();
  if(rel){c[1]-=eq[0];c[2]-=eq[1];c[3]-=r;}
  const base=c.map((v,j)=>Math.floor(v/H4[j])), fr=c.map((v,j)=>v/H4[j]-base[j]);
  const sets=fr.map((t,j)=>W[kinds[j]](t).map(([o,w])=>[base[j]+o,w]));
  const n=Math.round(T/DT), sum=new Float64Array((n+1)*6);
  for(const [a,wa] of sets[0]) for(const [b,wb] of sets[1]) for(const [cc,wc] of sets[2]) for(const [d,wd] of sets[3]){
    const w=wa*wb*wc*wd; let o;
    if(!rel) o=node([a,b,cc,d]);
    else { const rn=a*H4[0], e=des(rn,'firm').d.eq.y, k='R'+[a,b,cc,d].join(); o=cache.get(k);
      if(!o){ o=run(rn,[e[0]+b*H4[1],e[1]+cc*H4[2],rn+d*H4[3],0,0,0],'firm',T,h); for(let i=0;i<o.length;i+=6){o[i]-=e[0];o[i+1]-=e[1];o[i+2]-=rn;} cache.set(k,o);} }
    for(let i=0;i<o.length;i++) sum[i]+=w*o[i]; }
  if(rel) for(let i=0;i<sum.length;i+=6){sum[i]+=eq[0];sum[i+1]+=eq[1];sum[i+2]+=r;}
  return sum; }
const variants={ 'linear, absolute axes':[['lin','lin','lin','lin'],false], 'linear, offsets from rest':[['lin','lin','lin','lin'],true],
 'cubic angles, offsets':[['lin','cub','cub','lin'],true], 'cubic all, offsets':[['cub','cub','cub','cub'],true] };
for(const big of [false,true]){ seed=11; const S=[]; while(S.length<N){ const s=start('any',big); s.y[3]=s.y[4]=s.y[5]=0; S.push(s);}
  const truth=S.map(s=>run(s.r,s.y,'firm',T,h));
  for(const [name,[k,rel]] of Object.entries(variants)){ cache.clear(); const e=S.map((s,i)=>1000*dist(blend([s.r,s.y[0],s.y[1],s.y[2]],k,rel),truth[i]));
    console.log(big?'60deg':'20deg', name.padEnd(28),'median',quant(e,.5).toFixed(1),' 90%',quant(e,.9).toFixed(1),' 99%',quant(e,.99).toFixed(0),' max',Math.max(...e).toFixed(0),' within16mm',(e.filter(x=>x<16).length/N).toFixed(2)); } }
