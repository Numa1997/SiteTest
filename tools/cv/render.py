"""Render cv_<variant>.html to PDF and PNG; report whether the content fits one A4 page."""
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
    pg.wait_for_timeout(400)
    m = pg.evaluate("""() => { const pgEl = document.querySelector('.page');
        const foot = document.querySelector('.foot'); const cols = document.querySelector('.cols');
        return {page: pgEl.clientHeight, scroll: pgEl.scrollHeight,
                colsBottom: cols.getBoundingClientRect().bottom, footTop: foot.getBoundingClientRect().top,
                fonts: [...document.fonts].filter(f=>f.status==='loaded').length}; }""")
    print(m, "FITS" if m["scroll"] <= m["page"] and m["colsBottom"] <= m["footTop"] else "OVERFLOW",
          "slack px:", round(m["footTop"] - m["colsBottom"]))
    pg.screenshot(path=str(HERE / f"cv_{name}.png"), full_page=False)
    pg.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
    if m["scroll"] > m["page"] or m["colsBottom"] > m["footTop"]:
        sys.exit("OVERFLOW: shorten the content or the sizes until it fits one A4 page")
