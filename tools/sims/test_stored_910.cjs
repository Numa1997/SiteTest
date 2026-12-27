// Figs. 9 and 10, the stored path as the reader runs it, on a local build of the files: the data panel fills with no click while the
// page waits for its data, its books balance, its Check of x and v against the browser's own RK4 agrees, a failed file can be
// fetched again by pressing Solve, and Fig. 9's eigenvalues satisfy their cubic.
// The four built-in curves of Fig. 10 are read from their stored runs, and a changed curve is solved in the browser.
//   python3 tools/sims/driven_oscillator.py <dir9> && WT_CTRL=0,15 python3 tools/sims/wind_turbine.py <dir10>
//   python3 tools/sims/wind_turbine_curves.py <dirC> && node tools/sims/test_stored_910.cjs <dir9> <dir10> <dirC>
'use strict';
const fs = require('fs'), path = require('path'), http = require('http'), crypto = require('crypto'), assert = require('assert');
const { chromium } = require('playwright');
const PUB = path.resolve(__dirname, '../../public');
const DIRS = { driven_oscillator: process.argv[2], wind_turbine: process.argv[3], wind_turbine_curves: process.argv[4] };
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
const g = JSON.parse(fs.readFileSync(path.join(PUB, 'data/sims/generations.json'), 'utf8')), cache = {};
const read = f => cache[f] || (cache[f] = fs.readFileSync(f));
if (!g.generations.some(e => e.sim === 'wind_turbine_curves')) {   // before the first Kaggle run: an entry of the same form
    const e = JSON.parse(JSON.stringify(g.generations.filter(e => e.sim === 'wind_turbine').pop()));
    Object.assign(e, { sim: 'wind_turbine_curves', job: 'wind_turbine_curves', index: 'wind_turbine_curves/local/index-wind_turbine_curves.json', files: {} });
    if (e.run) e.run = 'local';
    for (const n of fs.readdirSync(DIRS.wind_turbine_curves)) e.files[n] = {};
    g.generations.push(e);
}
for (const e of g.generations) for (const [n, v] of Object.entries(e.files)) {
    const f = DIRS[e.sim] && path.join(DIRS[e.sim], n);
    if (f && fs.existsSync(f)) { v.sha256 = crypto.createHash('sha256').update(read(f)).digest('hex'); v.bytes = read(f).length; }
}
let missing = null;   // a file name that answers 404 while set
const server = http.createServer((q, r) => {
    const u = decodeURIComponent(q.url.split('?')[0]), m = /\/sims\/([a-z_]+)\//.exec(u), name = path.basename(u);
    if (u === '/data/sims/generations.json') { r.writeHead(200); return r.end(JSON.stringify(g)); }
    const local = m && DIRS[m[1]] && path.join(DIRS[m[1]], name);
    const f = local && fs.existsSync(local) ? local : path.join(PUB, path.normalize(u));
    const slow = local && !q.headers.range ? 1500 : 0;
    setTimeout(() => {
        if (name === missing || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
        const b = read(f), range = /bytes=(\d+)-(\d+)/.exec(q.headers.range || '');
        if (range) { r.writeHead(206); return r.end(b.subarray(+range[1], +range[2] + 1)); }
        r.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(b);
    }, slow);
});
const solved = page => page.waitForFunction(() => window.Sim && Sim.data && Sim.data.ds.get('run') && !Sim.data.ds.get('stale') && Sim.data.playing(), null, { timeout: 60000 });
const panel = page => page.evaluate(() => {
    const p = document.querySelector('.dp');
    return { bad: p.querySelectorAll('.dp-chk.is-bad, .dp-book__v.is-bad').length, books: p.querySelector('[data-books]').textContent, empty: /NaN s|simulation is paused/.test(p.textContent), why: (p.textContent.match(/.{80}(NaN s|simulation is paused).{40}/) || [''])[0] };
});
const press = (page, values) => page.evaluate(values => {
    for (const k in values) { const i = document.getElementById(k); i.value = values[k]; i.dispatchEvent(new Event('input', { bubbles: true })); }
    document.getElementById('solve').click();
}, values);

server.listen(0, '127.0.0.1', async () => {
    const browser = await chromium.launch(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {});
    const base = 'http://127.0.0.1:' + server.address().port + '/simulations/';
    const open = async name => {
        const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } }), errors = [];
        page.on('pageerror', e => errors.push(e.message));
        await page.goto(base + name + '.html'); await solved(page); await page.waitForTimeout(2500);
        return { page, errors };
    };
    try {
        for (const name of ['driven-oscillator', 'wind-turbine']) {
            const { page, errors } = await open(name), p = await panel(page);
            assert.ok(!p.empty, name + ': the panel did not fill by itself: ' + p.why);
            assert.strictEqual(p.bad, 0, name + ': ' + p.books);
            if (name === 'driven-oscillator') {
                for (const s of [{}, { kspring: 48.77, zeta: 0.61, Kp: 0, Ki: 52.5, Kd: 5.1 }, { kspring: 3.8, zeta: 0.86, F0: 0.9, fd: 1.41, r: 0.36, Kp: 7, Ki: 37, Kd: 10 }]) {
                    await press(page, s); await solved(page);
                    const r = await page.evaluate(() => {
                        const d = Sim.data.ds, re = d.get('lam_re'), im = d.get('lam_im'), M = d.get('m');
                        const a = [d.get('Ki') / M, (d.get('k') + d.get('Kp')) / M, (d.get('c') + d.get('Kd')) / M, 1];
                        let res = 0, check = 0;
                        if (a[0] > 0) for (let i = 0; i < 3; i++) {
                            let z = [1, 0], sum = [0, 0], size = 0;
                            for (let k = 0; k < 4; k++) { sum = [sum[0] + a[k] * z[0], sum[1] + a[k] * z[1]]; size += a[k] * Math.hypot(...z); z = [z[0] * re[i] - z[1] * im[i], z[0] * im[i] + z[1] * re[i]]; }
                            res = Math.max(res, Math.hypot(...sum) / size);
                        }
                        for (const k of ['xs', 'vs']) for (const n of [1, 700, 3000, 6000]) { const c = Sim.data.check[k](n); check = Math.max(check, Math.abs(c.value - d.get(k)[n]) / c.tol); }
                        return { res, check };
                    });
                    assert.ok(r.res < 1e-9, 'eigenvalues miss their cubic by ' + r.res);
                    assert.ok(r.check <= 1, 'x or v is off the RK4 by ' + r.check + ' tolerances');
                }
            } else {
                const bad = await page.evaluate(() => ['K0', 'K_now', 'ebal_now'].filter(k => { const c = Sim.data.check[k] && Sim.data.check[k](); return c && Math.abs(c.value - Sim.data.ds.get(k)) > 1e-6 * Math.abs(c.value) + 1e-9; }));
                assert.deepStrictEqual(bad, [], 'panel checks differ');
            }
            assert.deepStrictEqual(errors, []);
            console.log('PASS ' + name + ': panel, books, checks');
            await page.close();
        }
        /* Fig. 10's curves: each built-in example, under both controllers where it has two, comes from its stored run */
        {
            const { page, errors } = await open('wind-turbine');
            const curveRun = () => page.waitForFunction(() => Sim.data.ds.get('sc_knob') !== 'none' && !Sim.data.ds.get('stale') && Sim.data.playing(), null, { timeout: 60000 });
            const look = () => page.evaluate(() => {
                const d = Sim.data.ds; let off = 0;
                for (const n of [1, 1500, 2600, 4000, 6000]) for (const k of ['om', 'Ictl', 'th', 'Eg', 'sw']) { const c = Sim.data.check[k](n), v = d.get(k)[n]; off = Math.max(off, Math.abs(c.value - v) / (1e-7 * Math.abs(v) + 1e-9)); }
                return { files: d.get('files'), rpm: [d.get('rpm_min'), d.get('rpm_max')], off, balance: d.get('balance') };
            });
            for (const [ex, ctrl, key] of [[0, null, 'ex1_pi'], [0, 'opt', 'ex1_opt'], [1, null, 'ex2_pi'], [1, 'opt', 'ex2_opt'], [2, null, 'ex3_opt'], [2, 'pi', 'ex3_pi'], [3, null, 'ex4_pi']]) {
                if (!ctrl) { await page.selectOption('select[data-cv="shape"]', 'ex:' + ex); await page.click('[data-cv="go"]'); }
                else { await page.click('#ctrl button[data-v="' + ctrl + '"]'); await page.click('#solve'); }
                await page.waitForFunction(f => Sim.data.ds.get('files') === f, 'wtc_' + key + '.bin', { timeout: 60000 }); await curveRun();
                const r = await look();
                assert.ok(r.off <= 1, key + ': a stored sample is off the RK4 in the browser by ' + r.off + ' tolerances');
                assert.ok(r.balance < 1e-6, key + ': balance ' + r.balance);
                await page.waitForTimeout(600);
                assert.strictEqual((await panel(page)).bad, 0, key + ': ' + (await panel(page)).books);
            }
            await page.fill('input[data-cv="T"]', '14'); await page.dispatchEvent('input[data-cv="T"]', 'change'); await page.click('[data-cv="go"]');
            await page.waitForFunction(() => Sim.data.ds.get('sc_T') === 14, null, { timeout: 60000 });
            assert.strictEqual(await page.evaluate(() => Sim.data.ds.get('run') + Sim.data.ds.get('files')), '', 'a changed curve must be solved here');
            assert.deepStrictEqual(errors, []);
            console.log('PASS wind-turbine: the built-in curves are read from their stored runs');
            await page.close();
        }
        /* a failed index: the notice shows, and the next Solve fetches it again and takes the notice away */
        for (const [name, file, change] of [['driven-oscillator', 'g.idx', { kspring: 40 }], ['wind-turbine', 'wt_c15.idx', { v0: 9 }]]) {
            missing = file;
            const page = await browser.newPage({ viewport: { width: 1600, height: 1000 } });
            await page.goto(base + name + '.html');
            await page.waitForSelector('p.simdata-fail', { timeout: 60000 });
            missing = null;
            await press(page, change); await solved(page);
            assert.strictEqual(await page.locator('p.simdata-fail').count(), 0, name + ': the notice stayed');
            console.log('PASS ' + name + ': a failed file is fetched again');
            await page.close();
        }
    } catch (e) { console.log('FAIL ' + e.message); process.exitCode = 1; }
    await browser.close(); server.close();
});
