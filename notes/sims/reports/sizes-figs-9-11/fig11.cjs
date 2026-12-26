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
const mode = process.argv[3];
if (mode === 'blend') {
  const steps = { r: [0.1, 0.05], th1: [10, 5, 2].map(x => x * Math.PI / 180), th2: [10, 5, 2].map(x => x * Math.PI / 180), X: [0.1, 0.05, 0.02], w1: [1, 0.5, 0.2], w2: [1, 0.5, 0.2], vX: [0.4, 0.2, 0.1] };
  for (const big of [false, true]) {
    const S = []; for (let i = 0; i < 60; i++) S.push(start('any', big));
    const base = S.map(s => run(s.r, s.y, 'firm', 12));
    console.log(big ? '--- rods within 60 deg of rest' : '--- rods within 20 deg of rest');
    for (let j = 0; j < 7; j++) for (const h of steps[axes[j]]) {
      const e = S.map((s, i) => { const side = sg => { const y = s.y.slice(); let r = s.r; if (j === 0) r += sg * h / 2; else y[j - 1] += sg * h / 2; return run(r, y, 'firm', 12); };
        const a = side(-1), b = side(1); for (let k = 0; k < a.length; k++) a[k] = (a[k] + b[k]) / 2; return 1000 * dist(a, base[i]); });
      console.log(axes[j], 'step', (j === 1 || j === 2 ? (h * 180 / Math.PI).toFixed(0) + ' deg' : h), 'error mm: median', quant(e, .5).toFixed(2), ' 95%', quant(e, .95).toFixed(1), ' max', Math.max(...e).toFixed(0));
    }
  }
}
if (mode === 'size') {
  for (const name of ['firm', 'gentle', 'off']) { let raw = 0, comp = 0, n = 40; const T = [];
    for (let i = 0; i < n; i++) { const s = start('any', true); const o = run(s.r, s.y, name, 30), eq = des(s.r, name).d.eq.y; let last = 0;
      for (let k = 0; k < o.length; k += 6) for (let m = 0; m < 6; m++) if (Math.abs(o[k + m] - eq[m]) > 0.01) last = k / 6;
      T.push(last * DT); const q = new Int16Array(o.length); const sc = [0, 0, 0, 0, 0, 0]; for (let k = 0; k < o.length; k++) sc[k % 6] = Math.max(sc[k % 6], Math.abs(o[k]));
      let c = 0; for (let m = 0; m < 6; m++) { const col = new Int16Array(o.length / 6); let prev = 0; for (let k = 0; k < col.length; k++) { const v = Math.round(o[k * 6 + m] / (sc[m] || 1) * 32767); col[k] = v - prev; prev = v; } c += zlib.deflateSync(Buffer.from(col.buffer)).length; }
      comp += c; }
    console.log(name, '30 s at 20 Hz, 6 columns: raw', 601 * 12, 'bytes, compressed', Math.round(comp / n), 'bytes; time to settle: median', quant(T, .5).toFixed(1), ' 90%', quant(T, .9).toFixed(1), 's'); }
  // error of reading between stored samples (cubic on 20 Hz) against 5 ms samples
  let worst = 0; for (let i = 0; i < 20; i++) { const s = start('any', true); const { p, d } = des(s.r, 'firm'); let y = s.y.slice(); const fine = [y]; const acc = { W: 0, Q: 0 };
    for (let k = 0; k < 2400; k++) { for (let q = 0; q < 10; q++) y = P.stepRK4(p, d, y, P.H, acc); fine.push(y); }
    for (let k = 10; k < 2380; k++) { const b = Math.floor(k / 10), t = k / 10 - b + 1; const w = [-(t - 1) * (t - 2) * (t - 3) / 6, t * (t - 2) * (t - 3) / 2, -t * (t - 1) * (t - 3) / 2, t * (t - 1) * (t - 2) / 6];
      const v = [0, 1, 2].map(m => w.reduce((a, c, j) => a + c * fine[(b - 1 + j) * 10][m], 0)); const q1 = ball2(v, 0), q2 = ball2(fine[k], 0); worst = Math.max(worst, Math.hypot(q1[0] - q2[0], q1[1] - q2[1])); } }
  console.log('reading between 20 Hz samples: ball 2 max error', (worst * 1000).toFixed(2), 'mm');
  let t0 = Date.now(); for (let i = 0; i < 20; i++) { const s = start('any', true); run(s.r, s.y, 'firm', 30); } console.log('seconds per 30 s run (h = 0.5 ms):', ((Date.now() - t0) / 20000).toFixed(3));
}
if (mode === 'lyap') {   // Benettin: renormalise the twin every 1 s, 30 s, and the size of the gap after 30 s without renormalising
  const kinds = [['released at rest, rods within 20 deg', () => { const s = start('ball2', false); s.y[3] = s.y[4] = 0; return s; }],
                 ['rods within 60 deg, hand speeds', () => start('any', true)],
                 ['fast: rod speeds up to 6 rad/s', () => { const s = start('any', true); s.y[3] = U(-6, 6); s.y[4] = U(-6, 6); return s; }]];
  for (const [label, f] of kinds) { const L = [], G = [];
    for (let i = 0; i < 30; i++) { const s = f(); const { p, d } = des(s.r, 'off'); let a = s.y.slice(), b = a.slice(); b[0] += 1e-8; let sum = 0; const acc = { W: 0, Q: 0 }; let c = s.y.slice(); c[0] += 1e-4;
      for (let t = 1; t <= 30; t++) { for (let k = 0; k < 2000; k++) { a = P.stepRK4(p, d, a, P.H, acc); b = P.stepRK4(p, d, b, P.H, acc); c = P.stepRK4(p, d, c, P.H, acc); }
        const dd = Math.hypot(...a.map((v, m) => b[m] - v)); sum += Math.log(dd / 1e-8); b = a.map((v, m) => v + (b[m] - v) * 1e-8 / dd); }
      L.push(sum / 30); G.push(Math.hypot(...a.map((v, m) => c[m] - v)) / 1e-4); }
    console.log(label, ': exponent 1/s median', quant(L, .5).toFixed(3), ' max', Math.max(...L).toFixed(2), '; a 1e-4 rad gap grows by factor median', quant(G, .5).toFixed(0), ' 90%', quant(G, .9).toFixed(0), ' max', Math.max(...G).toFixed(0)); }
}
if (mode === 'interp') {
  for (const dt of [0.05, 0.025, 0.02]) { seed = 99; let worst = []; for (let i = 0; i < 20; i++) { const s = start('any', true); const { p, d } = des(s.r, 'firm'); let y = s.y.slice(); const fine = [y]; const acc = { W: 0, Q: 0 };
    for (let k = 0; k < 2400; k++) { for (let q = 0; q < 10; q++) y = P.stepRK4(p, d, y, P.H, acc); fine.push(y); }
    const st = Math.round(dt / 0.005); let w_ = 0;
    for (let k = st; k < 2400 - 2 * st; k++) { const b = Math.floor(k / st), t = k / st - b + 1; const w = [-(t - 1) * (t - 2) * (t - 3) / 6, t * (t - 2) * (t - 3) / 2, -t * (t - 1) * (t - 3) / 2, t * (t - 1) * (t - 2) / 6];
      const v = [0, 1, 2].map(m => w.reduce((a, c, j) => a + c * fine[(b - 1 + j) * st][m], 0)); const q1 = ball2(v, 0), q2 = ball2(fine[k], 0); w_ = Math.max(w_, Math.hypot(q1[0] - q2[0], q1[1] - q2[1])); } worst.push(1000 * w_); }
    console.log('store every', dt, 's: ball 2 error mm median', quant(worst, .5).toFixed(2), 'max', Math.max(...worst).toFixed(2)); }
}
if (mode === 'region') {                       // which poses the hand can make: the strut between its stops, the cart on the rail
  const N = 2000000; let n = 0; const lo = [9, 9, 9], hi = [-9, -9, -9];
  for (let i = 0; i < N; i++) { const q = [U(-Math.PI, Math.PI), U(-Math.PI, Math.PI), U(-1, 1)]; if (!fits(q, 0)) continue; n++; q.forEach((v, j) => { lo[j] = Math.min(lo[j], v); hi[j] = Math.max(hi[j], v); }); }
  const vol = n / N * (2 * Math.PI) ** 2 * 2;
  console.log('admissible share of the box', (n / N).toFixed(3), ' volume rad^2 m', vol.toFixed(3), ' theta1', lo[0].toFixed(2), hi[0].toFixed(2), ' theta2', lo[1].toFixed(2), hi[1].toFixed(2), ' X', lo[2].toFixed(2), hi[2].toFixed(2));
}
if (mode === 'corner') {                        // all axes off the grid at once: multilinear blend of the 2^D surrounding runs
  const deg = Math.PI / 180, sets = process.argv[4] ? { between: [0.05, 3 * deg, 3 * deg, 0.03, 0.5, 0.5, 0.4] } : { coarse: [0.1, 10 * deg, 10 * deg, 0.1, 1, 1, 0.4], medium: [0.05, 5 * deg, 5 * deg, 0.05, 0.5, 0.5, 0.4], fine: [0.025, 2 * deg, 2 * deg, 0.02, 0.25, 0.25, 0.2] };
  for (const D of process.argv[4] ? [4] : [4, 7]) for (const [label, h] of Object.entries(sets)) for (const big of [false, true]) {
    seed = 11; const e = []; for (let i = 0; i < 40; i++) { const s = start('any', big); if (D === 4) s.y[3] = s.y[4] = s.y[5] = 0;
      const base = run(s.r, s.y, 'firm', 12), sum = new Float64Array(base.length);
      for (let m = 0; m < (1 << D); m++) { const y = s.y.slice(); let r = s.r; for (let j = 0; j < D; j++) { const d = ((m >> j) & 1 ? .5 : -.5) * h[j]; if (j === 0) r += d; else y[j - 1] += d; }
        const o = run(r, y, 'firm', 12, 0.001); for (let k = 0; k < o.length; k++) sum[k] += o[k] / (1 << D); }
      e.push(1000 * dist(sum, run(s.r, s.y, 'firm', 12, 0.001))); }
    console.log(D + ' axes,', label, big ? '60 deg' : '20 deg', ': median', quant(e, .5).toFixed(1), 'mm, 90%', quant(e, .9).toFixed(1), 'mm, max', Math.max(...e).toFixed(0), 'mm; share within 16 mm', (e.filter(x => x < 16).length / e.length).toFixed(2)); }
}
