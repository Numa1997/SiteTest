"""Render cv_<name>.html to PDF and PNG; report whether the content fits one A4 page."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
name = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else str(HERE / f"cv_{name}.pdf")
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
    pg.goto((HERE / f"cv_{name}.html").as_uri())
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(500)
    m = pg.evaluate("""() => { const pe = document.querySelector('.page'); const f = pe.querySelector('.foot').getBoundingClientRect().top;
        const kids = [...pe.children].filter(k => !k.classList.contains('foot'));
        return {pages: document.querySelectorAll('.page').length, scroll: pe.scrollHeight, page: pe.clientHeight,
                slack: Math.round(f - kids[kids.length-1].getBoundingClientRect().bottom)}; }""")
    print(m)
    pg.screenshot(path=str(HERE / f"cv_{name}.png"))
    pg.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
    if m["pages"] != 1 or m["scroll"] > m["page"] or m["slack"] < 0:
        sys.exit("OVERFLOW: shorten the content until it fits one A4 page")
