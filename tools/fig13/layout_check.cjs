// Fig. 13 layout checks (3 December 2026, notes/fig13/layout/): run against a served page.
// Usage: node tools/fig13/layout_check.cjs <url> <width>
// 1. all 81 (mu, lam) slider positions load their own picture (decoded, 1280 px wide) and draw their overlay;
// 2. a tap on a written value of a slider's scale moves the slider there; the slider's fill (--p) follows its thumb;
// 3. a pointer sweep across the two ratio figures changes nothing; a slider sweep rewrites the words at most 4 times a second;
// 4. each film chip opens its film in the films panel; 5. no horizontal overflow of the page; no page errors.
const { chromium } = require('playwright');
(async () => {
    const [url, w] = process.argv.slice(2);
    const browser = await chromium.launch();
    const page = await browser.newPage({ viewport: { width: +w, height: 900 } });
    const errors = []; page.on('pageerror', e => errors.push(String(e)));
    await page.goto(url, { waitUntil: 'load' });
    await page.locator('#ratios').scrollIntoViewIfNeeded();
    await page.waitForFunction(() => window.__fig13ratios && window.__fig13ratios.store());
    const res = {};
    // 1. the 81 positions
    let bad = [];
    for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) {
        await page.evaluate(([i, j]) => { __fig13ratios.set('mu', i); __fig13ratios.set('lam', j); }, [i, j]);
        const r = await page.evaluate(async () => {
            const img = document.querySelector('#rat-nat img'); await img.decode().catch(() => {});
            for (let k = 0; k < 100 && img.dataset.map !== __fig13ratios.natName(); k++) await new Promise(r => setTimeout(r, 100));   // fetched from R2, checked, then shown
            await img.decode().catch(() => {});
            return { want: __fig13ratios.natName(), src: img.dataset.map + '.webp', nw: img.naturalWidth, svg: document.querySelector('#rat-nat svg').dataset.drawn };
        });
        if (r.src !== r.want + '.webp' || r.nw !== 1280 || r.svg !== r.want) bad.push([i, j, r]);
    }
    res.positions81 = bad.length ? bad : 'all 81 load their picture and overlay';
    // 2. scale taps and fill
    const scale = [];
    for (const [id, i] of [['rat-mu', 0], ['rat-lam', 8], ['rat-tau', 2], ['rat-off', 0], ['rat-g', 4], ['rat-m', 0]]) {
        await page.locator(`#${id} ~ .rat__scale b[data-i="${i}"]`).click();
        scale.push(await page.evaluate(id => { const e = document.getElementById(id); return [id, e.value, e.style.getPropertyValue('--p'), document.querySelector(`output[for="${id}"]`).textContent]; }, id));
    }
    res.scaleTaps = scale;
    await page.evaluate(() => ['mu', 'lam'].forEach(k => __fig13ratios.set(k, 4)));
    // 3. pointer sweep: nothing may change
    const snap = () => page.evaluate(() => JSON.stringify([__fig13ratios.natName(), __fig13ratios.siName(), document.querySelector('#rat-nat .rat__say').textContent, document.querySelector('#rat-si .rat__say').textContent, document.querySelector('#rat-nat img').dataset.map]));
    await page.waitForTimeout(400);                     // the last words of the slider moves above arrive within 250 ms
    const s0 = await snap();
    for (const sel of ['#rat-nat .rat__pic', '#rat-si .rat__pic', '#rat-nat .rat__knobs']) {
        const bb = await page.locator(sel).boundingBox();
        for (let k = 0; k <= 30; k++) await page.mouse.move(bb.x + bb.width * k / 30, bb.y + bb.height * (0.3 + 0.4 * k / 30));
    }
    res.pointerSweep = (await snap()) === s0 ? 'nothing changed' : 'CHANGED';
    // word rate during a keyboard sweep of mu (key repeat every 60 ms)
    await page.evaluate(() => { window.__says = []; new MutationObserver(() => __says.push(performance.now())).observe(document.querySelector('#rat-nat .rat__say'), { childList: true, characterData: true, subtree: true }); });
    await page.locator('#rat-mu').focus();
    for (const key of ['Home', ...Array(8).fill('ArrowRight'), ...Array(8).fill('ArrowLeft')]) { await page.keyboard.press(key); await page.waitForTimeout(60); }
    await page.waitForTimeout(400);
    res.wordRate = await page.evaluate(() => { const t = __says, gaps = t.slice(1).map((x, i) => x - t[i]); return { rewrites: t.length, spanS: +((t[t.length - 1] - t[0]) / 1000).toFixed(2), shortestGapMs: Math.round(Math.min(...gaps)) }; });
    // 4. film chips
    const films = [];
    for (const k of [3, 4, 5, 6, 7, 8, 9]) {
        await page.locator(`.station [data-film="${k}"]`).click();
        await page.waitForTimeout(300);
        films.push(await page.evaluate(k => { const f = document.querySelector('#films-stage iframe'); return [k, f ? new URL(f.src).searchParams.get('part') : null, document.querySelector('.films__list button.is-on')?.dataset.part]; }, k));
        await page.locator('#films-close').click();
    }
    res.filmChips = films;
    // 5. overflow
    res.overflow = await page.evaluate(() => [document.documentElement.scrollWidth, innerWidth]);
    res.errors = errors;
    console.log(JSON.stringify(res, null, 1));
    await browser.close();
})();
