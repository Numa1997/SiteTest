/* Fig. 7 data check: the stored values against equation (2); the page's own sum, structure and presets are taken from the page source (not retyped).
   Usage: node tools/sims/test_phasor_sums.cjs <folder with unit.bin and presets.bin> */
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const page = fs.readFileSync(path.join(__dirname, '../../public/simulations/phasor-sums.html'), 'utf8');
function grab(start) {
    const i = page.indexOf(start); if (i < 0) throw new Error('not in the page: ' + start);
    let d = 0, j = page.indexOf('{', i);
    for (;; j++) { if (page[j] === '{') d++; else if (page[j] === '}' && !--d) break; }
    return page.slice(i, j + 1);
}
const PI = Math.PI, TAU = 2 * Math.PI;
const P = new Function('PI', 'TAU', [grab('var PRESETS = {') + ';', grab('function wrap(v)'), grab('function gcd(a, b)'),
    grab('function cs(ang)'), grab('function sumAt(time, list, angles)'), grab('function structure(list)'), 'var UNIT = null; return { PRESETS, wrap, pageSum: sumAt, table: (a) => { UNIT = a; }, structure };'].join('\n'))(PI, TAU);
function read(name) {
    const b = fs.readFileSync(path.join(process.argv[2], name));
    if (b.toString('latin1', 0, 4) !== 'PHS1') throw new Error(name + ': wrong label');
    const n = b.readUInt32LE(4), h = JSON.parse(b.toString('utf8', 8, 8 + n));
    const a = new Float32Array(b.buffer.slice(b.byteOffset + 8 + n, b.byteOffset + b.length));
    if (a.length !== h.shape.reduce((x, y) => x * y)) throw new Error(name + ': size does not match its shape');
    console.log(name, b.length, 'bytes, sha256', crypto.createHash('sha256').update(b).digest('hex'));
    return { h, a };
}
const U = read('unit.bin'), S = read('presets.bin');
P.table(U.a);
/* equation (2), the reference for the stored values and for the page, which reads its cosines and sines from unit.bin */
function exact(time, list) {
    let x = 0, y = 0;
    for (const p of list) { const a = p.freq * time + p.phase; x += p.amp * Math.cos(a); y += p.amp * Math.sin(a); }
    return { x, y };
}
/* every stored table row against the sum for one unit arm */
let unit = 0; const N = U.h.shape[0];
for (let n = 0; n < N; n++) {
    const z = exact(TAU * n / N, [{ amp: 1, freq: 1, phase: 0 }]);
    unit = Math.max(unit, Math.abs(U.a[2 * n] - z.x), Math.abs(U.a[2 * n + 1] - z.y));
}
/* every stored preset point against equation (2), and the header's structure against the page's */
let pts = 0, meta = 0; const M = S.h.shape[1];
S.h.presets.forEach((r, i) => {
    const list = P.PRESETS[r.name].map(p => ({ amp: p[0], freq: p[1], phase: P.wrap(p[2] || 0) })), st = P.structure(list);
    for (const k of ['G', 'M', 'q']) if (st[k] !== r[k]) throw new Error(r.name + ': ' + k + ' differs');
    meta = Math.max(meta, Math.abs(r.T_s - TAU / st.g));
    for (let j = 0; j < M; j++) {
        const z = exact(j / (M - 1) * r.T_s, list), o = 2 * (i * M + j);
        pts = Math.max(pts, Math.abs(S.a[o] - z.x), Math.abs(S.a[o + 1] - z.y));
    }
});
if (S.h.presets.length !== Object.keys(P.PRESETS).length) throw new Error('not every preset is stored');
/* a reader's arms from the table: slider-grid A, omega, phi at random times, table blend against equation (2) */
let seed = 7, blend = 0, worstPerLength = 0;
const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
const pick = (lo, hi) => Math.round((lo + rnd() * (hi - lo)) * 100) / 100;
for (let c = 0; c < 200000; c++) {
    const list = Array.from({ length: 1 + Math.floor(rnd() * 6) }, () => ({ amp: pick(0, 2), freq: pick(-32, 32), phase: pick(0, 6.28) })), t = rnd() * 700;
    let x = 0, y = 0, L = 0;
    for (const p of list) {
        const u = ((p.freq * t + p.phase) % TAU + TAU) % TAU / TAU * N, n = Math.floor(u) % N, f = u - Math.floor(u), m = (n + 1) % N;
        x += p.amp * (U.a[2 * n] * (1 - f) + U.a[2 * m] * f); y += p.amp * (U.a[2 * n + 1] * (1 - f) + U.a[2 * m + 1] * f); L += p.amp;
    }
    const z = exact(t, list), w = P.pageSum(t, list); if (L > 0) worstPerLength = Math.max(worstPerLength, Math.max(Math.abs(w.x - z.x), Math.abs(w.y - z.y)) / L);
    const d = Math.max(Math.abs(x - z.x), Math.abs(y - z.y));
    blend = Math.max(blend, d); if (L > 0) worstPerLength = Math.max(worstPerLength, d / L);
}
console.log({ unit_rows: N, unit_max_diff: unit, preset_points: S.h.presets.length * M, preset_max_diff: pts, period_max_diff: meta,
    random_lists: 200000, table_sum_max_diff: blend, table_sum_max_diff_per_unit_length: worstPerLength });
const ok = unit < 6e-8 && pts < 3e-7 && meta < 1e-9 && worstPerLength < 1e-7;
console.log(ok ? 'PASS' : 'FAIL'); process.exit(ok ? 0 : 1);
