# Fig. 13, the combined film (tools/fig13/gift/fractal-watch-wall.html): write the Kaggle CPU render request.
#   python3 tools/fig13/kaggle_combined_launch.py SLUG OUT.json STILLS [draft]
# Packs the four pages, fonts and the renderer (tools/fig13/kaggle_film_render.py); the data of the three films and of the new scenes are
# fetched by the notebook from R2 into the folders the pages read (watch/, strobe/, wall/, combined/), each checked against its SHA-256.
# With "draft" the page is opened as ?draft=1: its pending numbers are allowed, every frame says DRAFT, and only the stills are rendered.
import sys, os, json, zlib, base64
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
slug, out, stills = sys.argv[1:4]; draft = len(sys.argv) > 4 and sys.argv[4] == 'draft'
G = 'tools/fig13/gift/'; R2 = os.path.join(REPO, 'notes/fig13/runs/r2/')
pages = [G + p for p in ('fractal-watch-wall.html', 'fractal-watch.html', 'fractal-strobe.html', 'fractal-wall.html')]
fonts = ['public/fonts/instrument-serif/instrument-serif-400-latin.woff2', 'public/fonts/ibm-plex-sans/ibm-plex-sans-400-latin.woff2',
         'public/fonts/ibm-plex-mono/ibm-plex-mono-400-latin.woff2']
files = {rel: base64.b64encode(open(os.path.join(REPO, rel), 'rb').read()).decode() for rel in pages + fonts}
remote = []
def take(index, folder, strip='', only=None):
    for e in json.load(open(R2 + index))['files']:
        f = e['file']
        if strip and not f.startswith(strip): continue
        if only and f not in only: continue
        remote.append(dict(rel=G + folder + f[len(strip):], url='https://phyeinusul.com/r2/' + e['key'], sha256=e['sha256']))
DATA = os.environ.get('FIG13_FILM_DATA', 'film-data-full-eye.json')   # the films' data rebuilt from the full tails (film_data_refresh.py)
for folder in ('watch/', 'strobe/', 'wall/', 'combined/'): take(DATA, folder, folder)
take(DATA, 'wall/', 'strobe/', only={'strobe/eye.webp', 'strobe/leaf.png'})   # the wall film reads the same eye and leaf pictures
files.update(__page__=pages[0] + ('?draft=1&' if draft else ''), __name__='fig13-one-kick-one-map-one-book' + ('-draft' if draft else ''),
             __stills__=[int(x) for x in stills.split(',')], __remote__=remote)
blob = base64.b64encode(zlib.compress(json.dumps(files).encode(), 9)).decode()
src = open(os.path.join(REPO, 'tools/fig13/kaggle_film_render.py')).read().replace('@@FILES@@', blob); compile(src, 'render', 'exec')
json.dump(dict(slug=slug, text=src, language='python', kernelType='script', isPrivate=True, enableGpu=False, enableInternet=True,
               sessionTimeoutSeconds=43200, kernelExecutionType='SaveAndRunAll', newTitle=slug.split('/')[-1]), open(out, 'w'))
print(out, len(src), 'characters,', len(remote), 'remote files')
