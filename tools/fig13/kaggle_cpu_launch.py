# Fig. 13: run one data script on a Kaggle CPU session (Numa, 7 December 2026: every computation on Kaggle, none in the Claude container).
#   python3 tools/fig13/kaggle_cpu_launch.py SCRIPT SLUG OUT.json R2_INDEX.json:file[,file...] [R2_INDEX.json:file ...] [--pack a.py,b.py]
# A name may be renamed on arrival: index.json:assets/data.json=strobe_data.json (default: the last part of its path).
# --pack: repository files written as text into in/scripts/ before SCRIPT runs (helpers it calls).
# The notebook downloads the named files of each R2 index from https://phyeinusul.com/r2/<key> into /kaggle/working/in/, checks each
# against its SHA-256, runs SCRIPT with arguments "in out" and leaves its outputs in /kaggle/working/out/. Write the request to OUT.json;
# the push is one POST to api.kaggle.com (kernels.KernelsApiService/SaveKernel).
import sys, os, json
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
script, slug, out = sys.argv[1:4]
args = sys.argv[4:]; pack = []
if '--pack' in args: i = args.index('--pack'); pack = args[i + 1].split(','); args = args[:i] + args[i + 2:]
want = []
for spec in args:
    idx, names = spec.split(':'); ren = dict((n.split('=') + [n.split('=')[0].split('/')[-1]])[:2] for n in names.split(',')); d = json.load(open(idx))
    for e in d['files']:
        if e['file'] in ren: want.append(dict(file=ren[e['file']], url='https://phyeinusul.com/r2/' + e['key'], sha256=e['sha256']))
    missing = set(ren) - {e['file'] for e in d['files']}
    if missing: raise SystemExit(f'{idx}: not in the index: {missing}')
head = f'''import os, sys, json, hashlib, urllib.request, subprocess, time
IN, OUT = '/kaggle/working/in', '/kaggle/working/out'; os.makedirs(IN, exist_ok=True); os.makedirs(OUT, exist_ok=True)
for r in {json.dumps(want)}:
    data = urllib.request.urlopen(urllib.request.Request(r['url'], headers={{'User-Agent': 'Mozilla/5.0 (fig13 data job)'}}), timeout=900).read()
    assert hashlib.sha256(data).hexdigest() == r['sha256'], 'checksum ' + r['file']; open(os.path.join(IN, r['file']), 'wb').write(data)
    print('fetched', r['file'], len(data), flush=True)
os.makedirs(os.path.join(IN, 'scripts'), exist_ok=True)
for name, text in PACK.items(): open(os.path.join(IN, 'scripts', name), 'w').write(text)
sys.argv = ['job', IN, OUT]
'''
packed = {os.path.basename(f): open(os.path.join(REPO, f)).read() for f in pack}
src = 'PACK = ' + repr(packed) + '\n' + head + open(os.path.join(REPO, script)).read()
compile(src, 'job', 'exec')
json.dump(dict(slug=slug, text=src, language='python', kernelType='script', isPrivate=True, enableGpu=False, enableInternet=True,
               sessionTimeoutSeconds=7200, kernelExecutionType='SaveAndRunAll', newTitle=slug.split('/')[-1]), open(out, 'w'))
print(out, len(src), 'characters,', len(want), 'inputs')
