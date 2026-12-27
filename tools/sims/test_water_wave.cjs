// Fig. 5: every stored number against the deep-water formulas of the lecture note, over the whole grid.
// The page reads these numbers from the store, so its formulas are written out here: the four lines the page computed them
// with before it was wired (k, f, a and the constants), unchanged.
// Usage: node tools/sims/test_water_wave.cjs <folder with common.bin, amp.bin, free.bin, phase.bin>
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert'), crypto = require('crypto');
const dir = process.argv[2];
const lambda = { value: 0 }, freq = { value: 0 }, amp = { value: 0 }, disp = { checked: true };
const P = { DZ: 56, P: 100, G: 9.81 };   /* orbit row spacing in px, px per metre, g in m/s^2 */
P.k = () => 2 * Math.PI / lambda.value;
P.f = () => disp.checked ? Math.sqrt(P.G * P.k() * P.P) / (2 * Math.PI) : freq.value;
P.a = () => Math.min(amp.value, 0.9 / P.k());

function read(name) {
    const b = fs.readFileSync(path.join(dir, name));
    const n = b.readUInt32LE(4), h = JSON.parse(b.subarray(8, 8 + n).toString());
    assert.strictEqual(b.subarray(0, 4).toString(), 'WWV1');
    let at = 8 + n; const out = {};
    for (const a of h.arrays) {
        const len = a.shape.reduce((x, y) => x * y, 1);
        out[a.name] = new Float64Array(b.buffer.slice(b.byteOffset + at, b.byteOffset + at + 8 * len)); at += 8 * len;
    }
    assert.strictEqual(at, b.length);
    console.log(name, b.length, 'bytes, sha256', crypto.createHash('sha256').update(b).digest('hex'));
    return out;
}
const C = read('common.bin'), A = read('amp.bin'), F = read('free.bin');
let worst = {}, n = 0;
const see = (name, stored, live) => {
    const e = Math.abs(stored - live) / Math.max(Math.abs(live), name === 'crest_frac' ? 1 : 1e-300);
    if (!(e <= (worst[name] || 0))) worst[name] = Number.isFinite(e) ? e : Infinity;   /* a NaN is a failure */
    n++;
};
const nl = C.lambda_px.length, na = A.A_px.length, nf = F.f_hz.length;
assert.strictEqual(nl, 2801); assert.strictEqual(na, 46); assert.strictEqual(nf, 141);
for (let i = 0; i < nl; i++) {
    // the slider hands the page the number parsed from its decimal string
    lambda.value = Number((120 + i / 10).toFixed(1)); disp.checked = true;
    assert.strictEqual(C.lambda_px[i], lambda.value);
    const k = P.k(), f = P.f(), om = 2 * Math.PI * f, c = f * lambda.value / P.P;
    see('k_px', C.k_px[i], k); see('k_m', C.k_m[i], k * P.P); see('f', C.f[i], f); see('omega', C.omega[i], om);
    see('T', C.T[i], 1 / f); see('c', C.c[i], c); see('c_g', C.c_g[i], c / 2); see('a_cap', C.a_cap[i], 0.9 / k);
    for (let j = 0; j < 5; j++) see('decay', C.decay[i * 5 + j], Math.exp(k * (-j * P.DZ)));
    for (let m = 0; m < na; m++) {
        amp.value = A.A_px[m]; const a = P.a(), am = a / P.P, q = i * na + m;
        see('a', A.a[q], a); see('ak', A.ak[q], a * k); see('stokes', A.stokes[q], om * k * P.P * am * am);
        see('u_surf', A.u_surf[q], om * am); see('crest_frac', A.crest_frac[q], 0.5 - a * k / Math.PI);
    }
    disp.checked = false;
    for (let m = 0; m < nf; m++) {
        freq.value = F.f_hz[m]; see('c_free', F.c[i * nf + m], P.f() * lambda.value / P.P);
    }
}
for (let m = 0; m < nf; m++) {
    assert.strictEqual(F.f_hz[m], Number((0.1 + m / 100).toFixed(2)));
    see('omega_free', F.omega[m], 2 * Math.PI * F.f_hz[m]); see('T_free', F.T[m], 1 / F.f_hz[m]);
}
/* the sine table: the position of every parcel comes from it */
const T = read('phase.bin');
assert.strictEqual(T.sin.length, 3601); assert.strictEqual(T.cos.length, 3601);
for (let i = 0; i <= 3600; i++) {
    const th = 2 * Math.PI * i / 3600;
    assert.strictEqual(Number.isFinite(T.sin[i]) && Number.isFinite(T.cos[i]) && Number.isFinite(T.theta[i]), true, 'phase table: not a number at ' + i);
    const e = Math.max(Math.abs(T.theta[i] - th), Math.abs(T.sin[i] - Math.sin(th)), Math.abs(T.cos[i] - Math.cos(th)));
    if (e > (worst.phase || 0)) worst.phase = e;
    n += 3;
}
console.log('values compared', n); console.log('largest relative difference', worst);
const max = Math.max(...Object.values(worst));
console.log('largest of all', max);
assert(max < 1e-14, 'stored data and the formulas differ');
console.log('PASS');
