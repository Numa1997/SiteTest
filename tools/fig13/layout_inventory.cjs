// Fig. 13 layout: inventory of everything shown on momentum-spirographs.html, read in headless Chromium.
// Usage: node tools/fig13/layout_inventory.cjs <url> <out.json>
// Lists every section and heading, figure, picture/video/canvas/svg/iframe source, input, link, equation number, text block
// (hash + first 60 characters), script, and the test hooks window.__fig13 / window.__fig13ratios. Positions are not recorded:
// a moved item is still the same item. Written for the reorganisation of 3 December 2026 (notes/fig13/layout/).
const { chromium } = require('playwright');
const crypto = require('crypto');
(async () => {
    const [url, out] = process.argv.slice(2);
    const browser = await chromium.launch();
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    const errors = [];
    page.on('pageerror', e => errors.push(String(e)));
    const resp = await page.goto(url, { waitUntil: 'load', timeout: 120000 });
    const raw = await resp.text();                         // the served HTML, before any script ran: its \tag{n} are the equation numbers
    await page.waitForTimeout(4000);                       // KaTeX, the catalogue and the ratio maps draw themselves
    const inv = await page.evaluate(() => {
        const norm = s => (s || '').replace(/\s+/g, ' ').trim();
        const src = el => el.dataset.map ? 'map:' + el.dataset.map : (el.getAttribute('src') || el.getAttribute('data-src') || '').replace(/^blob:.*/, 'blob:');   // a stored map is shown as a blob: URL named in data-map
        const q = s => Array.from(document.querySelectorAll(s));
        const hook = o => o ? Object.keys(o).sort() : null;
        // text blocks: the innermost block elements, so each sentence is counted once
        const BLOCK = 'p, li, figcaption, dt, dd, summary, h1, h2, h3, h4, h5, h6, td, th, blockquote, label, legend, button, option, output';
        const texts = q(BLOCK).filter(el => !el.closest('svg')).map(el => {
            const c = el.cloneNode(true);
            c.querySelectorAll('.katex-mathml').forEach(x => x.remove());      // KaTeX writes each formula twice; keep the visible one
            return { tag: el.tagName.toLowerCase(), text: norm(c.textContent) };
        }).filter(t => t.text);
        return {
            title: document.title,
            sections: q('section[id], article[id], div.station[id], .ppart-head[id], header[id]').map(s => ({ id: s.id, tag: s.tagName.toLowerCase(),
                heading: norm((s.querySelector('h1,h2,h3') || {}).textContent) })),
            headings: q('h1,h2,h3,h4,h5,h6').map(h => ({ tag: h.tagName.toLowerCase(), id: h.id || '', text: norm(h.textContent) })),
            figures: q('figure').map(f => ({ id: f.id || '', cls: f.className, cap: norm((f.querySelector('figcaption') || {}).textContent).slice(0, 80) })),
            media: q('img, video, source, iframe, canvas, svg:not(svg svg)').map(m => ({ tag: m.tagName.toLowerCase(), id: m.id || '',
                src: m.tagName === 'svg' ? '' : src(m), alt: m.getAttribute('alt') || m.getAttribute('aria-label') || '' }))
                .map(m => m.tag === 'svg' ? { tag: 'svg', id: m.id, src: '', alt: m.alt } : m),
            svgCount: q('svg').filter(s => !s.parentElement.closest('svg')).length,
            stations: q('.station').map(s => ({ id: s.id, src: s.dataset.src, kind: s.dataset.kind })),
            films: q('[data-part], [data-film]').map(b => ({ part: b.dataset.part || '', film: b.dataset.film || '', text: norm(b.textContent) })),
            inputs: q('input, select, textarea').map(i => ({ id: i.id || '', type: i.type, min: i.min || '', max: i.max || '', step: i.step || '',
                value: i.getAttribute('value') || '', checked: i.hasAttribute('checked'),
                options: i.tagName === 'SELECT' ? Array.from(i.options).map(o => o.value + '|' + norm(o.textContent)) : undefined })),
            buttons: q('button').map(b => ({ id: b.id || '', text: norm(b.textContent), label: b.getAttribute('aria-label') || '', data: Object.assign({}, b.dataset) })),
            links: q('a[href]').map(a => ({ href: a.getAttribute('href'), text: norm(a.textContent) })),
            ids: q('[id]').map(e => e.id),
            eqTags: q('.katex-display .tag, .katex .tag').map(t => norm(t.textContent)),
            scripts: q('script').map(s => s.src ? s.getAttribute('src') : 'inline:' + s.textContent.length),
            styles: q('link[rel=stylesheet]').map(l => l.getAttribute('href')),
            hooks: { __fig13: hook(window.__fig13), __fig13ratios: hook(window.__fig13ratios) },
            texts
        };
    });
    inv.texts = inv.texts.map(t => ({ tag: t.tag, hash: crypto.createHash('sha1').update(t.text).digest('hex').slice(0, 12), head: t.text.slice(0, 60) }));
    inv.eqTagsSource = Array.from(raw.matchAll(/\\tag\*?\{([^}]*)\}/g)).map(m => m[1]);
    inv.url = url; inv.when = new Date().toISOString(); inv.errors = errors;
    inv.counts = Object.fromEntries(Object.entries(inv).filter(([, v]) => Array.isArray(v)).map(([k, v]) => [k, v.length]));
    require('fs').writeFileSync(out, JSON.stringify(inv, null, 1));
    console.log(JSON.stringify(inv.counts), 'errors', errors.length);
    await browser.close();
})();
