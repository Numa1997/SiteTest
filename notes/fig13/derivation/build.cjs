// Typeset note.md (headings, paragraphs, **bold**, *italic*, `code`, tables, $inline$, $$display \tag{n}$$, @figure) to note.html with KaTeX,
// then print it to note.pdf (A4) in Chromium and save page images for checking.
const fs = require('fs'), katex = require('katex'), { chromium } = require('playwright');
const D = __dirname, src = fs.readFileSync(D + '/note.md', 'utf8');
const math = []; const keep = (tex, display) => { math.push(katex.renderToString(tex, { displayMode: display, throwOnError: true, strict: false, trust: false })); return `\u0000${math.length - 1}\u0000`; };
const inline = s => s.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => keep(t, true)).replace(/\$([^$\n]+?)\$/g, (_, t) => keep(t, false))
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\*(.+?)\*/g, '<i>$1</i>').replace(/`([^`]+)`/g, '<code>$1</code>');
const diagram = `<svg viewBox="0 0 360 330" width="300" xmlns="http://www.w3.org/2000/svg" font-family="Latin Modern Roman" font-size="15">
 <line x1="80" y1="40" x2="80" y2="300" stroke="#999" stroke-dasharray="4 4"/><line x1="40" y1="40" x2="300" y2="40" stroke="#444"/>
 <g fill="#444">${[0,1,2,3,4,5,6,7,8,9,10,11,12].map(i=>`<line x1="${44+i*20}" y1="40" x2="${36+i*20}" y2="32" stroke="#444"/>`).join('')}</g>
 <line x1="80" y1="40" x2="170" y2="190" stroke="#1c1518" stroke-width="7" stroke-linecap="round"/>
 <line x1="170" y1="190" x2="300" y2="270" stroke="#7a1f2b" stroke-width="7" stroke-linecap="round"/>
 <line x1="170" y1="190" x2="170" y2="310" stroke="#999" stroke-dasharray="4 4"/>
 <circle cx="80" cy="40" r="6" fill="#fff" stroke="#1c1518" stroke-width="2"/><circle cx="170" cy="190" r="6" fill="#fff" stroke="#1c1518" stroke-width="2"/>
 <circle cx="125" cy="115" r="4" fill="#1c1518"/><circle cx="235" cy="230" r="4" fill="#7a1f2b"/>
 <path d="M80 120 A80 80 0 0 0 121 109" fill="none" stroke="#1c1518"/><text x="92" y="140" font-style="italic">θ₁</text>
 <path d="M170 262 A72 72 0 0 0 230 227" fill="none" stroke="#7a1f2b"/><text x="196" y="278" font-style="italic" fill="#7a1f2b">θ₂</text>
 <text x="106" y="108" font-style="italic">r₁</text><text x="240" y="222" font-style="italic" fill="#7a1f2b">r₂</text>
 <text x="34" y="66">pin</text><text x="112" y="214">elbow</text><text x="20" y="320" font-size="13" fill="#666">upper rod: A, about the pin · lower rod: B, about the elbow</text>
</svg>`;
const figs = { diagram, eyes: `<div class="pair"><img src="eye-struck.webp" style="width:58%"><img src="eye-spin-fold.webp" style="width:38%"></div>` };
let html = '', para = [], table = null;
const flush = () => { if (para.length) { html += `<p>${inline(para.join(' '))}</p>\n`; para = []; } if (table) { html += '<table>' + table.map((r, i) => '<tr>' + r.map(c => i ? `<td>${inline(c)}</td>` : `<th>${inline(c)}</th>`).join('') + '</tr>').join('') + '</table>\n'; table = null; } };
for (const line of src.split('\n')) {
    const l = line.trim();
    if (!l) { flush(); continue; }
    if (l.startsWith('|')) { if (/^\|[-| ]+\|$/.test(l)) continue; (table = table || []).push(l.slice(1, -1).split(/(?<!\\)\|(?![^$]*\$[^$]*$)/).map(c => c.trim())); continue; }
    if (l.startsWith('# ')) { flush(); html += `<h1>${inline(l.slice(2))}</h1>\n`; continue; }
    if (l.startsWith('## ')) { flush(); html += `<h2>${inline(l.slice(3))}</h2>\n`; continue; }
    if (l.startsWith('@sub ')) { flush(); html += `<p class="sub">${inline(l.slice(5))}</p>\n`; continue; }
    if (l.startsWith('@abstract ')) { flush(); html += `<div class="abstract"><b>Summary.</b> ${inline(l.slice(10))}</div>\n`; continue; }
    if (l.startsWith('@figure ')) { flush(); const [_, k, ...cap] = l.split(' '); html += `<figure>${figs[k]}<figcaption>${inline(cap.join(' '))}</figcaption></figure>\n`; continue; }
    if (l.startsWith('$$') && l.endsWith('$$')) { flush(); html += `<div class="eq">${inline(l)}</div>\n`; continue; }
    para.push(l);
}
flush();
html = html.replace(/\u0000(\d+)\u0000/g, (_, i) => math[+i]);
const page = `<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="node_modules/katex/dist/katex.min.css"><style>
@font-face{font-family:'Latin Modern Roman';src:url(lmroman10-regular.woff2)}@font-face{font-family:'Latin Modern Roman';font-style:italic;src:url(lmroman10-italic.woff2)}
@font-face{font-family:'Latin Modern Roman';font-weight:bold;src:url(lmroman10-bold.woff2)}@font-face{font-family:'Latin Modern Roman';font-weight:bold;font-style:italic;src:url(lmroman10-bolditalic.woff2)}
@page{size:A4;margin:20mm 20mm 22mm}body{font-family:'Latin Modern Roman',serif;font-size:11.5pt;line-height:1.45;color:#111;text-align:justify;hyphens:auto}
h1{font-size:19pt;font-weight:normal;text-align:center;margin:0 0 4pt;line-height:1.2}p.sub{text-align:center;font-style:italic;margin:0 0 14pt}
.abstract{font-size:10.5pt;margin:0 6% 14pt;padding:8pt 10pt;border-top:0.6pt solid #888;border-bottom:0.6pt solid #888}
h2{font-size:13.5pt;font-weight:bold;margin:16pt 0 5pt;break-after:avoid}p{margin:0 0 7pt}.eq{margin:6pt 0 9pt;break-inside:avoid}
.katex-display{margin:0}.katex{font-size:1.06em}code{font-family:'Latin Modern Roman';font-style:italic}
figure{margin:10pt 0 12pt;text-align:center;break-inside:avoid}figcaption{font-size:10pt;text-align:left;margin-top:5pt}.pair{display:flex;gap:2%;justify-content:center;align-items:center}.pair img{display:block}
table{border-collapse:collapse;width:100%;font-size:10pt;margin:6pt 0 10pt;break-inside:avoid}th,td{border-bottom:0.5pt solid #bbb;padding:4pt 5pt;text-align:left;vertical-align:middle}th{border-bottom:1pt solid #333}
</style></head><body>${html}</body></html>`;
fs.writeFileSync(D + '/note.html', page);
(async () => { const b = await chromium.launch(), p = await b.newPage(); const errs = []; p.on('requestfailed', r => errs.push(r.url()));
  await p.goto('file://' + D + '/note.html', { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  console.log('fonts:', await p.evaluate(() => [...new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family))].join(', ')), '| failed requests:', errs.length ? errs : 'none');
  await p.pdf({ path: D + '/note.pdf', format: 'A4', printBackground: true, margin: { top: '20mm', bottom: '22mm', left: '20mm', right: '20mm' }, displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="width:100%;text-align:center;font-size:9px;color:#555;font-family:serif"><span class="pageNumber"></span></div>' });
  await b.close(); console.log('equations rendered:', math.length); })();
