// Every bracket and every boxed label of a page, measured in headless Chromium (16 December 2026; docs/scripts/bracket-fit.md).
// Usage: node tools/fig13/bracket_scan.cjs <url> <width> [out.json] [--shots dir]
// Opens every fold, typesets every formula, then runs BracketFit.check() (each KaTeX bracket pair: split over two lines, content
// taller than its bracket, content outside it, a formula wider than its box, an equation number over its equation) and
// BracketFit.labels() (words outside their button, pill, chip or badge). Exit code 1, with every failure listed, if anything is left.
// A page that does not load public/scripts/bracket-fit.js gets it injected, so the scan also measures a page from before the fix.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const args = process.argv.slice(2), [url, w] = args, out = args[2] && !args[2].startsWith('--') ? args[2] : null;
  const shots = args.includes('--shots') ? args[args.indexOf('--shots') + 1] : null;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: 1, isMobile: +w < 600, hasTouch: +w < 600 });
  const errors = []; p.on('pageerror', e => errors.push(String(e)));
  await p.goto(url, { waitUntil: 'load', timeout: 120000 }); await p.waitForTimeout(2000);
  const has = await p.evaluate(() => !!window.BracketFit);
  if (!has) await p.addScriptTag({ path: path.join(__dirname, '../../public/scripts/bracket-fit.js') });
  await p.evaluate(() => { // fold.js writes Expand all first, then Collapse all, in the page's language
    const x = document.querySelector('button.fold-tool') || [...document.querySelectorAll('button')].find(x => /Expand all/.test(x.textContent)); if (x) x.click();
    document.querySelectorAll('details').forEach(d => d.open = true); });
  await p.waitForTimeout(1000);
  const paper = await p.$('#paper, .paper');
  if (paper) await paper.scrollIntoViewIfNeeded();
  if (await p.evaluate(() => typeof window.typesetAll === 'function' || !!document.querySelector('.paper'))) {
    await p.waitForFunction(() => typeof window.typesetAll === 'function' || document.querySelector('.paper.is-typeset'), null, { timeout: 60000 }).catch(() => {});
    await p.evaluate(() => window.typesetAll && window.typesetAll());
  }
  await p.waitForTimeout(4000);
  // let the page's own fit pass (if it has one) finish
  await p.evaluate(() => new Promise(r => setTimeout(r, 1500)));
  const res = await p.evaluate(async () => {
    // a formula whose font is still loading is not measured (it would be measured in a stand-in font); wait and measure again
    let f;
    for (let i = 0; i < 6; i++) {
      f = window.BracketFit.check(document);
      if (!f.unready) break;
      await document.fonts.ready; await new Promise(r => setTimeout(r, 500));
    }
    if (f.unready) f.push({ kind: 'unmeasured', text: f.unready + ' formulas whose fonts never loaded', el: document.body });
    const l = window.BracketFit.labels(document).concat(window.BracketFit.puncts ? window.BracketFit.puncts(document) : []);
    const nK = document.querySelectorAll('.katex').length, nP = document.querySelectorAll('.katex .mopen:not(.nulldelimiter)').length;
    const all = f.concat(l);
    all.forEach((x, i) => { x.el.setAttribute('data-bf-bad', i); x.y = Math.round(x.el.getBoundingClientRect().top + scrollY); delete x.el; });
    return { formulas: nK, pairs: nP, items: all };
  });
  const byKind = {}; res.items.forEach(x => { byKind[x.kind] = (byKind[x.kind] || 0) + 1; });
  console.log(`${url} at ${w} px: ${res.formulas} formulas, ${res.pairs} bracket pairs; failures: ${res.items.length}`, JSON.stringify(byKind));
  res.items.slice(0, 40).forEach(x => console.log(' ', x.kind, x.by !== undefined ? 'by ' + x.by : '', 'y=' + x.y, '|', (x.tex || x.text || '').replace(/\s+/g, ' ')));
  if (errors.length) console.log('page errors:', errors.slice(0, 5));
  if (out) fs.writeFileSync(out, JSON.stringify({ url, width: +w, ...res, byKind, errors }, null, 1));
  if (shots) {
    fs.mkdirSync(shots, { recursive: true });
    const picks = res.items.map((x, i) => i).filter((i, j, a) => j < 12 || j % Math.ceil(a.length / 12) === 0).slice(0, 24);
    for (const i of picks) {
      const el = await p.$(`[data-bf-bad="${i}"]`); if (!el) continue;
      await el.evaluate(e => e.scrollIntoView({ block: 'center' })).catch(() => {}); await p.waitForTimeout(150);
      const bb = await el.boundingBox(); if (!bb) continue;
      const clip = { x: 0, y: Math.max(0, bb.y - 40), width: +w, height: Math.min(900, bb.height + 80) };
      await p.screenshot({ path: `${shots}/${String(i).padStart(4, '0')}-${res.items[i].kind}.png`, clip }).catch(() => {});
    }
  }
  await b.close();
  process.exit(res.items.length ? 1 : 0);
})();
