// Fig. 5: every stored number against the formulas the page computes in the browser, over the whole grid.
// The page's own k(), f(), a() are cut out of water-wave.html and evaluated here, so the comparison cannot drift from the page.
// Usage: node tools/sims/test_water_wave.cjs <folder with common.bin, amp.bin, free.bin>
'use strict';
const fs = require('fs'), path = require('path'), assert = require('assert'), crypto = require('crypto');
const dir = process.argv[2];
const html = fs.readFileSync(path.join(__dirname, '../../public/simulations/water-wave.html'), 'utf8');
const cut = re => { const m = html.match(re); assert(m, 'page line not found: ' + re); return m[0]; };
const src = [cut(/var WORLD_W = 800, DZ = 56, PX_PER_M = 100, G = 9\.81;/), cut(/function k\(\) \{[^\n]*\}/),
    cut(/function f\(\) \{[\s\S]*?\n {8}\}/), cut(/function a\(\) \{[^\n]*\}/)].join('\n');
const page = new Function('lambda', 'freq', 'amp', 'dispBox', src + '\nreturn { k: k, f: f, a: a, DZ: DZ, P: PX_PER_M, G: G };');
const lambda = { value: 0 }, freq = { value: 0 }, amp = { value: 0 }, disp = { checked: true };
const P = page(lambda, freq, amp, disp);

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
console.log('values compared', n); console.log('largest relative difference', worst);
const max = Math.max(...Object.values(worst));
console.log('largest of all', max);
assert(max < 1e-14, 'stored data and page formulas differ');
console.log('PASS');
