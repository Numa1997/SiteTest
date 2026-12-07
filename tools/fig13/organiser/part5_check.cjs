// Part V of the Fig. 13 note in headless Chromium (organiser thread, 7 December 2026).
// Usage: node tools/fig13/organiser/part5_check.cjs <url> <width> <shot-dir>
// The note is typeset only once it comes near the viewport, so the check scrolls to it and waits for KaTeX first.
// Checks: no page errors; every Part V equation typeset by KaTeX with no error and no raw \( left; equation tags 70 to 90 present once;
// both contents lists lead to existing ids; the two film figures carry their R2 sources; the chip of film 14 opens the panel with
// part 14, whose page reports ready; no horizontal overflow. Screenshots of each Part V section.
const { chromium } = require('playwright');
(async () => {
  const [url, w, dir] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: 1 });
  const errors = []; p.on('pageerror', e => errors.push(String(e)));
  await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(3000);
  await p.evaluate(() => { const b = [...document.querySelectorAll('button')].find(x => /Expand all/.test(x.textContent)); if (b) b.click(); });
  await p.waitForTimeout(1500);
  /* the page typesets when the note comes near the viewport (data-tex="near"): bring it there and wait for KaTeX */
  await p.evaluate(() => document.getElementById('paper').scrollIntoView());
  await p.waitForFunction(() => document.querySelectorAll('#paper .katex-display').length > 0, null, { timeout: 20000 });
  await p.waitForTimeout(1000);
  const r = await p.evaluate(() => {
    const part = [...document.querySelectorAll('#part-v ~ section.psec')].filter(s => s.id.startsWith('t-'));
    const tags = [...document.querySelectorAll('#paper .katex-display .tag')].map(t => t.textContent.replace(/[()]/g, ''));
    const raw = part.filter(s => /\\\(|\\\[/.test(s.innerText)).map(s => s.id);
    const kerr = document.querySelectorAll('#paper .katex-error').length;
    const links = [...document.querySelectorAll('.paper__toc a, a[href="#part-v"]')].map(a => a.getAttribute('href')).filter(h => h.startsWith('#'));
    const dead = links.filter(h => !document.getElementById(h.slice(1)));
    const vids = [...document.querySelectorAll('.pfig--film video')].map(v => v.getAttribute('src'));
    return { sections: part.length, ids: part.map(s => s.id), raw, kerr, tags5: tags.filter(t => +t >= 70), dead, vids,
             overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth, list14: !!document.querySelector('.films__list [data-part="14"]') };
  });
  console.log(JSON.stringify(r));
  for (const id of r.ids) { const el = p.locator('#' + id); await el.scrollIntoViewIfNeeded(); await el.screenshot({ path: `${dir}/${w}-${id}.png` }); }
  await p.locator('.films__list [data-part="14"]').click(); await p.waitForTimeout(4000);
  const fr = p.frames().find(f => /watch-wall\.html/.test(f.url()));
  const st = fr ? await fr.evaluate(() => ({ ready: !!window.__ready, frames: window.FILM.frames(), note: getComputedStyle(document.getElementById('note')).display })) : null;
  console.log('film 14 part page:', fr ? fr.url().replace(/^.*fig13\//, '') : 'not loaded', JSON.stringify(st));
  await p.locator('#films').screenshot({ path: `${dir}/${w}-films.png` });
  console.log('errors', errors.length, errors.slice(0, 3));
  const ok = !errors.length && r.sections === 15 && !r.raw.length && !r.kerr && r.tags5.length === 21 && new Set(r.tags5).size === 21 && !r.dead.length && r.vids.length === 2 && r.overflow <= 0 && r.list14 && st && st.ready;
  console.log(ok ? 'ALL PASS' : 'FAIL'); await b.close(); process.exit(ok ? 0 : 1);
})();
