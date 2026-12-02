// Typeset the Fig. 13 lecture notes on the eye: straightening.md -> straightening.html -> straightening.pdf (A4, printed by Chromium).
//
// Run from the repository root:  NODE_PATH=<folder with katex and playwright in node_modules> node notes/fig13/derivation/build.cjs
// Fonts and KaTeX come from the site itself (public/fonts/lm, public/vendor/katex), so the PDF looks like the lecture notes on the page.
//
// Markup understood (one block per line, blocks separated by blank lines):
//   # Title                      @sub subtitle                @abstract text
//   @part I | Title | line under it            a part (act) heading on a new page
//   ## Title {#key}              numbered section             ### Title    unnumbered subsection
//   $$ tex $$ {#key}             numbered display equation    $$ tex $$    unnumbered
//   @figure key | caption        figs/key.svg, numbered       @box Title | text    a boxed key result
//   | a | b |                    table                        - item       list
//   @{key}                       the number of a section, equation or figure (write "(@{key})" for equations)
//   $tex$ inline maths, **bold**, *italic*, `code`; @pagebreak
const fs = require('fs'), path = require('path'), katex = require('katex'), { chromium } = require('playwright');
const D = __dirname, ROOT = path.resolve(D, '../../..'), SRC = path.join(D, 'straightening.md');
const src = fs.readFileSync(SRC, 'utf8');

// ---- first pass: numbers for sections, equations and figures
const num = {}; let nsec = 0, neq = 0, nfig = 0;
const claim = (k, v) => { if (k in num) throw new Error('key used twice: ' + k); num[k] = v; };
for (const line of src.split('\n')) {
    const l = line.trim();
    let m;
    if ((m = l.match(/^## .*\{#([\w:-]+)\}\s*$/))) claim(m[1], String(++nsec));
    else if (l.startsWith('## ')) ++nsec;
    if ((m = l.match(/^\$\$.*\$\$\s*\{#([\w:-]+)\}\s*$/))) claim(m[1], String(++neq));
    if ((m = l.match(/^@figure ([\w-]+)/))) claim('fig:' + m[1], String(++nfig));
}
const ref = s => s.replace(/@\{([\w:-]+)\}/g, (_, k) => { if (!(k in num)) throw new Error('unknown reference ' + k); return num[k]; });

// ---- inline markup
const math = [];
const keep = (tex, display) => { math.push(katex.renderToString(tex, { displayMode: display, throwOnError: true, strict: false, trust: false })); return `\u0000${math.length - 1}\u0000`; };
const inline = s => ref(s).replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => keep(t, true)).replace(/\$([^$\n]+?)\$/g, (_, t) => keep(t, false))
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g, '<a href="$2">$1</a>').replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\*(.+?)\*/g, '<i>$1</i>').replace(/`([^`]+)`/g, '<code>$1</code>');

// ---- second pass: blocks
let html = '', para = [], table = null, list = null, sec = 0, eq = 0, fig = 0;
const flush = () => {
    if (para.length) { html += `<p>${inline(para.join(' '))}</p>\n`; para = []; }
    if (table) { html += '<table>' + table.map((r, i) => '<tr>' + r.map(c => i ? `<td>${inline(c)}</td>` : `<th>${inline(c)}</th>`).join('') + '</tr>').join('') + '</table>\n'; table = null; }
    if (list) { html += '<ul>' + list.map(x => `<li>${inline(x)}</li>`).join('') + '</ul>\n'; list = null; }
};
for (const line of src.split('\n')) {
    const l = line.trim();
    if (!l) { flush(); continue; }
    if (l.startsWith('|')) { if (/^\|[-| :]+\|$/.test(l)) continue; (table = table || []).push(l.slice(1, -1).split(/(?<!\\)\|(?![^$]*\$[^$]*$)/).map(c => c.trim())); continue; }
    if (l.startsWith('- ')) { if (para.length) flush(); (list = list || []).push(l.slice(2)); continue; }
    if (l.startsWith('# ')) { flush(); html += `<h1>${inline(l.slice(2))}</h1>\n`; continue; }
    if (l.startsWith('@sub ')) { flush(); html += `<p class="sub">${inline(l.slice(5))}</p>\n`; continue; }
    if (l.startsWith('@abstract ')) { flush(); html += `<div class="abstract">${inline(l.slice(10))}</div>\n`; continue; }
    if (l === '@pagebreak') { flush(); html += '<div class="pb"></div>\n'; continue; }
    if (l.startsWith('@part ')) { flush(); const [n, t, u] = l.slice(6).split('|').map(x => x.trim()); html += `<div class="part"><div class="partn">${n === '-' ? 'Summary' : 'Act ' + n}</div><div class="partt">${inline(t)}</div>${u ? `<div class="partu">${inline(u)}</div>` : ''}</div>\n`; continue; }
    if (l.startsWith('## ')) { flush(); sec++; const t = l.slice(3).replace(/\s*\{#[\w:-]+\}\s*$/, ''); html += `<h2><span class="sn">${sec}</span>${inline(t)}</h2>\n`; continue; }
    if (l.startsWith('### ')) { flush(); html += `<h3>${inline(l.slice(4))}</h3>\n`; continue; }
    if (l.startsWith('@figure ')) {
        flush(); fig++; const [k, cap] = l.slice(8).split('|').map(x => x.trim());
        const svg = fs.readFileSync(path.join(D, 'figs', k + '.svg'), 'utf8').replace(/ width="\d+" height="\d+"/, ' style="width:100%;height:auto"');
        html += `<figure>${svg}<figcaption><b>Figure ${fig}.</b> ${inline(cap)}</figcaption></figure>\n`; continue;
    }
    if (l.startsWith('@box ')) { flush(); const i = l.indexOf('|'); html += `<div class="box"><div class="boxt">${inline(l.slice(5, i).trim())}</div>${inline(l.slice(i + 1).trim())}</div>\n`; continue; }
    let m;
    if ((m = l.match(/^\$\$([\s\S]+)\$\$\s*(\{#([\w:-]+)\})?\s*$/))) {
        flush(); let tex = ref(m[1]); if (m[3]) { eq++; tex += ` \\tag{${eq}}`; }
        html += `<div class="eq">${keep(tex, true)}</div>\n`; continue;
    }
    para.push(l);
}
flush();
html = html.replace(/\u0000(\d+)\u0000/g, (_, i) => math[+i]);
if (eq !== neq || fig !== nfig) throw new Error('numbering passes disagree');

const lm = path.join(ROOT, 'public/fonts/lm/'), kx = path.join(ROOT, 'public/vendor/katex/katex.min.css');
const page = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The eye of the double pendulum</title>
<link rel="stylesheet" href="file://${kx}"><style>
@font-face{font-family:'Latin Modern Roman';src:url(file://${lm}lmroman10-regular.woff2)}
@font-face{font-family:'Latin Modern Roman';font-style:italic;src:url(file://${lm}lmroman10-italic.woff2)}
@font-face{font-family:'Latin Modern Roman';font-weight:bold;src:url(file://${lm}lmroman10-bold.woff2)}
@font-face{font-family:'Latin Modern Roman';font-weight:bold;font-style:italic;src:url(file://${lm}lmroman10-bolditalic.woff2)}
body{font-family:'Latin Modern Roman',serif;font-size:11.5pt;line-height:1.45;color:#111;text-align:justify;hyphens:auto;margin:0}
h1{font-size:21pt;font-weight:normal;text-align:center;margin:30pt 0 6pt;line-height:1.2}p.sub{text-align:center;font-style:italic;margin:0 0 18pt}
.abstract{font-size:10.5pt;margin:0 5% 14pt;padding:9pt 12pt;border-top:.6pt solid #888;border-bottom:.6pt solid #888}
.part{break-before:page;margin:0 0 16pt;padding:0 0 10pt;border-bottom:1.2pt solid #7a1f2b}
.partn{font-size:11pt;letter-spacing:.18em;text-transform:uppercase;color:#7a1f2b}.partt{font-size:20pt;line-height:1.2;margin:4pt 0}.partu{font-style:italic;color:#444}
h2{font-size:14pt;font-weight:bold;margin:18pt 0 6pt;break-after:avoid}h2 .sn{display:inline-block;min-width:1.7em;color:#7a1f2b}
h3{font-size:11.5pt;font-weight:bold;margin:12pt 0 4pt;break-after:avoid}
p{margin:0 0 7pt}.eq{margin:6pt 0 9pt;break-inside:avoid}.katex-display{margin:0}.katex{font-size:1.05em}
code{font-family:'Latin Modern Roman';font-style:italic}a{color:#7a1f2b;text-decoration:none}ul{margin:0 0 8pt;padding-left:18pt}li{margin:0 0 3pt}
figure{margin:10pt 0 12pt;break-inside:avoid;text-align:center}figure svg{display:block;margin:0 auto;max-height:118mm}
figcaption{font-size:10pt;text-align:left;margin-top:5pt;line-height:1.35}
.box{break-inside:avoid;margin:9pt 0 11pt;padding:7pt 11pt;border:.8pt solid #7a1f2b;background:#fbf6f6}.boxt{font-weight:bold;color:#7a1f2b;margin-bottom:3pt}
table{border-collapse:collapse;width:100%;font-size:10pt;margin:6pt 0 10pt;break-inside:avoid}th,td{border-bottom:.5pt solid #bbb;padding:3.5pt 5pt;text-align:left;vertical-align:top}th{border-bottom:1pt solid #333}
.pb{break-after:page}
</style></head><body>${html}</body></html>`;
const OUTH = path.join(D, 'straightening.html'), OUTP = path.join(D, 'straightening.pdf');
fs.writeFileSync(OUTH, page);
(async () => {
    const b = await chromium.launch(), p = await b.newPage(); const failed = [];
    p.on('requestfailed', r => failed.push(r.url()));
    await p.goto('file://' + OUTH, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
    const fonts = await p.evaluate(() => [...new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family))].join(', '));
    const imgs = await p.evaluate(() => [...document.querySelectorAll('image')].map(i => i.getBBox().width > 0));
    await p.pdf({ path: OUTP, format: 'A4', printBackground: true, margin: { top: '20mm', bottom: '22mm', left: '22mm', right: '22mm' }, displayHeaderFooter: true,
        headerTemplate: '<span></span>', footerTemplate: '<div style="width:100%;text-align:center;font-size:9px;color:#555;font-family:serif"><span class="pageNumber"></span></div>' });
    await b.close();
    console.log(`sections ${nsec}, equations ${neq}, figures ${nfig}, formulas typeset ${math.length}`);
    console.log('fonts loaded:', fonts, '| failed requests:', failed.length ? failed : 'none', '| map pictures drawn:', imgs.join(','));
})();
