"""Put Part V of the Fig. 13 lecture note into the page (organiser thread, 7 December 2026). Run once:
    python3 tools/fig13/organiser/part5_figures.py && python3 tools/fig13/organiser/integrate.py
Inserts tools/fig13/organiser/part5.html (with its two figures) after Part IV, adds Part V to both contents lists, the abstract and the
films panel (film 14). Every replacement must match exactly once; nothing on the page is removed.
After that first run the article is kept by tools/fig13/build_page.py, which reads part5.html as Part V: edit part5.html, then run build_page.py."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[3]; HERE = pathlib.Path(__file__).parent
P = ROOT / 'public/simulations/momentum-spirographs.html'; s = P.read_text()
assert 'id="part-v"' not in s, 'Part V is already on the page'
def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
part = (HERE / 'part5.html').read_text().replace('@FIG_WATCH@', (HERE / 'fig-watch.svg').read_text()).replace('@FIG_WIDTH@', (HERE / 'fig-width.svg').read_text())
# 1. Part V after the last section of Part IV
once('                    </section>\n                </div>\n            </div>\n        </article>',
     '                    </section>\n\n' + part.rstrip('\n') + '\n                </div>\n            </div>\n        </article>')
# 2. the note's contents
toc = ['<li class="toc-part">Part V · The parting time: a fractal in time</li>']
for m in re.finditer(r'<section class="psec" id="(t-[a-z-]+)">\s*<h3><span class="psec__n">(\d+)</span>([^<]+)', part):
    toc.append(f'<li><a href="#{m[1]}"><span>{m[2]}</span>{m[3]}</a></li>')
assert len(toc) == 15, len(toc)
once('                        <li><a href="#c-src"><span>39</span>Further reading</a></li>\n',
     '                        <li><a href="#c-src"><span>39</span>Further reading</a></li>\n' + ''.join('                        ' + t + '\n' for t in toc))
# 3. the abstract
once('The note has four parts: the sheet and the eye; the one strike that draws a butterfly; the hunt for the strikes whose drawings close; and the motor that takes a chaotic pendulum, sets it on the butterfly and lets go.',
     'The note has five parts: the sheet and the eye; the one strike that draws a butterfly; the hunt for the strikes whose drawings close; the motor that takes a chaotic pendulum, sets it on the butterfly and lets go; and the parting time, how long twins take to part, timed for millions of strikes and watched for up to 958 s, which shows calm islands with fractal edges, the place of the strikes among all motions, a ruler (the Jacobi metric) that explains why calm motions stay calm, and chaos that survives at high energy only on four thinning trunks.')
# 4. the page's contents (top) and the films panel
once('<li><a href="#films">The films</a></li>', '<li><a href="#films">The films</a></li><li><a href="#part-v">The parting time</a></li>')
once('Thirteen films, drawn live in your browser while they play: the gift, the butterfly built by hand, the catch, and the pictures around them.',
     'Fourteen films: thirteen drawn live in your browser while they play (the gift, the butterfly built by hand, the catch, and the pictures around them) and the fourteenth, the parting-time map, played from its recording.')
once('<span class="films__len">9:03</span></button></li>\n',
     '<span class="films__len">9:03</span></button></li>\n                    <li><button type="button" data-part="14" class="is-tall"><img src="../images/fig13/films/14.webp" alt="" loading="lazy" width="480" height="853"><span class="films__t"><b class="films__n">14</b>One kick, one map, one book: the parting time</span><span class="films__len">6:22</span></button></li>\n')
P.write_text(s); print('Part V written into', P.relative_to(ROOT))
