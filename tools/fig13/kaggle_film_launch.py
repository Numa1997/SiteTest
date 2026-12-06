# Fig. 13: pack a film page, its data and fonts into tools/fig13/kaggle_film_render.py and write the Kaggle save request (CPU, internet on,
# private) to a JSON file; the push itself is one curl to api.kaggle.com (kernels.KernelsApiService/SaveKernel).
#   python3 tools/fig13/kaggle_film_launch.py PAGE NAME SLUG OUT.json still,still,... [R2_INDEX.json DIR]
# With R2_INDEX.json and DIR (6 December 2026): the files of that R2 index are not packed but fetched by the notebook from
# https://phyeinusul.com/r2/<key> into DIR (relative to the repository root), checked against their SHA-256; for data too large to pack.
# PAGE and the files are given relative to the repository root, so the page's relative links (../../../public/fonts/...) still work.
import sys, os, json, zlib, base64
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
page, name, slug, out, stills = sys.argv[1:6]
d = os.path.dirname(page)
extra = {'tools/fig13/gift/crowds.html': ['tools/fig13/gift/crowds.json'], 'tools/fig13/gift/ellipse.html': ['tools/fig13/gift/crowds.json'], 'tools/fig13/gift/dome.html': ['tools/fig13/gift/crowds.json'], 'tools/fig13/gift/trajectory.html': ['tools/fig13/gift/crowds.json'], 'tools/fig13/gift/islands.html': ['tools/fig13/gift/topology_film.json']}.get(page, [])
fonts = ['public/fonts/instrument-serif/instrument-serif-400-latin.woff2', 'public/fonts/ibm-plex-sans/ibm-plex-sans-400-latin.woff2',
         'public/fonts/ibm-plex-mono/ibm-plex-mono-400-latin.woff2']
files = {rel: base64.b64encode(open(os.path.join(REPO, rel), 'rb').read()).decode() for rel in [page] + extra + fonts}
files.update(__page__=page, __name__=name, __stills__=[int(x) for x in stills.split(',')])
if len(sys.argv) > 7:
    idx = json.load(open(sys.argv[6])); files['__remote__'] = [dict(rel=os.path.join(sys.argv[7], e['file']), url='https://phyeinusul.com/r2/' + e['key'], sha256=e['sha256']) for e in idx['files']]
blob = base64.b64encode(zlib.compress(json.dumps(files).encode(), 9)).decode()
src = open(os.path.join(REPO, 'tools/fig13/kaggle_film_render.py')).read().replace('@@FILES@@', blob)
compile(src, 'render', 'exec')
json.dump(dict(slug=slug, text=src, language='python', kernelType='script', isPrivate=True, enableGpu=False, enableInternet=True,
               sessionTimeoutSeconds=5400, kernelExecutionType='SaveAndRunAll', newTitle='Fig 13 films'), open(out, 'w'))
print(out, len(src), 'characters')
