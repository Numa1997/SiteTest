# Fig. 13: run one data script on a Kaggle CPU session (Numa, 7 December 2026: every computation on Kaggle, none in the Claude container).
#   python3 tools/fig13/kaggle_cpu_launch.py SCRIPT SLUG OUT.json R2_INDEX.json:file[,file...] [R2_INDEX.json:file ...]
# The notebook downloads the named files of each R2 index from https://phyeinusul.com/r2/<key> into /kaggle/working/in/, checks each
# against its SHA-256, runs SCRIPT with arguments "in out" and leaves its outputs in /kaggle/working/out/. Write the request to OUT.json;
# the push is one POST to api.kaggle.com (kernels.KernelsApiService/SaveKernel).
import sys, os, json
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
script, slug, out = sys.argv[1:4]
want = []
for spec in sys.argv[4:]:
    idx, names = spec.split(':'); names = names.split(','); d = json.load(open(idx))
    for e in d['files']:
        if e['file'] in names: want.append(dict(file=e['file'], url='https://phyeinusul.com/r2/' + e['key'], sha256=e['sha256']))
    missing = set(names) - {e['file'] for e in d['files']}
    if missing: raise SystemExit(f'{idx}: not in the index: {missing}')
head = f'''import os, sys, json, hashlib, urllib.request, subprocess, time
IN, OUT = '/kaggle/working/in', '/kaggle/working/out'; os.makedirs(IN, exist_ok=True); os.makedirs(OUT, exist_ok=True)
for r in {json.dumps(want)}:
    data = urllib.request.urlopen(urllib.request.Request(r['url'], headers={{'User-Agent': 'Mozilla/5.0 (fig13 data job)'}}), timeout=900).read()
    assert hashlib.sha256(data).hexdigest() == r['sha256'], 'checksum ' + r['file']; open(os.path.join(IN, r['file']), 'wb').write(data)
    print('fetched', r['file'], len(data), flush=True)
sys.argv = ['job', IN, OUT]
'''
src = head + open(os.path.join(REPO, script)).read()
compile(src, 'job', 'exec')
json.dump(dict(slug=slug, text=src, language='python', kernelType='script', isPrivate=True, enableGpu=False, enableInternet=True,
               sessionTimeoutSeconds=7200, kernelExecutionType='SaveAndRunAll', newTitle=slug.split('/')[-1]), open(out, 'w'))
print(out, len(src), 'characters,', len(want), 'inputs')
