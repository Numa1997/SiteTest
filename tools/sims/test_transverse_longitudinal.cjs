// Fig. 4: every stored value against the formulas the page computes in the browser, over the whole grid.
// Usage: python3 tools/sims/transverse_longitudinal.py /tmp/tl && node tools/sims/test_transverse_longitudinal.cjs /tmp/tl [index.json]
// With an index file (public/data/sims/transverse_longitudinal/<run>/index-*.json) every file's size and SHA-256 are compared too.
const fs = require('fs'), crypto = require('crypto');
const dir = process.argv[2] || '/tmp/tl';
function read(name) {
  const b = fs.readFileSync(dir + '/' + name), n = b.readUInt32LE(4), h = JSON.parse(b.slice(8, 8 + n));
  const buf = b.buffer.slice(b.byteOffset, b.byteOffset + b.length), a = { header: h };
  let off = 8 + n;
  for (const s of h.arrays) { const len = s.shape.reduce((p, q) => p * q, 1); a[s.name] = new Float64Array(buf, off, len); off += 8 * len; }
  return a;
}
let filesChecked = 0, bytes = 0;
if (process.argv[3]) {
  for (const [f, m] of Object.entries(JSON.parse(fs.readFileSync(process.argv[3])).files)) {
    const b = fs.readFileSync(dir + '/' + f), h = crypto.createHash('sha256').update(b).digest('hex');
    if (b.length !== m.bytes || h !== m.sha256) { console.log(f + ' differs from the index'); process.exit(1); }
    filesChecked++; bytes += b.length;
  }
}
const LENGTH = 640, worst = {};
const up = (k, v) => { if (!Number.isFinite(v)) v = Infinity; if (!(v <= (worst[k] || 0))) worst[k] = v; };   /* a NaN is a failure */
const c = read('common.bin'), X = c.X, nPoints = X.length;
// rest positions: the page's own expressions
let p = 0;
for (let N = 10; N <= 40; N++) { up('N_start', Math.abs(c.N_start[N - 10] - p)); for (let i = 0; i < N; i++) up('X', Math.abs(X[p++] - i * LENGTH / (N - 1))); }
for (let x = 0; x <= LENGTH; x += 3) up('X', Math.abs(X[p++] - x));
up('X', Math.abs(X[p++] - LENGTH));
for (let x = 0; x <= LENGTH; x += LENGTH / 64) up('X', Math.abs(X[p++] - x));
if (p !== nPoints) { console.log('point count ' + p + ' against ' + nPoints); process.exit(1); }
for (let i = 0; i < 39; i++) { const f = parseFloat((0.1 + i * 0.05).toFixed(2)); up('omega', Math.abs(c.omega[i] - 2 * Math.PI * f)); up('T', Math.abs(c.T[i] - 1 / f)); }
for (let i = 0; i < 3600; i++) { const w = i * 2 * Math.PI / 3600; up('phase_table', Math.max(Math.abs(c.sin_phase[i] - Math.sin(w)), Math.abs(c.cos_phase[i] - Math.cos(w)))); }
// eight phases of the source, one of them far along (the page's accumulated wt is never wrapped)
const WT = [0, 0.4, 1.9, 3.3, 4.7, 6.1, 100.3, 7000.7];
let wavelengths = 0, composedValues = 0, slopeStates = 0;
for (let file = 100; file <= 390; file += 10) {
  const t = read('kx_' + file + '.bin'), n = t.header.n_lambda;
  for (let r = 0; r < n; r++, wavelengths++) {
    const lambda = parseFloat((100 + wavelengths / 10).toFixed(1)), k = 2 * Math.PI / lambda, cap = 0.8 * lambda / (2 * Math.PI);
    up('k', Math.abs(t.k[r] - k)); up('cap', Math.abs(t.cap[r] - cap)); up('L_over_lambda', Math.abs(t.L_over_lambda[r] - LENGTH / lambda));
    for (let a = 0; a < 36; a++) { up('slope_deg', Math.abs(t.slope_deg[r * 36 + a] - Math.atan((5 + a) * k) * 180 / Math.PI)); slopeStates++; }
    const q = r * nPoints;
    for (let j = 0; j < nPoints; j++) { up('sin_kx', Math.abs(t.sin_kx[q + j] - Math.sin(k * X[j]))); up('cos_kx', Math.abs(t.cos_kx[q + j] - Math.cos(k * X[j]))); }
    const AL = Math.min(40, t.cap[r]);
    for (const wt of WT) {
      const cw = Math.cos(wt), sw = Math.sin(wt);
      for (let j = 0; j < nPoints; j++) {
        const sin = t.sin_kx[q + j] * cw - t.cos_kx[q + j] * sw, cos = t.cos_kx[q + j] * cw + t.sin_kx[q + j] * sw;
        up('xi_px_at_A40', Math.abs(40 * sin - 40 * Math.sin(k * X[j] - wt)));
        up('rho_at_A40', Math.abs(1 / (1 + AL * t.k[r] * cos) - 1 / (1 + Math.min(40, cap) * k * Math.cos(k * X[j] - wt))));
        composedValues++;
      }
    }
  }
}
const ok = Object.entries(worst).every(([name, v]) => v < (name === 'xi_px_at_A40' || name === 'rho_at_A40' ? 1e-10 : name === 'slope_deg' ? 1e-12 : 1e-13));
console.log(JSON.stringify({ files_checked: filesChecked, bytes_checked: bytes, wavelengths, sin_cos_values: 2 * wavelengths * nPoints, slope_states: slopeStates, composed_values: composedValues, largest_difference: worst, passed: ok }, null, 1));
process.exit(ok && wavelengths === 3001 ? 0 : 1);
