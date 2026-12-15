// The Fig. 13 page with its story article (12 December 2026) in headless Chromium.
// Usage: node tools/fig13/story_check.cjs <url of momentum-spirographs.html> <width> <shot-dir> [--live]
// Checks: no page errors; every formula of the article typeset (KaTeX) with no .katex-error and no raw \( or \[ left; equation tags
// unique; every href="#x" on the page leads to an element; the old section anchors of the earlier article still exist; every film of
// the article has a poster and a source; every station opens (its frame loads and is not an error page); film 14 in the films panel
// is the v2 recording; every live film plays in its place (gallery.html?only=1, its film page draws); no sideways overflow; failed requests listed (with --live they fail the check; locally the
// /r2/ files are not served, so they are only counted). Screenshots of the head, the films panel and the first view of each chapter.
const { chromium } = require('playwright');
// chapter 18 shows (9.3) and (9.12) again, with their numbers, where it uses them
const RESTATED = ['(9.3)', '(9.12)'];
const OLD = ['start', 'films', 'sheet', 'eye', 'straight', 'sixty', 'families', 'catalogue', 'zoom-title', 'inside', 'butterfly', 'hunt', 'catch', 'paper', 'shapes', 'ratios', 't-curve-b', 't-eye-long', 'eye-live', 't-limits', 't-time', 't-eye', 't-wall', 't-dome',
  't-islands', 't-ruler', 't-curve', 't-border', 'part-ii', 'part-iii', 'part-iv', 'part-v', 'n-straight', 'n-ratios', 'n-eye', 'n-x', 'n-sixty'];
(async () => {
  const [url, w, dir] = process.argv.slice(2); const live = process.argv.includes('--live');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: 1, bypassCSP: true });
  const errors = [], failed = [];
  p.on('pageerror', e => errors.push(String(e)));
  p.on('requestfailed', r => failed.push(r.url() + ' ' + (r.failure() || {}).errorText));
  p.on('response', r => { if (r.status() >= 400) failed.push(r.url() + ' HTTP ' + r.status()); });
  await p.goto(url, { waitUntil: 'load' }); await p.waitForTimeout(3000);
  await p.screenshot({ path: `${dir}/${w}-head.png` });
  // open every fold, bring the article near so it is typeset, wait for KaTeX
  await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(x => /Expand all/.test(x.textContent)); if (x) x.click(); });
  await p.waitForTimeout(1000);
  await p.evaluate(() => document.getElementById('paper').scrollIntoView());
  await p.waitForFunction(() => typeof window.typesetAll === 'function', null, { timeout: 60000 });
  await p.evaluate(() => window.typesetAll());   // the story typesets block by block as it nears the window; the check wants every formula
  await p.waitForFunction(() => document.querySelectorAll('#paper .katex').length > 1000, null, { timeout: 60000 });
  await p.waitForTimeout(3000);
  const r = await p.evaluate(OLD => {
    const paper = document.getElementById('paper');
    const tags = [...paper.querySelectorAll('.katex-display .tag')].map(t => t.textContent);
    const dupTags = tags.filter((t, i) => tags.indexOf(t) !== i);
    const raw = [...paper.querySelectorAll('p, li, td, figcaption, div.pbox')].filter(e => /\\\(|\\\[|\$\$/.test(e.innerText)).map(e => e.innerText.slice(0, 80));
    const hrefs = [...document.querySelectorAll('a[href^="#"]')].map(a => a.getAttribute('href')).filter(h => h.length > 1);
    const dead = [...new Set(hrefs.filter(h => !document.getElementById(decodeURIComponent(h.slice(1)))))];
    const films = [...paper.querySelectorAll('video')].map(v => ({ src: v.getAttribute('src'), poster: v.getAttribute('poster') }));
    const ids = [...document.querySelectorAll('[id]')].map(e => e.id); const dupIds = [...new Set(ids.filter((x, i) => ids.indexOf(x) !== i))];
    return { chapters: paper.querySelectorAll('section.psec').length, katex: paper.querySelectorAll('.katex').length,
      kerr: document.querySelectorAll('.katex-error').length, tags: tags.length, dupTags, raw: raw.slice(0, 5), rawN: raw.length,
      dead, missingOld: OLD.filter(i => !document.getElementById(i)), films, dupIds,
      stations: [...document.querySelectorAll('.station[data-src]')].map(s => s.id),
      overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth };
  }, OLD);
  console.log(JSON.stringify(r));
  const chs = await p.$$eval('#paper section.psec', s => s.map(x => x.id));
  for (const id of chs) { const el = p.locator('#' + id + ' h3').first(); await el.scrollIntoViewIfNeeded(); await p.waitForTimeout(150);
    await p.screenshot({ path: `${dir}/${w}-${id}.png` }); }
  // stations: open each in place and look into its frame
  const st = {};
  for (const id of r.stations) {
    await p.locator('#' + id).scrollIntoViewIfNeeded();
    const btn = p.locator(`#${id} [data-play]`).first();
    if (await btn.count()) await btn.click().catch(() => {});
    await p.waitForTimeout(5000);
    const ds = ((await p.getAttribute('#' + id, 'data-src')) || '').split('?')[0];
    const fr = p.frames().find(f => f !== p.mainFrame() && f.url().includes(ds));
    st[id] = fr ? await fr.evaluate(() => ({ title: document.title, body: document.body ? document.body.innerText.length : 0 })).catch(e => ({ err: String(e) })) : 'no frame';
    await p.locator('#' + id).screenshot({ path: `${dir}/${w}-station-${id}.png` }).catch(() => {});
  }
  console.log('stations', JSON.stringify(st));
  // films (13 December 2026: each in its place): tap every poster; the player must load this film alone and the film page draw
  const fl = {};
  for (const k of await p.$$eval('.sfilm__poster[data-film-play]', bs => bs.map(b => +b.dataset.filmPlay))) {
    await p.locator(`.sfilm__poster[data-film-play="${k}"]`).scrollIntoViewIfNeeded(); await p.locator(`.sfilm__poster[data-film-play="${k}"]`).click();
    await p.waitForTimeout(4000);
    const g = p.frames().find(f => /gallery\.html/.test(f.url()) && new RegExp('[?&]part=' + k + '(&|$)').test(f.url()) && /only=1/.test(f.url()));
    const inner = g && g.childFrames()[0];
    fl[k] = inner ? await inner.evaluate(() => ({ ready: !!window.__ready, film: !!window.FILM, page: location.pathname.split('/').pop() })).catch(e => ({ err: String(e) })) : 'no player';
    if (k === 10 || k === 7) await p.locator(`#film-${k}`).screenshot({ path: `${dir}/${w}-film-${k}.png` }).catch(() => {});
  }
  console.log('films', JSON.stringify(fl));
  const f14 = await p.$eval('#film-14 video', v => ({ src: v.getAttribute('src') })).catch(() => null);
  console.log('film 14', JSON.stringify(f14));
  const filmsOK = Object.keys(fl).length === 11 && Object.values(fl).every(v => v && v.ready && v.film);
  const r2 = failed.filter(x => /\/r2\//.test(x)), other = failed.filter(x => !/\/r2\//.test(x));
  console.log('failed requests', other.length, other.slice(0, 10), 'r2', r2.length, r2.slice(0, 5));
  console.log('errors', errors.length, errors.slice(0, 5));
  const stOK = Object.values(st).every(v => v && typeof v === 'object' && !v.err && v.body > 0);
  const ok = !errors.length && !r.kerr && !r.rawN && r.dupTags.every(t => RESTATED.includes(t)) && !r.dead.length && !r.missingOld.length && !r.dupIds.length &&
    r.films.every(f => f.src && f.poster) && r.overflow <= 0 && stOK && filmsOK && f14 && /film-combined-v2/.test(f14.src) && !other.length && (!live || !r2.length);
  console.log(ok ? 'ALL PASS' : 'FAIL'); await b.close(); process.exit(ok ? 0 : 1);
})();
