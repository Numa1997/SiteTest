/* The test of a wired page: the page before wiring (which computes) against the page after (which looks up stored values).
     node tools/sims/wire_test.cjs <name> <page before.html> [--data <folder of the stored files> | --origin <live site>]
   Every control at both ends (all corners), the defaults and 300 seeded random positions: the numbers the page stores and the
   texts it shows must agree within the sheet's tolerance; the pictures at the defaults must agree; no console errors; the data
   finder's row for the defaults must equal the page's numbers. Prints one JSON line last; exit 1 with the failing case. */
'use strict';
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('playwright');
const ROOT = path.resolve(__dirname, '../..'), PUB = path.join(ROOT, 'public');
const [name, oldPage, ...rest] = process.argv.slice(2);
const opt = {}; for (let i = 0; i < rest.length; i += 2) opt[rest[i].slice(2)] = rest[i + 1];
const sheet = JSON.parse(fs.readFileSync(path.join(ROOT, 'tools/sims', name + '.play.json'), 'utf8')), cmp = sheet.compare;
const pageUrl = '/' + sheet.page.replace(/^public\//, '');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };

/* the page before wiring is served under the same address on a port of its own: a page may act on its file name */
function serve(before) {
    return new Promise(ok => {
        const s = http.createServer(async (q, r) => {
            const u = decodeURIComponent(q.url.split('?')[0]);
            try {
                let body;
                if (u.startsWith('/r2/')) {
                    if (opt.data) body = fs.readFileSync(path.join(opt.data, path.basename(u)));
                    else { const x = await fetch(opt.origin + u); if (!x.ok) throw new Error(x.status); body = Buffer.from(await x.arrayBuffer()); }
                } else body = fs.readFileSync(before && u === decodeURIComponent(pageUrl) ? oldPage : path.join(PUB, path.normalize(u)));
                r.writeHead(200, { 'content-type': TYPES[path.extname(u)] || 'application/octet-stream' }); r.end(body);
            } catch (e) { r.writeHead(404); r.end(); }
        });
        s.listen(0, '127.0.0.1', () => ok(s));
    });
}
function fail(why) { console.log(why); process.exit(1); }

function cases() {
    const c = sheet.controls, base = null, out = [base];
    for (let m = 0; m < (1 << c.length); m++) out.push(c.map((k, i) => (m >> i) & 1 ? (k.values ? k.values[k.values.length - 1] : k.max) : (k.values ? k.values[0] : k.min)));
    let seed = 20261226; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
    for (let n = 0; n < 300; n++) out.push(c.map(k => k.values ? k.values[Math.floor(rnd() * k.values.length)] : Math.round((k.min + k.step * Math.floor(rnd() * (Math.round((k.max - k.min) / k.step) + 1))) * 1e6) / 1e6));
    return out;
}

async function at(page, values, wired) {
    return page.evaluate(async ({ values, ids, clicks, firsts, texts, skip, wired }) => {
        const inputs = ids.map(id => document.getElementById(id));
        /* a control with a "click" selector is chosen by a button the page had before wiring too (Fig. 8's shapes) */
        const move = () => inputs.forEach((e, i) => { if (!clicks[i]) e.dispatchEvent(new Event('input', { bubbles: true })); });
        inputs.forEach((e, i) => {
            if (clicks[i]) document.querySelector(clicks[i].replace('{v}', values ? values[i] : firsts[i])).click();
            else e.value = values ? values[i] : e.defaultValue;
        }); move();
        if (wired) {
            for (let n = 0; !Sim.play.ready(); n++) {
                if (n > 2000) return { error: 'the stored files did not load: ' + (document.querySelector('.simdata-fail') || {}).textContent };
                Sim.play.ready(function () {}); await new Promise(ok => setTimeout(ok, 5));
            }
            move();
        }
        /* a page that draws in its clock has drawn the new position two frames later */
        await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
        const out = {}, vars = Sim.data.ds.vars;
        for (const k in vars) if (!skip.includes(k) && !k.startsWith('cv_') && vars[k].data !== undefined) out[k] = Array.from(typeof vars[k].data === 'object' ? vars[k].data : [vars[k].data]);
        texts.forEach(id => { out['text:' + id] = [document.getElementById(id).textContent]; });
        return { out };
    }, { values, ids: sheet.controls.map(c => c.input), clicks: sheet.controls.map(c => c.click || null), firsts: sheet.controls.map(c => c.values && c.values[0]), texts: cmp.text, skip: cmp.skip, wired });
}

(async () => {
    const server = await serve(false), base = 'http://127.0.0.1:' + server.address().port;
    const older = await serve(true), baseOld = 'http://127.0.0.1:' + older.address().port;
    const browser = await chromium.launch(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {});
    const errors = [], open = async (url, log) => {
        const p = await browser.newPage({ viewport: { width: 1600, height: 1000 }, reducedMotion: 'reduce' });
        if (log) { p.on('pageerror', e => errors.push(e.message)); p.on('console', m => m.type() === 'error' && errors.push(m.text())); }
        await p.goto(url, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready);
        return p;
    };
    const before = await open(baseOld + pageUrl, false), after = await open(base + pageUrl, true);

    const shot = async p => { const out = []; for (const sel of cmp.picture instanceof Array ? cmp.picture : [cmp.picture]) out.push((await p.locator(sel).screenshot()).toString('base64')); return out; };
    for (const [p, w] of [[before, false], [after, true]]) { const r = await at(p, null, w); if (r.error) fail(r.error); }
    const a = await shot(before), b = await shot(after);

    /* the data panel as it opens, before any control is touched: every row the old page shows must read the same */
    const panel = async url => {
        const p = await open(url, false); await p.waitForTimeout(3000);
        /* opening, the panel may narrow a paused figure after painting its words: one slider event paints them again */
        await p.evaluate(id => document.getElementById(id).dispatchEvent(new Event('input', { bubbles: true })), sheet.controls.find(c => !c.click).input); await p.waitForTimeout(1500);
        const rows = await p.$$eval('.dp-tbl tr', t => t.map(r => { const s = r.querySelector('.c-sym'), v = r.querySelector('.c-val'); return s && v ? [s.textContent.trim(), v.textContent.trim()] : null; }).filter(Boolean));
        await p.close(); return rows;
    };
    const shown = await panel(baseOld + pageUrl), now = await panel(base + pageUrl);
    const moving = /^(t|wall|fps|phase|frames|frame rate|Δt)$|clock/;
    for (const [sym, v] of shown) if (!moving.test(sym) && !now.some(r => r[0] === sym && r[1] === v)) fail('the data panel as it opens shows ' + sym + ' = ' + v + ' on the old page, not on the new one');
    let pixels = 0;
    for (let i = 0; i < a.length; i++) pixels = Math.max(pixels, await before.evaluate(async ([x, y]) => {
        const load = s => new Promise(ok => { const im = new Image(); im.onload = () => ok(im); im.src = 'data:image/png;base64,' + s; });
        const [p, q] = [await load(x), await load(y)];
        if (p.width !== q.width || p.height !== q.height) return 1;
        const data = im => { const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const g = c.getContext('2d'); g.drawImage(im, 0, 0); return g.getImageData(0, 0, im.width, im.height).data; };
        const m = data(p), n = data(q); let d = 0;
        for (let k = 0; k < m.length; k += 4) if (Math.abs(m[k] - n[k]) + Math.abs(m[k + 1] - n[k + 1]) + Math.abs(m[k + 2] - n[k + 2]) > 24) d++;
        return d / (m.length / 4);
    }, [a[i], b[i]]));
    if (pixels > cmp.pixels) fail('the picture at the defaults differs in ' + (100 * pixels).toFixed(3) + ' % of its pixels');

    let numbers = 0, largest = 0;
    const list = cases();
    for (const values of list) {
        const x = await at(before, values, false), y = await at(after, values, true), where = JSON.stringify(values);
        if (y.error) fail(where + ': ' + y.error);
        for (const k in x.out) {
            const p = x.out[k], q = y.out[k];
            if (!q || p.length !== q.length) fail(where + ': ' + k + ' is missing or has another length');
            for (let i = 0; i < p.length; i++) {
                numbers++;
                /* the angle of a coefficient that is zero is rounding noise: cmp.phase_of names its amplitude, compared itself */
                const amp = (cmp.phase_of || {})[k];
                if (amp && Math.abs(x.out[amp][i]) < 1e-12 && Math.abs(y.out[amp][i]) < 1e-12) continue;
                if (typeof p[i] !== 'number') { if (p[i] !== q[i]) fail(where + ': ' + k + ' was "' + p[i] + '", now "' + q[i] + '"'); continue; }
                if (Number.isNaN(p[i]) && Number.isNaN(q[i])) continue;
                const d = Math.abs(p[i] - q[i]);
                if (!(d <= cmp.tolerance * Math.max(1, Math.abs(p[i])))) fail(where + ': ' + k + '[' + i + '] was ' + p[i] + ', now ' + q[i]);
                largest = Math.max(largest, d);
            }
        }
    }
    if (sheet.finder) {
        await at(after, null, true);
        await after.click('.finder__bar button:nth-child(2)');
        await after.click('.finder__bar button:nth-child(1)');
        await after.waitForFunction(() => !document.querySelector('.finder__bar button:nth-child(3)').disabled);
        await after.click('.finder__bar button:nth-child(3)');
        await after.waitForSelector('.finder__table tbody tr');
        const row = await after.$$eval('.finder__table tbody tr', rows => rows.map(r => Array.from(r.cells, c => c.textContent)));
        const want = await after.evaluate(({ cols, ids }) => cols.filter(c => (c.op || 'lookup') === 'lookup').map(c => ({ i: ids.length + cols.indexOf(c), v: Sim.play.get(c.of).toFixed(c.digits) })), { cols: sheet.finder.columns, ids: sheet.controls.map(c => c.input) });
        if (row.length !== 1 || want.some(w => row[0][w.i] !== w.v)) fail('the data finder\'s row for the defaults is not the page\'s: ' + JSON.stringify(row));
    }
    if (errors.length) fail('console errors: ' + errors.slice(0, 3).join(' | '));
    await browser.close(); server.close(); older.close();
    console.log(JSON.stringify({ positions: list.length, numbers: numbers, largest_difference: largest, pixels_differing: pixels, console_errors: 0 }));
})().catch(e => fail('the test did not run: ' + e.message));
