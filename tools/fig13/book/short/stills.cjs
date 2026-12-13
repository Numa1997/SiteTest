// Three stills of each live Fig. 13 film for the short book, drawn by the film page itself from a local copy of public/
// (no film is rendered again: the page draws the frame it is asked for, as capture.cjs does for the long PDF).
// Usage: node stills.cjs http://127.0.0.1:8765 <out-dir>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const BASE = process.argv[2], OUT = process.argv[3]; fs.mkdirSync(OUT, { recursive: true });
const AT = [0.18, 0.5, 0.82];                       // where in the film, as a share of its length
(async () => {
    const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
    const p0 = await browser.newPage();
    await p0.goto(BASE + '/simulations/fig13/gallery.html', { waitUntil: 'domcontentloaded' });
    const PARTS = await p0.evaluate(() => PARTS); await p0.close();
    const res = [];
    for (let i = 0; i < PARTS.length; i++) {
        const [src, title, W, H] = PARTS[i], part = i + 1;
        if (src.startsWith('watch-wall')) { res.push({ part, src, title, recorded: true }); continue; }
        let page;
        try {
            page = await browser.newPage({ viewport: { width: W, height: H } });
            await page.goto(`${BASE}/simulations/fig13/${src}${src.includes('?') ? '&' : '?'}film=1&theme=dark&dpr=1`, { waitUntil: 'load', timeout: 120000 });
            await page.waitForFunction(() => window.__ready && window.FILM && window.renderFrame, null, { timeout: 120000 });
            await page.evaluate(() => document.fonts.ready);
            const live = src.startsWith('live-catch');
            let total = await page.evaluate(() => FILM.frames()), drawn = 0;
            if (live) {
                for (let f = 0; f < 20000; f += 30) { total = await page.evaluate(f => { for (let k = f; k < f + 30; k++) renderFrame(k); return FILM.frames(); }, f); if (f + 30 >= total) break; }
                await page.reload({ waitUntil: 'load' }); await page.waitForFunction(() => window.__ready && window.FILM && window.renderFrame);
            }
            const stills = [];
            for (let k = 0; k < AT.length; k++) {
                const f = Math.min(total - 1, Math.round(AT[k] * total));
                if (live) { await page.evaluate(([a, b]) => { for (let q = a; q <= b; q++) renderFrame(q); }, [drawn, f]); drawn = f + 1; }
                else await page.evaluate(f => renderFrame(f), f);
                await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
                const file = `${part}-${k}.jpg`;
                await page.screenshot({ path: path.join(OUT, file), type: 'jpeg', quality: 90 });
                stills.push({ f, t: +(f / 30).toFixed(1), file });
            }
            res.push({ part, src, title, W, H, seconds: +(total / 30).toFixed(1), stills });
            console.log('film', part, W + 'x' + H, (total / 30).toFixed(1) + ' s');
        } catch (e) { res.push({ part, src, title, error: String(e).slice(0, 300) }); console.log('FAIL', part, String(e).slice(0, 160)); }
        if (page) await page.close();
    }
    fs.writeFileSync(path.join(OUT, 'stills.json'), JSON.stringify(res, null, 1));
    await browser.close();
})();
