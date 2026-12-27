/* The stored path of a wired page, tested as the reader runs it: the page as it is, reading a local build of its files.
     node tools/sims/test_played.cjs <name> <folder of the stored files>
   The page picks rows and columns out of the files by the sheet; the data panel's Check recomputes each quantity from the
   formula and the controls. At the defaults, every corner of the controls and seeded random positions, the two must agree by
   the panel's own rule. A broken lookup (a wrong row, column or file) makes them differ; so does a number that is not one.
   The other test of each figure compares the files with the formulas without the page's lookup; this one includes it.
   Prints one JSON line last; exit 1 with the first failing cases. */
'use strict';
const fs = require('fs'), path = require('path'), http = require('http'), crypto = require('crypto');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..'), PUB = path.join(ROOT, 'public');
const [name, dir] = process.argv.slice(2), RANDOM = 60;
const sheet = JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/sims', name + '.play.json'), 'utf8'));
const pageUrl = '/' + sheet.page.replace(/^public\//, '');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };

/* the page's own list of generations, with the hashes of the local files in place of the stored run's */
function generations() {
    const g = JSON.parse(fs.readFileSync(path.join(PUB, 'data/sims/generations.json'), 'utf8'));
    for (const e of g.generations.filter(x => x.sim === sheet.sim))
        for (const [n, v] of Object.entries(e.files)) if (fs.existsSync(path.join(dir, n))) { const b = fs.readFileSync(path.join(dir, n)); v.sha256 = crypto.createHash('sha256').update(b).digest('hex'); v.bytes = b.length; }
    return JSON.stringify(g);
}
const server = http.createServer((q, r) => {
    try {
        const u = decodeURIComponent(q.url.split('?')[0]);
        const body = u === '/data/sims/generations.json' ? generations()
            : fs.readFileSync(u.startsWith('/r2/') || u.startsWith('/data/sims/' + sheet.sim + '/') ? path.join(dir, path.basename(u)) : path.join(PUB, path.normalize(u)));
        r.writeHead(200, { 'content-type': TYPES[path.extname(u)] || 'application/octet-stream' }); r.end(body);
    } catch (e) { r.writeHead(404); r.end(); }
});

function cases() {
    const c = sheet.controls, out = [null];
    for (let m = 0; m < (1 << c.length); m++) out.push(c.map((k, i) => (m >> i) & 1 ? (k.values ? k.values[k.values.length - 1] : k.max) : (k.values ? k.values[0] : k.min)));
    let seed = 20261227; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
    for (let n = 0; n < RANDOM; n++) out.push(c.map(k => k.values ? k.values[Math.floor(rnd() * k.values.length)] : Math.round((k.min + k.step * Math.floor(rnd() * (Math.round((k.max - k.min) / k.step) + 1))) * 1e6) / 1e6));
    return out;
}

async function at(page, values) {
    return page.evaluate(async ({ values, ids, clicks, firsts }) => {
        const inputs = ids.map(id => document.getElementById(id));
        const move = () => inputs.forEach((e, i) => { if (e && !clicks[i]) e.dispatchEvent(new Event('input', { bubbles: true })); });
        inputs.forEach((e, i) => {
            if (clicks[i]) document.querySelector(clicks[i].replace('{v}', values ? values[i] : firsts[i])).click();
            else if (e) e.value = values ? values[i] : e.defaultValue;
        }); move();
        for (let n = 0; !Sim.play.ready(); n++) {
            if (n > 2000) return { error: 'the stored files did not load: ' + (document.querySelector('.simdata-fail') || {}).textContent };
            Sim.play.ready(function () {}); await new Promise(ok => setTimeout(ok, 5));
        }
        move();
        await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
        /* from here without a pause: all numbers belong to one frame */
        const ds = Sim.data.ds, bad = [], seen = {};
        for (const n in Sim.data.check) {
            const v = ds.vars[n]; if (!v || v.data === undefined) continue;
            const array = typeof v.data === 'object', len = array ? v.data.length : 1, step = Math.max(1, Math.floor(len / 40));
            for (let k = 0; k < len + step - 1; k += step) {
                const i = Math.min(k, len - 1);
                let r; try { r = Sim.data.check[n](array ? i : 0); } catch (e) { bad.push([n, i, String(e)]); break; }
                if (!r) continue;
                const s = array ? v.data[i] : ds.get(n), x = r.value, type = ds.dtype(n);
                let ok;
                if (typeof s !== 'number' || typeof x !== 'number') ok = String(s) === String(x);
                else if (!isFinite(x)) ok = true;   /* the formula has no value here (not applicable) */
                else if (!isFinite(s)) ok = false;
                else { const scale = Math.max(Math.abs(s), Math.abs(x), 1e-12); ok = Math.abs(s - x) <= (type === 'float32' ? 2e-6 : 1e-9) * scale + (type === 'float32' ? 1e-7 : 1e-12) + (r.tol || 0); }
                seen[n] = (seen[n] || 0) + 1;
                if (!ok) { bad.push([n, i, s, x]); break; }
            }
        }
        return { bad, seen };
    }, { values, ids: sheet.controls.map(c => c.input), clicks: sheet.controls.map(c => c.click || null), firsts: sheet.controls.map(c => c.values && c.values[0]) });
}

server.listen(0, '127.0.0.1', async () => {
    const browser = await chromium.launch(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {});
    const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } }), errors = [];
    page.on('pageerror', e => errors.push(e.message)); page.on('console', m => m.type() === 'error' && errors.push(m.text()));
    await page.goto('http://127.0.0.1:' + server.address().port + encodeURI(pageUrl), { waitUntil: 'load' });
    let compared = 0, positions = 0; const failed = [], quantities = new Set();
    for (const values of cases()) {
        const r = await at(page, values), where = JSON.stringify(values);
        if (r.error) { failed.push(where + ': ' + r.error); break; }
        for (const [n, c] of Object.entries(r.seen)) { compared += c; quantities.add(n); }
        if (!Object.keys(r.seen).length) failed.push(where + ': nothing to compare');
        for (const b of r.bad) failed.push(where + ': ' + b.join(' '));
        positions++;
        if (failed.length > 8) break;
    }
    failed.push(...errors.slice(0, 3));
    await browser.close(); server.close();
    failed.slice(0, 8).forEach(f => console.log(f));
    console.log(JSON.stringify({ name, positions, quantities: quantities.size, numbers_compared: compared, failures: failed.length }));
    process.exit(failed.length ? 1 : 0);
});
