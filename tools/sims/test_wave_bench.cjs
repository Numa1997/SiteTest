// Fig. 6 data check: every stored value against the page's own formulas, taken out of the page's source.
// Usage: node tools/sims/test_wave_bench.cjs <folder with the .bin files>
'use strict';
const fs = require('fs'), path = require('path');
const dir = process.argv[2];
const page = fs.readFileSync(path.join(__dirname, '../../public/simulations/wave-interference.html'), 'utf8');
const grab = (re) => { const m = page.match(re); if (!m) throw new Error('page code not found: ' + re); return m[0]; };
let simT = 0, waves = [];
const T = { ink: 'ink' }, COLOURS = ['#1', '#2', '#3', '#4', '#5', '#6'];
/* the page reads its sines from the stored table: give its sn() the table loaded below */
const Sim = { play: { table: () => S } };
const sn = eval('(' + grab(/function sn\(u\) \{.*?return S\[i\].*?\}/) + ')');
const y = eval('(' + grab(/function y\(w, X\) \{.*?\}/) + ')');
const lines = eval('(' + grab(/function lines\(\) \{[\s\S]*?\n        \}/) + ')');

function load(name) {
    const b = fs.readFileSync(path.join(dir, name));
    if (b.toString('latin1', 0, 4) !== 'WVB1') throw new Error(name + ': not a WVB1 file');
    const n = b.readUInt32LE(4), h = JSON.parse(b.toString('utf8', 8, 8 + n)), a = {};
    const C = { float32: Float32Array, float64: Float64Array };
    for (const m of h.arrays) {
        const len = m.shape.reduce((p, q) => p * q, 1), at = 8 + n + m.offset;
        a[m.name] = new C[m.dtype](b.buffer.slice(b.byteOffset + at, b.byteOffset + at + len * C[m.dtype].BYTES_PER_ELEMENT));
    }
    return { h, a };
}
const t = load('tables.bin'), N = t.h.params.N, S = t.a.sine;
function lookup(u) { const p = (u - Math.floor(u)) * N, i = Math.min(Math.floor(p), N - 1); return S[i] + (p - i) * (S[i + 1] - S[i]); }
const out = {};
const max = (k, v) => { if (!Number.isFinite(v)) v = Infinity; if (!(v <= (out[k] || 0))) out[k] = v; };   /* a NaN is a failure */

// 1. the table against Math.sin, every entry
for (let n = 0; n <= N; n++) max('sine_max_err', Math.abs(S[n] - Math.sin(2 * Math.PI * n / N)));
// 2. every slider (f, phi, s): the page's y(w, X), which reads the table, against equation (1)
let cases = 0;
for (const f of t.a.f) for (let ip = 0; ip < t.a.phi.length; ip++) for (const s of t.a.s) {
    const w = { A: 40, f, phi: t.a.phi[ip], s };
    for (const time of [0, 0.0167, 1.234567, 59.9]) for (const X of [0, 1, 137.3, 400, 635.5, 800]) {
        simT = time; cases++;
        max('lookup_max_err_px', Math.abs(40 * Math.sin(2 * Math.PI * f * (X / 200 - s * time) + w.phi) - y(w, X)));
    }
}
out.lookup_cases = cases;
// 3. unit.bin, every value
const u = load('unit.bin').a.y_over_A;
simT = 0;
t.a.f.forEach((f, i) => { for (let X = 0; X <= 800; X++) max('unit_max_err', Math.abs(u[i * 801 + X] - y({ A: 1, f, phi: 0, s: 1 }, X))); });
// 4. each preset: every wave, every instant, every px; then the spectrum lines from the page's lines()
for (const name of ['one', 'beats', 'square']) {
    const r = load('ref_' + name + '.bin'), p = t.h.params.presets[name], K = r.h.frames, sum = new Float64Array(801);
    waves = p.map((w) => ({ A: w.A_px, f: w.f_Hz, phi: w.phi_rad, s: w.s, colour: 'c' }));
    for (let k = 0; k < K; k++) {
        simT = k / r.h.fps; sum.fill(0);
        waves.forEach((w, j) => { for (let X = 0; X <= 800; X++) { const v = y(w, X); sum[X] += v; max(name + '_wave_max_err_px', Math.abs(r.a.y[(j * K + k) * 801 + X] - v)); } });
        for (let X = 0; X <= 800; X++) max(name + '_sum_max_err_px', Math.abs(r.a.y_sum[k * 801 + X] - sum[X]));
    }
    const L = lines();
    if (L.length !== r.a.nu_line.length) throw new Error(name + ': line count differs');
    L.forEach((g, i) => { max(name + '_line_max_err', Math.max(Math.abs(g.nu - r.a.nu_line[i]), Math.abs(g.A - r.a.A_line[i]))); });
}
console.log(JSON.stringify(out, null, 1));
/* every error against its limit (the model's stated ones): a wrong stored number fails the run */
const limit = (k) => k === 'sine_max_err' ? 3.1e-8 : k === 'unit_max_err' ? 1e-13 : /_sum_max_err_px$/.test(k) ? 1.2e-5 : /_line_max_err$/.test(k) ? 2e-5 : 2.5e-6;
const over = Object.entries(out).filter(([k, v]) => k !== 'lookup_cases' && !(v <= limit(k)));
if (over.length) { console.log('FAIL', JSON.stringify(over)); process.exit(1); }
console.log('PASS');
