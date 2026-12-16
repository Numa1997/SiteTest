"""One-page A4 CV generator. Content per language lives in cv_content.py;
design and accent colour are parameters, so each application gets its own variant.
Usage: python3 cv.py <variant> [sizes-json]; then python3 render.py <variant> <out.pdf>.
Variants are in VARIANTS below; an application-specific variant (own content, own accent colour) is added the same way
but kept out of this public repository."""
import sys, json, html
from pathlib import Path
from cv_content import CONTENT

HERE = Path(__file__).parent

FONTS = """
@font-face{font-family:'Plex';font-weight:400;src:url(fonts/ibm-plex-sans-latin-400-normal.woff2)}
@font-face{font-family:'Plex';font-weight:400;font-style:italic;src:url(fonts/ibm-plex-sans-latin-400-italic.woff2)}
@font-face{font-family:'Plex';font-weight:500;src:url(fonts/ibm-plex-sans-latin-500-normal.woff2)}
@font-face{font-family:'Plex';font-weight:600;src:url(fonts/ibm-plex-sans-latin-600-normal.woff2)}
@font-face{font-family:'Plex';font-weight:400;src:url(fonts/ibm-plex-sans-latin-ext-400-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:'Plex';font-weight:600;src:url(fonts/ibm-plex-sans-latin-ext-600-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:'Serif';src:url(fonts/instrument-serif-latin-400-normal.woff2)}
@font-face{font-family:'Serif';font-style:italic;src:url(fonts/instrument-serif-latin-400-italic.woff2)}
@font-face{font-family:'Mono';font-weight:400;src:url(fonts/ibm-plex-mono-latin-400-normal.woff2)}
@font-face{font-family:'Mono';font-weight:500;src:url(fonts/ibm-plex-mono-latin-500-normal.woff2)}
"""

CSS = """
:root{--acc:%(acc)s;--acc-soft:%(soft)s;--ink:#16191d;--ink2:#383e45;--mute:#6b727a;--rule:#d6dadf}
@page{size:A4;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:400 %(fs)spt/1.38 'Plex',sans-serif}
.page{width:210mm;height:297mm;padding:13mm 15mm 11mm 15mm;display:flex;flex-direction:column;overflow:hidden;position:relative}
.page::before{content:'';position:absolute;left:0;top:0;bottom:0;width:4.2mm;background:var(--acc)}
header{display:grid;grid-template-columns:1fr auto;align-items:end;gap:8mm;padding-bottom:3.2mm;border-bottom:1.1pt solid var(--acc)}
h1{font:400 31pt/0.95 'Serif',serif;margin:0;letter-spacing:-.005em}
.sub{font:500 7.6pt 'Mono',monospace;letter-spacing:.13em;text-transform:uppercase;color:var(--acc);margin-top:2.4mm}
.contact{font:400 8pt/1.55 'Plex',sans-serif;color:var(--ink2);text-align:right}
.contact a{color:var(--ink2);text-decoration:none}.contact b{font-weight:600;color:var(--acc)}
.profile{margin:3.4mm 0 0;font-size:%(pfs)spt;line-height:1.45;color:var(--ink2)}
h2{display:flex;align-items:center;gap:2.6mm;font:500 7.4pt 'Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--acc);margin:%(h2gap)smm 0 1.8mm}
h2::after{content:'';flex:1;border-top:.6pt solid var(--rule)}
.e{display:grid;grid-template-columns:25mm 1fr;column-gap:4mm;margin-bottom:%(egap)smm;break-inside:avoid}
.d{font:400 7.5pt/1.5 'Mono',monospace;color:var(--mute);padding-top:.25mm;white-space:nowrap}
.r{font-weight:600;font-size:%(rfs)spt}.o{color:var(--mute);font-weight:400}
ul{margin:.6mm 0 0;padding:0;list-style:none}
li{position:relative;padding-left:3.2mm;color:var(--ink2);margin-top:.35mm}
li::before{content:'';position:absolute;left:.3mm;top:1.55mm;width:1.3mm;height:1.3mm;background:var(--acc);opacity:.85}
.one{color:var(--ink2)}
.cols{display:grid;grid-template-columns:1.9fr 1fr;column-gap:7mm}
.kv{display:grid;grid-template-columns:23mm 1fr;column-gap:3mm;row-gap:.9mm}
.k{font:500 7.3pt/1.55 'Mono',monospace;color:var(--mute);text-transform:uppercase;letter-spacing:.06em}
.v{color:var(--ink2)}
.lang{display:grid;grid-template-columns:20mm 1fr;column-gap:3mm;row-gap:.9mm}
.lv{font:500 7.6pt/1.5 'Mono',monospace;color:var(--acc);background:var(--acc-soft);padding:0 1.6mm;border-radius:1.5pt;justify-self:start}
.foot{margin-top:auto;padding-top:2.4mm;border-top:.6pt solid var(--rule);display:flex;justify-content:space-between;font:400 7pt 'Mono',monospace;color:var(--mute);letter-spacing:.06em}
"""


def esc(s):
    return html.escape(s, quote=False).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")


def entry(e):
    out = [f'<div class="e"><div class="d">{esc(e["d"])}</div><div>']
    out.append(f'<div class="r">{esc(e["r"])}<span class="o"> · {esc(e["o"])}</span></div>')
    if e.get("b"):
        out.append("<ul>" + "".join(f"<li>{esc(b)}</li>" for b in e["b"]) + "</ul>")
    out.append("</div></div>")
    return "".join(out)


def build(c, acc, soft, sizes):
    p = []
    p.append(f'<header><div><h1>{esc(c["name"])}</h1><div class="sub">{esc(c["sub"])}</div></div>'
             f'<div class="contact">{"<br>".join(c["contact"])}</div></header>')
    p.append(f'<p class="profile">{esc(c["profile"])}</p>')
    for sec in c["sections"]:
        p.append(f'<h2>{esc(sec["h"])}</h2>')
        for e in sec["items"]:
            p.append(entry(e))
    # bottom block: skills left, languages + other right
    kv = "".join(f'<div class="k">{esc(k)}</div><div class="v">{esc(v)}</div>' for k, v in c["skills"])
    lang = "".join(f'<div class="v">{esc(n)}</div><div class="lv">{esc(l)}</div>' for n, l in c["langs"])
    p.append(f'<div class="cols"><div><h2>{esc(c["skills_h"])}</h2><div class="kv">{kv}</div></div>'
             f'<div><h2>{esc(c["langs_h"])}</h2><div class="lang">{lang}</div>'
             f'<h2>{esc(c["other_h"])}</h2><div class="one">{esc(c["other"])}</div></div></div>')
    p.append(f'<div class="foot"><span>{esc(c["foot_l"])}</span><span>{esc(c["foot_r"])}</span></div>')
    css = CSS % dict(acc=acc, soft=soft, **sizes)
    return (f'<!doctype html><html lang="{c["lang"]}"><head><meta charset="utf-8"><title>{esc(c["title"])}</title>'
            f'<style>{FONTS}{css}</style></head><body><div class="page">{"".join(p)}</div></body></html>')


VARIANTS = {
    "site_de": dict(content="de_site", acc="#7a1f2b", soft="#f6ecec",
                    neutral=[(" (Vectron)", ""), ("Masterstudium Physik (ohne Abschluss)", "Masterstudium (ohne Abschluss)")]),
    "site_en": dict(content="en_site", acc="#7a1f2b", soft="#f6ecec",
                    neutral=[(" (Vectron)", ""), ("Master's studies in Physics (not completed)", "Master's studies (not completed)")]),
}
SIZES = dict(fs="8.55", pfs="8.8", rfs="8.9", h2gap="3.6", egap="2.1")

if __name__ == "__main__":
    v = VARIANTS[sys.argv[1]]
    sizes = dict(SIZES)
    if len(sys.argv) > 2:
        sizes.update(json.loads(sys.argv[2]))
    html_out = build(CONTENT[v["content"]], v["acc"], v["soft"], sizes)
    for a, b in v.get("neutral", []):  # drop details not yet confirmed by the user from public versions
        html_out = html_out.replace(a, b)
    (HERE / f"cv_{sys.argv[1]}.html").write_text(html_out, encoding="utf-8")
    print("written", f"cv_{sys.argv[1]}.html")
