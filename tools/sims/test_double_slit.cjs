// Fig. 3: every stored value against the formulas the page computed in the browser before 26 December 2026.
// Usage: python3 tools/sims/double_slit.py /tmp/ds && node tools/sims/test_double_slit.cjs /tmp/ds
const fs = require('fs');
const dir = process.argv[2] || '/tmp/ds';
function read(name) {
  const b = fs.readFileSync(dir + '/' + name), n = b.readUInt32LE(4), h = JSON.parse(b.slice(8, 8 + n));
  const buf = b.buffer.slice(b.byteOffset, b.byteOffset + b.length), a = { header: h };
  let off = 8 + n;
  for (const s of h.arrays) { const len = s.shape.reduce((p, q) => p * q, 1); a[s.name] = new Float64Array(buf, off, len); off += 8 * len; }
  return a;
}
const DEG = Math.PI / 180, X0 = 300, Y0 = 370;
const dist = (p, q) => Math.hypot(p.x - q.x, p.y - q.y);
const worst = { L1: 0, L2: 0, ds: 0, curve: 0, I: 0 };
let states = 0, curvePoints = 0;
const up = (k, v) => { if (!Number.isFinite(v)) v = Infinity; if (v > worst[k]) worst[k] = v; };   /* a NaN is a failure */
for (let b = 20; b <= 80; b++) {
  const bb = String(b).padStart(2, '0'), g = read('geom_b' + bb + '.bin'), c = read('curve_b' + bb + '.bin');
  for (let i = 0; i < 201; i++) {
    const d = 100 + i;
    for (let j = 0; j < 61; j++) {
      const a = j * 0.5 * DEG, S1 = { x: X0 - b / 2, y: Y0 }, S2 = { x: X0 + b / 2, y: Y0 }, P = { x: X0 - d * Math.tan(a), y: Y0 - d };
      const L1 = dist(S1, P), L2 = dist(S2, P), ds = 2 * b * d * Math.tan(a) / (L1 + L2), q = i * 61 + j;
      up('L1', Math.abs(L1 - g.L1[q])); up('L2', Math.abs(L2 - g.L2[q])); up('ds', Math.abs(ds - g.ds[q])); states++;
      for (let l = 8; l <= 40; l += 0.5) {
        const I = x => Math.pow(Math.cos(2 * Math.PI * (x / l) / 2), 2);
        up('I', Math.abs(I(ds) - I(g.ds[q])));
      }
    }
    const amax = 30 * DEG;
    for (let k = 0; k <= 300; k++) {
      const th = amax * k / 300, x = d * Math.tan(th), l1 = Math.hypot(x - b / 2, d), l2 = Math.hypot(x + b / 2, d);
      up('curve', Math.abs(2 * b * x / (l1 + l2) - c.ds[i * 301 + k])); curvePoints++;
    }
  }
}
console.log(JSON.stringify({ geometry_states: states, curve_points: curvePoints, largest_difference: worst }));
process.exit(worst.L1 < 1e-12 && worst.L2 < 1e-12 && worst.ds < 1e-12 && worst.curve < 1e-12 ? 0 : 1);
