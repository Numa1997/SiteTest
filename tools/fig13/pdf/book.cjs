// Fig. 13 PDF, step 3: the main page printed by Chromium as one A4 document, with
//   - a cover and a table of contents (page numbers filled in on a second pass, from where Chromium actually put each target),
//   - every <video> of the lecture note replaced by stills cut from that MP4 (stills.json) and its https link,
//   - the films panel replaced by fifteen film entries: title, running time, what you will see, stills with their times, link,
//   - every station's "Open here" replaced by captures of it in several states (capture.json) and its live link,
//   - a closing part that introduces the subpages (printed by capture.cjs and appended by assemble.py) and the older film pages.
// Equations stay KaTeX text (vector), internal links stay links (Chromium writes named destinations for #ids).
// Usage: node tools/fig13/pdf/book.cjs https://phyeinusul.com <out-dir>   (needs capture.json, stills.json in <out-dir>)
// Writes <out>/main.pdf and <out>/book.json (the contents entries with their pages; assemble.py uses it for bookmarks).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const BASE = process.argv[2].replace(/\/$/, ''), OUT = process.argv[3], HERE = __dirname;
const CAP = JSON.parse(fs.readFileSync(path.join(OUT, 'capture.json'))), ST = JSON.parse(fs.readFileSync(path.join(OUT, 'stills.json')));
const FILMS = JSON.parse(fs.readFileSync(path.join(HERE, 'films.json'))).panel;
const DATE = process.env.PDF_DATE || '12 December 2026';
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
const PAGE_URL = BASE + '/simulations/momentum-spirographs.html';
const pdfPages = f => +execFileSync('python3', ['-c', 'import sys,pymupdf;print(pymupdf.open(sys.argv[1]).page_count)', f]).toString().trim();
const names = f => JSON.parse(execFileSync('python3', [path.join(HERE, 'names.py'), f]).toString());

const CSS = `
@page { size: A4; margin: 13mm 12mm 17mm 12mm; }
html, body { background: #fff !important; }
.sim-top, .skip-link, .fold-tools, .paper__toc, .pdf-hide, .station__films, .films__body, .films__foot { display: none !important; }
.station .actions { display: none !important; }
.pdf-block { break-inside: avoid; margin: 14px 0 18px; font-family: var(--sans, 'IBM Plex Sans', sans-serif); color: #1c1518; }
.pdf-block h3 { font: 400 26px/1.15 'Instrument Serif', serif; margin: 0 0 4px; color: #1c1518; }
.pdf-k { font: 500 10.5px 'IBM Plex Mono', monospace; letter-spacing: .1em; text-transform: uppercase; color: #7a1f2b; margin: 0 0 4px; }
.pdf-see { font-size: 13.5px; line-height: 1.5; margin: 4px 0 8px; }
.pdf-from { font: 10px 'IBM Plex Mono', monospace; color: #6f635d; }
.pdf-grid { display: grid; gap: 5px; margin: 6px 0; }
.pdf-grid figure { margin: 0; break-inside: avoid; }
.pdf-grid img { display: block; width: 100%; height: auto; border-radius: 3px; background: #140d10; }
.pdf-grid figcaption { font: 10px/1.3 'IBM Plex Mono', monospace; color: #3a2a2e; margin-top: 2px; }
.pdf-link { font: 10.5px/1.4 'IBM Plex Mono', monospace; word-break: break-all; margin: 4px 0 0; }
.pdf-link a { color: #7a1f2b; }
.pdf-film + .pdf-film { break-before: page; }
.pdf-films-head, .pdf-part { break-before: page; }
.pdf-part h2 { font: 400 34px/1.1 'Instrument Serif', serif; margin: 0 0 10px; }
.pdf-part p, .pdf-part li { font: 14px/1.55 'IBM Plex Sans', sans-serif; }
#pdf-cover { height: 240mm; display: flex; flex-direction: column; justify-content: center; break-after: page; font-family: 'IBM Plex Sans', sans-serif; color: #1c1518; }
#pdf-cover .k { font: 500 12px 'IBM Plex Mono', monospace; letter-spacing: .14em; text-transform: uppercase; color: #7a1f2b; }
#pdf-cover h1 { font: 400 52px/1.05 'Instrument Serif', serif; margin: 14px 0 10px; }
#pdf-cover .sub { font: 400 24px/1.3 'Instrument Serif', serif; color: #3a2a2e; margin: 0 0 26px; }
#pdf-cover p { font-size: 14px; line-height: 1.6; max-width: 150mm; }
#pdf-toc { break-after: page; font-family: 'IBM Plex Sans', sans-serif; color: #1c1518; }
#pdf-toc h2 { font: 400 34px/1.1 'Instrument Serif', serif; margin: 0 0 12px; }
#pdf-toc ol { list-style: none; margin: 0; padding: 0; }
#pdf-toc li { font-size: 12.5px; line-height: 1.32; }
#pdf-toc li.l0 { font-weight: 600; margin-top: 7px; }
#pdf-toc li.l1 { padding-left: 16px; }
#pdf-toc a { display: flex; gap: 6px; color: inherit; text-decoration: none; }
#pdf-toc a .t { flex: 0 1 auto; }
#pdf-toc a .d { flex: 1 1 auto; border-bottom: 1px dotted #b9a59b; margin-bottom: 4px; }
#pdf-toc a .n { flex: none; width: 30px; text-align: right; font: 11.5px 'IBM Plex Mono', monospace; }
.pfig, figure, .katex-display, .eq-rows, table, .ptab { break-inside: avoid; }
.ptab, .paper .ptab { overflow: visible !important; max-width: 100% !important; }
.paper table { width: 100% !important; max-width: 100% !important; }
.paper td, .paper th { white-space: normal !important; overflow-wrap: break-word; word-break: normal; }
.paper td a, .paper td code { overflow-wrap: anywhere; word-break: break-all; }
.ptab tbody tr { break-inside: avoid; }
.ptab { break-inside: auto; }
.inside__grid { display: block !important; }
.station { display: block !important; width: auto !important; max-width: none !important; margin: 18px 0 !important; }
.pdf-station { break-inside: auto; }
.pdf-station .pdf-grid figure { break-inside: avoid; }
.psec > .fs-head, h2, h3, h4 { break-after: avoid; }
section.psec { break-before: page; }
img, canvas, svg { max-width: 100%; }
`;

function mmss(s) { s = Math.round(s); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
function grid(items, W, H) {   // portrait films 4 to a row, square 3, wide 2
    const r = H / W, cols = r > 1.3 ? 4 : r > 0.8 ? 3 : 2;
    return `<div class="pdf-grid" style="grid-template-columns: repeat(${cols}, minmax(0, 1fr))">` +
        items.map(i => `<figure><img src="${BASE}/__pdf/${i.file}" alt=""><figcaption>${i.cap}</figcaption></figure>`).join('') + '</div>';
}
function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }

// the fifteen films of the panel as entries
function filmBlocks() {
    const live = Object.fromEntries(CAP.live.map(l => [l.part, l]));
    const rec = { 14: ST.films.find(f => f.id === 'film14'), 15: ST.films.find(f => f.id === 'film15') };
    let html = `<section class="pdf-part pdf-films-head" id="pdf-films"><div class="pdf-k">The films panel, as stills</div><h2>The fifteen films</h2>
      <p>On the page the films play in one panel. A PDF cannot be relied on to play them, so each film is shown here by stills taken
      from the film itself (the time of each still under it), with its title, running time, what you will see, and the link that plays it.
      Films 1 to 13 are drawn live in the browser as they play; the stills are the frames the film draws at those times. Films 14 and 15
      are recordings; their stills are cut from the MP4.</p></section>`;
    for (let n = 1; n <= 15; n++) {
        const F = FILMS[n] || {}, L = live[n], R = rec[n];
        let stills = [], W = 1080, H = 1920, secs = null, how = '', link = `${BASE}/simulations/fig13/gallery.html?part=${n}`, extra = '';
        if (R) { stills = R.stills.map(s => ({ file: s.file, cap: mmss(s.t) })); W = R.W; H = R.H; secs = R.seconds; how = 'recording (MP4)';
                 extra = `<p class="pdf-link">The MP4 itself: <a href="${R.url}">${R.url}</a></p>`; }
        else if (L && L.stills) { stills = L.stills.map(s => ({ file: s.file, cap: mmss(s.t) })); W = L.W; H = L.H; secs = L.seconds; how = 'drawn live in the browser'; }
        const missing = stills.length ? '' : '<p class="pdf-see"><b>Stills missing in this build</b> (see the build report).</p>';
        html += `<section class="pdf-block pdf-film" id="pdf-film-${n}"><div class="pdf-k">Film ${n} of 15 · ${secs ? mmss(secs) : '?'} · ${how}</div>
          <h3>${esc(F.title || (L && L.title) || '')}</h3><p class="pdf-see"><b>What you will see.</b> ${esc(F.see || '')}
          <span class="pdf-from">(${F.from === 'page' ? 'words of the Fig. 13 page' : 'written for this PDF from the film’s own on-screen text'})</span></p>
          <p class="pdf-link">Play it: <a href="${link}">${link}</a></p>${extra}${missing}${grid(stills, W, H)}</section>`;
    }
    return html;
}

const COVER = `<section id="pdf-cover"><div class="k">Phyein Usul · Fig. 13 · classical mechanics · chaos</div>
  <h1>Spirographs in Momentum Space</h1><div class="sub">Strike a pendulum once: when can you predict it, and why?</div>
  <p>The whole Fig. 13 page of <a href="${PAGE_URL}">${PAGE_URL}</a> as one document: the figures above the lecture note, the films,
  the five interactive stations, the lecture note (chapters 0 to 21 and appendices A, B and C, 187 numbered equations), the
  subpages with their own notes, and the derivation PDF.</p>
  <p>Films and stations cannot run on paper: each film is shown as stills from the film with its running time and a link that plays
  it; each station as captures in several states with its live link. Every link opens in a browser.</p>
  <p style="margin-top:22px;font:12px 'IBM Plex Mono',monospace;color:#6f635d">Numa Koudsie · built ${DATE} from the live page
  (tools/fig13/pdf/ in the repository)</p></section>`;

async function render(browser, toc, file) {
    const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
    await page.route(BASE + '/__pdf/**', r => { const f = path.join(OUT, decodeURIComponent(new URL(r.request().url()).pathname.slice(7)));
        fs.existsSync(f) ? r.fulfill({ path: f, contentType: f.endsWith('.png') ? 'image/png' : 'image/jpeg' }) : r.fulfill({ status: 404, body: '' }); });
    await page.goto(PAGE_URL, { waitUntil: 'load', timeout: 180000 });
    await page.evaluate(() => window.dispatchEvent(new Event('beforeprint')));
    await page.waitForFunction(() => document.querySelector('.paper.is-typeset') && document.documentElement.classList.contains('tex-ready'), null, { timeout: 120000 });
    // load everything that waits for the reader: lazy images, and pictures drawn when they come near
    await page.evaluate(() => document.querySelectorAll('img[loading="lazy"]').forEach(i => i.loading = 'eager'));
    const h = await page.evaluate(() => document.body.scrollHeight);
    for (let y = 0; y < h; y += 700) { await page.evaluate(y => window.scrollTo(0, y), y); await page.waitForTimeout(120); }
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(15000);
    const info = await page.evaluate(({ CSS, COVER, FILMBLOCKS, CAP, ST, BASE, toc }) => {
        const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
        const el = html => { const t = document.createElement('template'); t.innerHTML = html.trim(); return t.content.firstChild; };
        const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
        const mmss = s => { s = Math.round(s); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
        const report = { videos: [], stations: [], filmcards: 0 };
        const main = $('main') || document.body;
        // 1. stills for every recorded film in the page
        for (const v of $$('video')) {
            const src = v.getAttribute('src') || ($('source', v) || {}).src || '', f = ST.films.find(x => src.endsWith(x.key));
            if (!f) { report.videos.push({ src, ok: false }); continue; }
            const r = f.H / f.W, cols = r > 1.3 ? 4 : r > 0.8 ? 3 : 2;
            const box = el(`<div class="pdf-block"><div class="pdf-k">Recording · ${mmss(f.seconds)} · stills from the MP4, time under each</div>
               <div class="pdf-grid" style="grid-template-columns: repeat(${cols}, minmax(0,1fr))">${f.stills.map(s => `<figure><img src="${BASE}/__pdf/${s.file}" alt=""><figcaption>${mmss(s.t)}</figcaption></figure>`).join('')}</div>
               <p class="pdf-link">Play it: <a href="${f.url}">${f.url}</a></p></div>`);
            (v.closest('.pfig__plate') || v).replaceWith(box);
            report.videos.push({ src, ok: true, stills: f.stills.length });
        }
        // 2. stations: captures and the live link in place of "Open here"
        for (const s of $$('.station')) {
            const c = CAP.stations.find(x => x.id === s.id), fr = $('.station__frame', s);
            const shots = c ? c.shots : [], url = c ? c.url : '';
            const cols = shots.length >= 4 ? 2 : shots.length;
            const box = el(`<div class="pdf-block pdf-station"><div class="pdf-k">Interactive station · captured from the live page in ${shots.length} states</div>
               <div class="pdf-grid" style="grid-template-columns: repeat(${Math.max(1, Math.min(cols, 3))}, minmax(0,1fr))">${shots.map(x => `<figure><img src="${BASE}/__pdf/${x.file}" alt=""><figcaption>${x.what}</figcaption></figure>`).join('')}</div>
               <p class="pdf-link">Use it live: <a href="${url}">${url}</a></p></div>`);
            if (fr) fr.replaceWith(box); else s.appendChild(box);
            report.stations.push({ id: s.id, shots: shots.length });
        }
        // 3. the films panel: its title and words stay, the player and its buttons go; the entries follow it
        const films = $('#films'); films.insertAdjacentHTML('afterend', FILMBLOCKS);
        // 4. buttons that start a film become links to the film's entry
        for (const b of $$('button.filmcard')) {
            const n = b.dataset.film, a = document.createElement('a'); a.className = b.className; a.href = '#pdf-film-' + n; a.innerHTML = b.innerHTML;
            const p = $('.filmcard__p', a); if (p) p.textContent = 'Stills and link: Film ' + n + ', page ' + (toc.pageOf['pdf-film-' + n] || '…');
            b.replaceWith(a); report.filmcards++;
        }
        // 5. other controls cannot be pressed on paper
        for (const b of $$('main button, article button')) if (!b.querySelector('img, canvas, svg')) b.classList.add('pdf-hide');
        // 6. cover and contents in front, the closing part at the end
        main.insertAdjacentHTML('afterbegin', COVER + toc.html);
        main.insertAdjacentHTML('beforeend', toc.closing);
        // the targets the contents point to; the sheet of Fig. 13 gets an id
        const sheet = $('.f13'); if (sheet && !sheet.id) sheet.id = 'pdf-sheet';
        report.katex = $$('.katex').length; report.katexErrors = $$('.katex-error').length;
        report.ids = {};
        for (const s of $$('main > section[id], main > div[id], article > section[id], section.psec[id], .station[id], #pdf-films, .pdf-film')) {
            const hd = s.querySelector('h1, h2, h3'); report.ids[s.id] = hd ? hd.textContent.replace(/\s+/g, ' ').trim() : '';
        }
        report.figures = $$('figure.pfig, .pfig').length;
        return report;
    }, { CSS, COVER, FILMBLOCKS: filmBlocks(), CAP, ST, BASE, toc });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForFunction(() => Array.from(document.images).every(i => i.complete), null, { timeout: 120000 }).catch(() => log('some images not complete'));
    await page.emulateMedia({ media: 'print' });
    // anything wider than its box would be cut at the page edge: list it (check.py reports the list)
    info.overflow = await page.evaluate(() => {
        const out = [], W = document.querySelector('main').getBoundingClientRect().right + 1;
        for (const e of document.querySelectorAll('table, .ptab, .katex-display, .eq-rows, pre, .pdf-grid, img, figure')) {
            const r = e.getBoundingClientRect(); if (!r.width) continue;
            if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflowX !== 'visible' || r.right > W) {
                const sec = e.closest('section[id], .station[id], .pdf-film');
                out.push({ tag: e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : ''), in: sec ? sec.id : '', scroll: e.scrollWidth, box: e.clientWidth, right: Math.round(r.right), limit: Math.round(W) });
            }
        }
        return out.slice(0, 200);
    });
    await page.pdf({ path: file, format: 'A4', printBackground: true, preferCSSPageSize: true });
    await page.close();
    return info;
}

// the contents: built from the page's own headings (info.ids from the first pass), numbered from where Chromium put them
function makeToc(info, pageOf, subStart) {
    const T = id => (info && info.ids[id]) || id;
    const n = id => pageOf[id] ? String(pageOf[id]) : '';
    const E = [];   // [level, title, href, key]
    E.push([0, 'Start here', '#start', 'start']);
    E.push([0, 'Fig. 13: the sheet of 921 600 strikes', '#pdf-sheet', 'pdf-sheet']);
    E.push([0, 'The films panel', '#films', 'films']);
    E.push([0, 'The fifteen films, as stills', '#pdf-films', 'pdf-films']);
    for (let k = 1; k <= 15; k++) E.push([1, `Film ${k}: ${FILMS[k].title}`, `#pdf-film-${k}`, `pdf-film-${k}`]);
    for (const id of ['eye', 'straight', 'sixty', 'families', 'catalogue', 'ratios', 'inside']) E.push([0, T(id).replace(/^Act [IVX]+ · [^A-Z]*/, ''), '#' + id, id]);
    E.push([0, 'Interactive stations', '#shapes', 'shapes']);
    for (const [id, t] of [['shapes', 'Change the pendulum’s shape (#shapes)'], ['butterfly', 'The butterfly: one motion, three pictures (#butterfly)'], ['hunt', 'The hunt for periodic orbits (#hunt)'], ['catch', 'Catching a pattern (#catch)'], ['eye-live', 'The disc map watched for an hour (#eye-live, Figure 20.2)']]) E.push([1, t, '#' + id, id]);
    E.push([0, 'Lecture note: chapters 0 to 21, appendices A to C', '#paper', 'paper']);
    for (const c of ['0','1','2','3','4','5','6','7','8','9','10','11','12','13','14','15','16','17','18','19','20','21','a','b','c']) {
        const t = T('ch-' + c).replace(/^(\d\d|[ABC])(?=\S)/, m => (/\d/.test(m) ? 'Chapter ' + (+m) : 'Appendix ' + m) + ': ');
        E.push([1, t, '#ch-' + c, 'ch-' + c]);
    }
    E.push([0, 'The subpages and older film pages', '#pdf-subpages', 'pdf-subpages']);
    (subStart || []).forEach(s => E.push([1, s.title, `https://pdf.invalid/goto/${s.page}`, 'sub:' + s.name, s.page]));
    const html = `<section id="pdf-toc"><h2>Contents</h2><ol>${E.map(([l, t, h, key, pg]) =>
        `<li class="l${l}"><a href="${h}"><span class="t">${esc(t)}</span><span class="d"></span><span class="n">${pg || n(key)}</span></a></li>`).join('')}</ol></section>`;
    return { E, html };
}

function closing(subStart) {
    const subs = (CAP.subpages || []).map(s => `<li><b>${esc(s.title)}</b>: <a href="${s.url}">${s.url}</a>${subStart ? ', page ' + (subStart.find(x => x.name === s.name) || {}).page : ''}.</li>`).join('');
    const old = (CAP.stations || []).filter(s => s.id.startsWith('old-'));
    return `<section class="pdf-part" id="pdf-subpages"><div class="pdf-k">After the page</div><h2>The subpages and the older film pages</h2>
      <p>Three subpages keep their own notes; they follow this page, printed whole from the live site after their pictures had run
      for a while, so a picture shows one moment of a moving figure:</p><ul>${subs}
      <li><b>The derivation, 17 pages</b> (film 12 as lecture notes): <a href="${BASE}/simulations/fig13/straightening-derivation.pdf">${BASE}/simulations/fig13/straightening-derivation.pdf</a>, the last part of this book.</li></ul>
      <p>The films gallery, <a href="${BASE}/simulations/fig13/gallery.html">${BASE}/simulations/fig13/gallery.html</a>, is the player of the fifteen
      films shown above as stills; the stations' own pages (shapes, eye-live, live-catch) are the captures in the station entries.</p>
      <p>The butterfly dashboard still links to three older film pages, earlier versions of films 1, 2 and 3 of the panel. One capture of each:</p>
      ${grid(old.flatMap(s => s.shots.map(x => ({ file: x.file, cap: `<a href="${s.url}">${s.url.replace(BASE, '')}</a>` }))), 1080, 1920)}</section>`;
}

(async () => {
    const browser = await chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-gl=swiftshader', '--ignore-gpu-blocklist'] });
    const subPages = (CAP.subpages || []).map(s => ({ ...s, n: pdfPages(path.join(OUT, s.file)) }));
    const derivN = fs.existsSync(path.join(OUT, 'derivation.pdf')) ? pdfPages(path.join(OUT, 'derivation.pdf')) : 0;
    let pageOf = {}, info = null, mainN = 0, subStart = null, toc, prev = '';
    for (let pass = 1; pass <= 3; pass++) {
        toc = makeToc(info, pageOf, subStart);
        const file = path.join(OUT, 'main.pdf');
        info = await render(browser, { html: toc.html, closing: closing(subStart), pageOf }, file);
        mainN = pdfPages(file); pageOf = names(file);
        let p = mainN + 1; subStart = subPages.map(s => { const r = { name: s.name, title: s.title, page: p }; p += s.n; return r; });
        if (derivN) subStart.push({ name: 'derivation', title: 'The eye, derived step by step: the derivation PDF (17 pages)', page: p });
        const sig = JSON.stringify([mainN, toc.E.map(e => pageOf[e[3]] || e[4] || 0)]);
        log('pass', pass, mainN, 'pages', 'videos', JSON.stringify(info.videos.map(v => v.ok)), 'stations', JSON.stringify(info.stations), 'katex', info.katex, 'errors', info.katexErrors);
        if (pass > 1 && sig === prev) break;   // the numbers in the contents are where the targets landed
        prev = sig;
    }
    await browser.close();
    const entries = toc.E.map(([level, title, href, key, pg]) => ({ level, title, key, page: pg || pageOf[key] || null }));
    fs.writeFileSync(path.join(OUT, 'book.json'), JSON.stringify({ mainPages: mainN, subStart, entries, info, names: pageOf }, null, 1));
    log('main.pdf', mainN, 'pages');
})();
