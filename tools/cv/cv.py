"""One-page A4 CV generator: experience first, tools named inside each job, a timeline with a circle at the start and a bar at the end of each entry.
Content per language lives in cv_content.py. Usage: python3 cv.py site_de|site_en (writes cv_<name>.html); then python3 render.py <name> <out.pdf>."""
import sys, json, html, re
from pathlib import Path

HERE = Path(__file__).parent
LM = "../../public/fonts/lm"

FONTS = f"""
@font-face{{font-family:'Plex';font-weight:400;src:url(fonts/ibm-plex-sans-latin-400-normal.woff2)}}
@font-face{{font-family:'Plex';font-weight:500;src:url(fonts/ibm-plex-sans-latin-500-normal.woff2)}}
@font-face{{font-family:'Plex';font-weight:600;src:url(fonts/ibm-plex-sans-latin-600-normal.woff2)}}
@font-face{{font-family:'Plex';font-weight:400;src:url(fonts/ibm-plex-sans-latin-ext-400-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:'Plex';font-weight:600;src:url(fonts/ibm-plex-sans-latin-ext-600-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:'Serif';src:url(fonts/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:'Mono';font-weight:400;src:url(fonts/ibm-plex-mono-latin-400-normal.woff2)}}
@font-face{{font-family:'Mono';font-weight:500;src:url(fonts/ibm-plex-mono-latin-500-normal.woff2)}}
@font-face{{font-family:'LM';src:url({LM}/lmroman10-regular.woff2)}}
@font-face{{font-family:'LM';font-style:italic;src:url({LM}/lmroman10-italic.woff2)}}
@font-face{{font-family:'LM';font-weight:700;src:url({LM}/lmroman10-bold.woff2)}}
"""

CSS = """
:root{--wine:#7a1f2b;--green:#2f4a3a;--beige:#f5f1ea;--rule:#9a9a9a;--ink:#1c1518;--ink2:#3a322e;--mute:#7d726b}
@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:10mm 13mm 8mm;display:flex;flex-direction:column;overflow:hidden;page-break-after:always}
header{padding:0 0 3mm;border-bottom:1.2pt solid #3a3a3a;display:grid;grid-template-columns:1fr auto;gap:6mm;align-items:center}
h1{font:400 29pt/1 'Serif',serif;margin:0}
.sub{font:500 7.8pt 'Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--wine);margin-top:2mm}
.langs{font:400 8.4pt 'Plex',sans-serif;color:var(--ink2);margin-top:1.6mm}
.contact{font:400 8.3pt/1.6 'Plex',sans-serif;color:var(--ink2);text-align:right}
.contact b{color:var(--wine);font-weight:600}
h2{font:500 8pt 'Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--wine);margin:%(h2)smm 0 2mm;display:flex;gap:2.5mm;align-items:center}
h2::after{content:'';flex:1;border-top:.7pt solid var(--rule)}
.e{display:grid;grid-template-columns:31mm 1fr;column-gap:0;break-inside:avoid}
.e{margin-bottom:%(eg)smm;position:relative}
.e>div:last-child{position:relative;padding:0 0 2.4mm 4.2mm}
.tl{position:absolute;display:block;box-sizing:border-box}
.tl-s{left:calc(31mm - .95mm);top:1.568mm;width:1.9mm;height:1.9mm;border-radius:50%%;background:#fff;border:.9pt solid var(--wine);z-index:3}
.tl-l{left:calc(31mm - .5px);width:1px;top:2.518mm;bottom:calc(.6mm + 1px);background:#b8b8b8;z-index:1}
.tl-e{left:calc(31mm - 1.2mm);width:2.4mm;height:2px;bottom:.6mm;background:var(--wine);z-index:2}
.e>.d{padding-top:.4mm}

.r{font:600 9pt 'Plex',sans-serif}.o{font:400 9.2pt 'Plex',sans-serif;color:var(--mute)}
.d{font:500 7.8pt 'Mono',monospace;color:var(--wine);white-space:nowrap}
ul{margin:1.2mm 0 0;padding:0;list-style:none}
li{position:relative;padding-left:3.6mm;font:400 %(fs)spt/1.32 'LM',serif;color:var(--ink2);margin-top:%(lg)smm}
li::before{content:'';position:absolute;left:.4mm;top:1.5mm;width:1.4mm;height:1.4mm;border-radius:50%%;background:var(--wine)}
li b{font-weight:700;color:var(--ink)}
.edu{display:grid;grid-template-columns:31mm 1fr;row-gap:1.6mm;column-gap:4.2mm;font:400 9pt 'Plex',sans-serif;color:var(--ink2)}
.edu .d{padding-top:.3mm}
.rows{display:grid;grid-template-columns:27mm 1fr;row-gap:2.2mm;column-gap:3mm}
.rows .d{padding-top:.4mm}.r2{font:600 9pt 'Plex',sans-serif}.t{font:400 %(fs)spt/1.3 'LM',serif;color:var(--ink2);margin-top:.5mm}
.note{font:400 8.4pt/1.4 'Plex',sans-serif;color:var(--ink2)}
li a,.o a,.note a{color:inherit;text-decoration:underline;text-decoration-color:var(--wine);text-decoration-thickness:.6pt;text-underline-offset:.5mm}
.nw{white-space:nowrap}.contact a{color:inherit;text-decoration:none}.contact b a{color:var(--wine)}
.foot{margin-top:auto;padding-top:2mm;border-top:.7pt solid var(--rule);display:flex;justify-content:space-between;font:400 7.2pt 'Mono',monospace;color:var(--mute)}
"""


def esc(s):
    """Escape text; <b> stays bold; {{label|url}} becomes a link (a clickable link in the PDF, underlined in wine)."""
    s = html.escape(s, quote=False).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")
    return re.sub(r"\{\{(.+?)\|(.+?)\}\}", lambda m: f'<a href="{m.group(2)}" class="nw">{m.group(1)}</a>', s)


def card(e):
    b = "".join(f"<li>{esc(x)}</li>" for x in e["b"])
    return (f'<div class="e"><span class="tl tl-s"></span><span class="tl tl-l"></span><span class="tl tl-e"></span><div class="d">{esc(e["d"])}</div><div><span class="r">{esc(e["r"])}</span>'
            f'<span class="o"> · {esc(e["o"])}</span><ul>{b}</ul></div></div>')


def page(c, sections, foot, first, sizes):
    p = []
    if first:
        p.append(f'<header><div><h1>{esc(c["name"])}</h1><div class="sub">{esc(c["sub"])}</div>'
                 f'<div class="langs">{esc(c["langs"])}</div></div>'
                 f'<div class="contact">{"<br>".join(c["contact"])}</div></header>')
    for s in sections:
        p.append(f'<h2>{esc(s["h"])}</h2>')
        if s.get("edu"):
            p.append('<div class="edu">' + "".join(f'<div class="d">{esc(d)}</div><div>{esc(t)}</div>' for d, t in s["edu"]) + '</div>')
        elif s.get("rows"):
            p.append('<div class="rows">' + "".join(f'<div class="d">{esc(d)}</div><div><span class="r2">{esc(r)}</span><span class="o"> · {esc(o)}</span><div class="t">{esc(t)}</div></div>' for d, r, o, t in s["rows"]) + '</div>')
        elif s.get("note"):
            p.append(f'<div class="note">{esc(s["note"])}</div>')
        else:
            p.extend(card(e) for e in s["items"])
    p.append(f'<div class="foot"><span>{esc(foot[0])}</span><span>{esc(foot[1])}</span></div>')
    return f'<div class="page">{"".join(p)}</div>'


def build(c, sizes):
    css = CSS % sizes
    pages = "".join(page(c, secs, foot, i == 0, sizes) for i, (secs, foot) in enumerate(c["pages"]))
    return (f'<!doctype html><html lang="{c["lang"]}"><head><meta charset="utf-8"><title>{esc(c["title"])}</title>'
            f'<style>{FONTS}{css}</style></head><body>{pages}</body></html>')


if __name__ == "__main__":
    from cv_content import CONTENT
    name = sys.argv[1]
    sizes = dict(fs="8.8", lg="0.6", eg="1.4", h2="2.6")
    if len(sys.argv) > 2:
        sizes.update(json.loads(sys.argv[2]))
    (HERE / f"cv_{name}.html").write_text(build(CONTENT[name], sizes), encoding="utf-8")
    print("written", f"cv_{name}.html")
