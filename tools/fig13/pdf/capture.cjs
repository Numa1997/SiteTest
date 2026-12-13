// Fig. 13 PDF, step 1: stills of the thirteen live films, captures of the five stations and the three older film pages,
// and the three subpages printed as PDFs. Reads the LIVE site (no simulation, no rendering of films: a live film draws the
// frame it is asked for, exactly as the films panel does when one scrubs).
// Usage: node tools/fig13/pdf/capture.cjs https://phyeinusul.com <out-dir>
// Writes <out>/live/<part>-<k>.jpg, <out>/stations/<id>-<k>.jpg, <out>/subpages/<name>.pdf and <out>/capture.json.
// Every item is tried on its own; a failure is written to capture.json and the run goes on (the PDF says what is missing).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const BASE = process.argv[2].replace(/\/$/, ''), OUT = process.argv[3];
for (const d of ['live', 'stations', 'subpages']) fs.mkdirSync(path.join(OUT, d), { recursive: true });
const FPS = 30;                                    // fig13/gallery.html: every live film is drawn at 30 frames a second
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
const nStills = s => s < 60 ? 8 : s < 150 ? 12 : s < 300 ? 16 : 20;   // enough stills to follow the film: more for longer films
const result = { base: BASE, live: [], stations: [], subpages: [], errors: [] };
const wait = ms => new Promise(r => setTimeout(r, ms));

async function liveFilms(browser) {
    const p0 = await browser.newPage();
    await p0.goto(BASE + '/simulations/fig13/gallery.html', { waitUntil: 'domcontentloaded' });
    const PARTS = await p0.evaluate(() => PARTS); await p0.close();          // the gallery's own list: [src, title, W, H]
    for (let i = 0; i < PARTS.length; i++) {
        const [src, title, W, H] = PARTS[i], part = i + 1;
        if (src.startsWith('watch-wall')) { result.live.push({ part, src, title, W, H, recorded: true }); continue; }   // films 14, 15: MP4, see stills.py
        const t0 = Date.now(); let page;
        try {
            page = await browser.newPage({ viewport: { width: W, height: H } });
            await page.goto(`${BASE}/simulations/fig13/${src}${src.includes('?') ? '&' : '?'}film=1&theme=dark&dpr=1`, { waitUntil: 'load', timeout: 120000 });
            await page.waitForFunction(() => window.__ready && window.FILM && window.renderFrame, null, { timeout: 120000 });
            await page.evaluate(() => document.fonts.ready);
            const live = src.startsWith('live-catch');     // the catch integrates as its clock runs: its frames are drawn in order
            let total = await page.evaluate(() => FILM.frames());
            if (live) {                                    // run the clock to the end once; the film learns its length as it goes
                for (let f = 0; f < 20000; f += 30) {
                    total = await page.evaluate(f => { for (let k = f; k < f + 30; k++) renderFrame(k); return FILM.frames(); }, f);
                    if (f + 30 >= total) break;
                }
                await page.reload({ waitUntil: 'load' }); await page.waitForFunction(() => window.__ready && window.FILM && window.renderFrame);
            }
            const n = nStills(total / FPS), stills = [];
            let drawn = 0;
            for (let k = 0; k < n; k++) {
                const f = Math.min(total - 1, Math.round((k + 0.5) / n * total));
                if (live) { await page.evaluate(([a, b]) => { for (let q = a; q <= b; q++) renderFrame(q); }, [drawn, f]); drawn = f + 1; }
                else await page.evaluate(f => renderFrame(f), f);
                await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
                const file = `live/${part}-${String(k).padStart(2, '0')}.jpg`;
                await page.screenshot({ path: path.join(OUT, file), type: 'jpeg', quality: 88 });
                stills.push({ f, t: f / FPS, file });
            }
            result.live.push({ part, src, title, W, H, frames: total, seconds: total / FPS, stills });
            log('film', part, title, (total / FPS).toFixed(1) + ' s', n + ' stills', ((Date.now() - t0) / 1000).toFixed(0) + ' s');
        } catch (e) { result.errors.push({ item: 'film ' + part, error: String(e).slice(0, 400) }); log('FAIL film', part, String(e).slice(0, 200)); }
        if (page) await page.close();
    }
}

async function shot(page, id, k, what, list) {
    const file = `stations/${id}-${k}.jpg`;
    await page.screenshot({ path: path.join(OUT, file), type: 'jpeg', quality: 88, fullPage: false });
    list.push({ file, what });
}

// each station in a few states that show what its controls do; `what` is the caption under each capture
const STATIONS = [
    { id: 'shapes', url: '/simulations/fig13/shapes.html?embed=1', vp: [1000, 900], run: async (p, s) => {
        await p.waitForTimeout(9000); await shot(p, 'shapes', 0, 'equal rods: mass ratio μ = 1, length ratio λ = 1', s);
        const press = async (id, key, n) => { await p.focus('#' + id); for (let i = 0; i < n; i++) { await p.keyboard.press(key); await p.waitForTimeout(150); } await p.waitForTimeout(5000); };
        await press('mu', 'ArrowLeft', 8); await shot(p, 'shapes', 1, 'light lower rod: μ = 1/4, λ = 1', s);
        await press('mu', 'ArrowRight', 16); await shot(p, 'shapes', 2, 'heavy lower rod: μ = 4, λ = 1', s);
        await press('mu', 'ArrowLeft', 8); await press('lam', 'ArrowLeft', 8); await shot(p, 'shapes', 3, 'short lower rod: μ = 1, λ = 1/4', s);
        await press('lam', 'ArrowRight', 16); await shot(p, 'shapes', 4, 'long lower rod: μ = 1, λ = 4', s);
    } },
    { id: 'butterfly', url: '/simulations/butterfly-dashboard.html?embed=1', vp: [1100, 1000], run: async (p, s) => {
        await p.waitForTimeout(6000); await shot(p, 'butterfly', 0, 'a wheel: the point, its height and its sideways position against time', s);
        await p.click('#sc-bfly'); await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(9000); await shot(p, 'butterfly', 1, 'the butterfly pendulum, the paper unturned (φ = 0°)', s);
        await p.click('#ph-hand');
        for (const [k, v] of [[2, 45], [3, 90]]) {
            await p.$eval('#phi', (el, v) => { el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true })); }, v);
            await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(3000); await shot(p, 'butterfly', k, `the paper turned by hand, φ = ${v}°`, s);
        }
    } },
    { id: 'hunt', url: '/simulations/flower-hunt.html?embed=1', vp: [1100, 900], run: async (p, s) => {
        await p.waitForTimeout(8000); await shot(p, 'hunt', 0, 'the garden of closed drawings and the bench, as the station opens', s);
        await p.evaluate(() => { const h = Array.from(document.querySelectorAll('h2, h3')).find(x => /bench/i.test(x.textContent)); if (h) window.scrollTo(0, h.getBoundingClientRect().top + scrollY - 10); }); await p.waitForTimeout(12000);
        await shot(p, 'hunt', 1, 'the bench after 20 s: the tip path as a long exposure', s);
    } },
    { id: 'catch', url: '/simulations/fig13/live-catch.html', vp: [540, 960], dpr: 2, run: async (p, s) => {
        await p.waitForTimeout(5000); await shot(p, 'catch', 0, 'free: the pendulum tumbles in chaos, motor off', s);
        await p.click('#bCatch').catch(() => {}); await p.waitForTimeout(10000); await shot(p, 'catch', 1, 'after “catch” is pressed: the motor at the top pin steers', s);
        await p.waitForTimeout(20000); await shot(p, 'catch', 2, '30 s later', s);
    } },
    { id: 'eye-live', url: '/simulations/fig13/eye-live.html?embed=1', vp: [1000, 900], run: async (p, s) => {
        await p.waitForFunction(() => typeof tEnd !== 'undefined' && tEnd > 0, null, { timeout: 120000 }); await p.waitForTimeout(2000);
        let k = 0;
        for (const t of [1, 10, 100, 958, 3900]) {
            await p.evaluate(t => { tp = Math.min(t, tEnd); }, t); await p.waitForTimeout(2500);
            await shot(p, 'eye-live', k++, `the recording at ${t} s of pendulum time`, s);
        }
    } },
    // the three older film pages the butterfly dashboard still links to: one capture each
    { id: 'old-film', url: '/simulations/fig13/film.html', vp: [540, 960], dpr: 2, run: async (p, s) => { await p.waitForTimeout(12000); await shot(p, 'old-film', 0, 'film.html after 12 s', s); } },
    { id: 'old-construction', url: '/simulations/fig13/construction.html', vp: [540, 960], dpr: 2, run: async (p, s) => { await p.waitForTimeout(12000); await shot(p, 'old-construction', 0, 'construction.html after 12 s', s); } },
    { id: 'old-catch', url: '/simulations/fig13/catch.html', vp: [540, 960], dpr: 2, run: async (p, s) => { await p.waitForTimeout(12000); await shot(p, 'old-catch', 0, 'catch.html after 12 s', s); } },
];

async function stations(browser) {
    for (const st of STATIONS) {
        const s = [], t0 = Date.now(); let page;
        try {
            page = await browser.newPage({ viewport: { width: st.vp[0], height: st.vp[1] }, deviceScaleFactor: st.dpr || 1 });
            await page.goto(BASE + st.url, { waitUntil: 'load', timeout: 120000 });
            await st.run(page, s);
            result.stations.push({ id: st.id, url: BASE + st.url.replace(/[?&]embed=1/, ''), shots: s });
            log('station', st.id, s.length + ' captures', ((Date.now() - t0) / 1000).toFixed(0) + ' s');
        } catch (e) { result.stations.push({ id: st.id, url: BASE + st.url, shots: s }); result.errors.push({ item: 'station ' + st.id, error: String(e).slice(0, 400) }); log('FAIL station', st.id, String(e).slice(0, 200)); }
        if (page) await page.close();
    }
}

// the subpages keep their own lecture notes: printed whole, after their live pictures have run for a while
const SUBPAGES = [['butterfly-dashboard', 'The wave and the circle: the butterfly dashboard'], ['flower-hunt', 'The hunt for periodic orbits'], ['butterfly-catch', 'Catching the butterfly']];
async function subpages(browser) {
    for (const [name, title] of SUBPAGES) {
        let page;
        try {
            page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
            await page.goto(`${BASE}/simulations/${name}.html`, { waitUntil: 'load', timeout: 120000 });
            await page.evaluate(() => window.dispatchEvent(new Event('beforeprint')));
            await page.waitForFunction(() => !document.querySelector('.paper') || document.querySelector('.paper.is-typeset'), null, { timeout: 60000 });
            await page.waitForTimeout(12000);
            // a canvas (WebGL above all) or an embedded live page prints blank or black: photograph each on screen, put the photograph in its place
            let snaps = 0;
            for (const h of await page.$$('canvas, iframe')) {
                if (await h.evaluate(e => e.tagName === 'IFRAME')) {   // a lazy embedded page loads once it is on screen
                    await h.evaluate(e => { e.loading = 'eager'; e.scrollIntoView({ block: 'center' }); }); await page.waitForTimeout(8000);
                }
                const box = await h.boundingBox().catch(() => null);
                if (!box || box.width < 20 || box.height < 20) continue;
                const buf = await h.screenshot({ type: 'jpeg', quality: 85 }).catch(() => null);
                if (!buf) continue;
                await h.evaluate((c, src) => {
                    const r = c.getBoundingClientRect(), img = document.createElement('img');
                    img.src = src; img.className = c.className; img.style.cssText = c.style.cssText;
                    img.style.width = r.width + 'px'; img.style.height = 'auto'; img.style.maxWidth = '100%'; img.style.display = 'block';
                    img.style.maxHeight = '235mm'; img.style.objectFit = 'contain'; img.style.breakInside = 'avoid'; img.style.margin = '0 auto';
                    img.style.position = 'static';
                    // boxes sized by script for the live picture would stay tall and dark on paper: let them follow the photograph
                    for (let a = c.parentElement; a && a !== document.body; a = a.parentElement) { a.style.height = 'auto'; a.style.minHeight = '0'; }
                    c.replaceWith(img);
                }, 'data:image/jpeg;base64,' + buf.toString('base64'));
                snaps++;
            }
            await page.waitForFunction(() => Array.from(document.images).every(i => i.complete), null, { timeout: 30000 }).catch(() => {});
            await page.addStyleTag({ content: '.skip-link, .sim-nav, .fold-tools { display: none !important; }' });
            await page.emulateMedia({ media: 'print' });
            const file = `subpages/${name}.pdf`;
            await page.pdf({ path: path.join(OUT, file), format: 'A4', printBackground: true, margin: { top: '14mm', bottom: '18mm', left: '12mm', right: '12mm' } });
            const counts = await page.evaluate(() => ({ katex: document.querySelectorAll('.katex').length, errors: document.querySelectorAll('.katex-error').length }));
            counts.canvasPhotos = snaps;
            result.subpages.push({ name, title, url: `${BASE}/simulations/${name}.html`, file, ...counts });
            log('subpage', name, JSON.stringify(counts));
        } catch (e) { result.errors.push({ item: 'subpage ' + name, error: String(e).slice(0, 400) }); log('FAIL subpage', name, String(e).slice(0, 200)); }
        if (page) await page.close();
    }
}

(async () => {
    const browser = await chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-gl=swiftshader', '--ignore-gpu-blocklist'] });
    const only = process.argv[4];
    if (!only || only === 'films') await liveFilms(browser);
    if (!only || only === 'stations') await stations(browser);
    if (!only || only === 'subpages') await subpages(browser);
    await browser.close();
    fs.writeFileSync(path.join(OUT, 'capture.json'), JSON.stringify(result, null, 1));
    log('done', result.errors.length + ' errors');
})();
