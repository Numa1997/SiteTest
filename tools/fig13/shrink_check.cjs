// The Fig. 13 story page and its eight subpages (20 December 2026) in headless Chromium.
// Usage: node tools/fig13/shrink_check.cjs <URL of the simulations folder, no trailing slash> <width> <shot-dir> [--live]
// Per page: no page errors; every formula typeset (no .katex-error, no raw \( or \[ left); no sideways overflow; failed requests listed
// (locally /r2/ is not served and is only counted; with --live every failure fails the check). Across the nine pages: no id twice; every
// link #id has its target on its own page or, through public/scripts/fig13-where.json, on the page that holds it, and a click on one that is
// on another page lands there; every link to another page of the story reaches an existing id; equation tags unique over the story.
const { chromium } = require('playwright');
const fs = require('fs');
const [base, w, dir] = process.argv.slice(2), live = process.argv.includes('--live');
const PAGES = ['momentum-spirographs.html'].concat(['i', 'ii', 'iii', 'iv', 'v', 'vi'].map(r => 'fig13/working-' + r + '.html'), ['fig13/computing.html', 'fig13/data-log.html']);
(async () => {
  const b = await chromium.launch(); const res = {}; let fail = 0;
  const bad = (m) => { fail++; console.log('FAIL', m); };
  for (const pg of PAGES) {
    const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: 1, bypassCSP: true });
    const errors = [], failed = [];
    p.on('pageerror', e => errors.push(String(e)));
    p.on('response', r => { if (r.status() >= 400) failed.push(r.url() + ' HTTP ' + r.status()); });
    await p.goto(base + '/' + pg, { waitUntil: 'load' }); await p.waitForTimeout(2500);
    await p.screenshot({ path: `${dir}/${w}-${pg.replace(/\W+/g, '-')}-top.png` });
    await p.evaluate(() => { const x = [...document.querySelectorAll('button')].find(x => /Expand all/.test(x.textContent)); if (x) x.click(); });
    await p.waitForTimeout(800);
    await p.evaluate(() => document.getElementById('paper').scrollIntoView());
    await p.waitForFunction(() => typeof window.typesetAll === 'function', null, { timeout: 60000 });
    await p.evaluate(() => window.typesetAll());
    await p.waitForTimeout(4000);
    const r = await p.evaluate(() => {
      const paper = document.getElementById('paper');
      const raw = [...paper.querySelectorAll('p, li, td, figcaption, div.pbox')].filter(e => /\\\(|\\\[|\$\$/.test(e.innerText)).map(e => e.innerText.slice(0, 60));
      const tags = [...paper.querySelectorAll('.katex-display .tag')].map(t => t.textContent);
      return { katex: paper.querySelectorAll('.katex').length, kerr: paper.querySelectorAll('.katex-error').length, raw: raw.length, rawEx: raw.slice(0, 2),
        tags, ids: [...document.querySelectorAll('[id]')].map(e => e.id),
        hashes: [...new Set([...document.querySelectorAll('a[href^="#"]')].map(a => decodeURIComponent(a.getAttribute('href').slice(1))).filter(Boolean))],
        pagelinks: [...new Set([...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')).filter(h => /^(\.\.\/|fig13\/|[a-z-]+\.html|momentum-spirographs)/.test(h) && /\.html/.test(h) && !/^https?:/.test(h)))],
        over: document.documentElement.scrollWidth - document.documentElement.clientWidth, height: document.documentElement.scrollHeight, words: document.body.innerText.split(/\s+/).length };
    });
    r.errors = errors; r.failed = failed; res[pg] = r;
    if (errors.length) bad(pg + ' page errors: ' + errors.slice(0, 2).join(' | '));
    if (r.kerr) bad(pg + ' KaTeX errors: ' + r.kerr);
    if (r.raw) bad(pg + ' raw formulas left: ' + r.rawEx.join(' | '));
    if (r.over > 1) bad(pg + ' sideways overflow ' + r.over + ' px');
    const f2 = failed.filter(u => !/\/r2\//.test(u));
    if (f2.length || (live && failed.length)) bad(pg + ' failed requests: ' + failed.slice(0, 3).join(' | '));
    console.log(pg.padEnd(28), 'katex', String(r.katex).padStart(5), 'equations', String(r.tags.length).padStart(4), 'ids', String(r.ids.length).padStart(5), 'height', String(r.height).padStart(6), 'r2-404', failed.length - f2.length);
    await p.close();
  }
  // across the pages
  const where = JSON.parse(fs.readFileSync(__dirname + '/../../public/scripts/fig13-where.json', 'utf8'));
  const has = {}; for (const pg of PAGES) has[pg] = new Set(res[pg].ids);
  const nameOf = pg => pg.replace(/^fig13\//, '').replace(/\.html$/, '');
  const pageFor = (pg, id) => { if (has[pg].has(id)) return pg; const k = where.ids[id]; return k === undefined ? PAGES[0] : 'fig13/' + where.pages[k] + '.html'; };
  const all = PAGES.flatMap(pg => res[pg].ids); const dup = [...new Set(all.filter((x, i) => all.indexOf(x) !== i && x !== 'paper'))];      // every page has its own #paper
  if (dup.length) bad('ids on more than one page: ' + dup.slice(0, 8).join(', '));
  let dead = 0, cross = 0;
  for (const pg of PAGES) for (const id of res[pg].hashes) {
    const t = pageFor(pg, id); if (t !== pg) cross++;
    if (!has[t].has(id)) { dead++; if (dead < 15) console.log('  dead link', pg, '#' + id, '->', t); }
  }
  if (dead) bad(dead + ' links lead to no element'); console.log('links to ids:', PAGES.reduce((n, pg) => n + res[pg].hashes.length, 0), 'of them to another page:', cross, 'dead:', dead);
  let pl = 0;
  for (const pg of PAGES) for (const h of res[pg].pagelinks) {
    const [path, id] = h.split('#'); const dirp = pg.includes('/') ? 'fig13/' : '';
    const tgt = path.startsWith('../') ? path.slice(3) : (path.startsWith('fig13/') ? path : (path.includes('momentum') ? path : dirp + path));
    pl++;
    if (!PAGES.includes(tgt)) continue;      // a player or a PDF: not part of the split
    if (id && !has[tgt].has(decodeURIComponent(id))) bad(pg + ' links to ' + h + ' which does not exist');
  }
  const tags = PAGES.flatMap(pg => res[pg].tags); const RESTATED = ['(9.3)', '(9.12)'];      // chapter 18 shows these two again, with their numbers, where it uses them
  const dt = [...new Set(tags.filter((t, i) => tags.indexOf(t) !== i && !RESTATED.includes(t)))];
  if (dt.length) bad('equation tags twice: ' + dt.slice(0, 8).join(', ')); console.log('equation tags in the story:', tags.length, 'unique:', new Set(tags).size);
  // a click on a link whose target is on another page lands there
  const p = await b.newPage({ viewport: { width: +w, height: 900 }, bypassCSP: true });
  await p.goto(base + '/' + PAGES[0], { waitUntil: 'load' }); await p.waitForTimeout(2000);
  const l = await p.evaluate(() => { const a = [...document.querySelectorAll('.paper a[href^="#eq-"]')].find(a => !document.getElementById(a.getAttribute('href').slice(1))); return a && a.getAttribute('href'); });
  if (!l) bad('no link from the story to an equation on a subpage found');
  else { await p.evaluate(h => document.querySelector(`a[href="${h}"]`).click(), l); await p.waitForTimeout(3500);
    const u = p.url(), want = 'fig13/' + where.pages[where.ids[l.slice(1)]] + '.html'; console.log('click', l, '->', u.replace(base, ''));
    if (!u.includes(want) || !u.endsWith(l)) bad('the link ' + l + ' did not land on ' + want);
    const ok = await p.evaluate(h => { const e = document.getElementById(h.slice(1)); const r = e && e.getBoundingClientRect(); return !!r && r.top > -50 && r.top < innerHeight; }, l);
    if (!ok) bad('the target of ' + l + ' is not in view after the jump'); await p.screenshot({ path: `${dir}/${w}-click-eq.png` }); }
  await b.close();
  console.log(fail ? fail + ' FAILED' : 'ALL PASS');
  process.exit(fail ? 1 : 0);
})();
