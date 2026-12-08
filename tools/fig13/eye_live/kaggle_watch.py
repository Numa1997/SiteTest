# Fig. 13, eye watch on Kaggle CPU (Numa, 8 Dec 2026: "Kaggle CPU, resumed from R2"; stop at 7200 s). A Kaggle script kernel, built by
# kaggle_launch.py, which fills in the @@...@@ fields. It
#   1. clones this repository at a pinned commit (only tools/fig13/eye_live and the two IBM Plex fonts the pictures use);
#   2. downloads from R2 (https://phyeinusul.com/r2/...) the run's setup, the newest stored checkpoint and colour scale v2, each checked
#      against its SHA-256;
#   3. runs engine.py from that checkpoint to STOP_S, no uploads (Kaggle has no R2 keys), pictures on; if the session's wall clock comes
#      near its limit it asks the engine to stop at its next checkpoint (RUN/PAUSE), so a later run resumes from there;
#   4. runs live.py once (stream chunks and picture numbers) and writes land.json: every file that goes to R2, its key under
#      data/fig13/fractal-time/eye-live/v1/ and its SHA-256; transit.py kaggle then stores them (checkpoints every 500 s and the last one,
#      every picture and its numbers, every stream chunk, the log, timing.json).
# Everything stays in /kaggle/working/run, so the output holds the whole run even when only part of it goes to R2.
import hashlib, json, os, shutil, subprocess, sys, threading, time, urllib.request, glob
COMMIT = '@@COMMIT@@'; CKPT = '@@CKPT@@'; CKPT_SHA = '@@CKPT_SHA@@'; SETUP_SHA = '@@SETUP_SHA@@'; SCALE_SHA = '@@SCALE_SHA@@'
STOP_S = float(os.environ.get('EYE_STOP_S', '@@STOP_S@@')); TAG = '@@TAG@@'
WALL_LIMIT_S = float(os.environ.get('EYE_WALL_S', 11.0 * 3600))     # Kaggle CPU sessions end at 12 h; stop asking at 11 h
BASE = os.environ.get('EYE_BASE', '/kaggle'); WORK = f'{BASE}/working'; RUN = f'{WORK}/run'; CODE = f'{BASE}/tmp/SiteTest'
LOCAL = os.environ.get('EYE_LOCAL_R2')                                # test only: a folder standing in for R2
SITE = 'https://phyeinusul.com/r2/'; PFX = 'data/fig13/fractal-time/eye-live/v1/'; SCALE = 'data/fig13/scale-tests/2026-12-08/fig13-scale-v2.json'
T0 = time.time(); os.makedirs(f'{RUN}/ckpt', exist_ok=True); os.makedirs(f'{BASE}/tmp', exist_ok=True)
def log(m):
    line = time.strftime('%Y-%m-%d %H:%M:%S UTC ') + m; print(line, flush=True)
    open(f'{WORK}/progress.log', 'a').write(line + '\n')
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def fetch(key, dst, want):
    if LOCAL: shutil.copyfile(os.path.join(LOCAL, key.replace('/', '__')), dst)
    else:
        req = urllib.request.Request(SITE + key, headers={'User-Agent': 'phyein-usul-kaggle'})
        for i in range(4):
            try:
                with urllib.request.urlopen(req, timeout=300) as r, open(dst, 'wb') as f: shutil.copyfileobj(r, f); break
            except Exception as ex: log(f'fetch {key}: {ex!r}'); time.sleep(10 * (i + 1))
    got = sha(dst); assert got == want, f'{key}: SHA-256 {got} is not {want}'; log(f'fetched {key} ({os.path.getsize(dst)} bytes, SHA-256 checked)')

# ---- 1. machine and code
log(f'cpus {os.cpu_count()}; ' + subprocess.run("lscpu | grep -m1 'Model name'", shell=True, capture_output=True, text=True).stdout.strip())
if not os.path.exists(f'{CODE}/.git'):
    subprocess.run(['git', 'clone', '-q', '--filter=blob:none', '--no-checkout', 'https://github.com/Numa1997/SiteTest.git', CODE], check=True)
    subprocess.run(['git', 'sparse-checkout', 'set', '--no-cone', '/tools/fig13/eye_live/', '/public/fonts/ibm-plex-sans/', '/public/fonts/ibm-plex-mono/'], cwd=CODE, check=True)
    subprocess.run(['git', 'checkout', '-q', COMMIT], cwd=CODE, check=True)
T = f'{CODE}/tools/fig13/eye_live'; log(f'code at {COMMIT}')
# ---- 2. inputs from R2
if not os.path.exists(f'{RUN}/setup.npz'):
    fetch(PFX + 'setup/setup.npz', f'{RUN}/setup.npz', SETUP_SHA); open(f'{RUN}/setup.sha256', 'w').write(SETUP_SHA + '\n')
cp = f'{RUN}/ckpt/{CKPT}'
if not os.path.exists(cp): fetch(PFX + 'state/' + CKPT, cp, CKPT_SHA); open(cp[:-4] + '.sha256', 'w').write(CKPT_SHA + '\n')
fetch(SCALE, f'{BASE}/tmp/fig13-scale-v2.json', SCALE_SHA)
env = dict(os.environ, EYELIVE_BUILD=f'{BASE}/tmp', EYELIVE_SCALE=f'{BASE}/tmp/fig13-scale-v2.json', EYELIVE_NO_UPLOAD='1', EYELIVE_ONCE='1')
k0 = int(CKPT[1:-4])
# ---- 3. the watch
def guard():
    while eng.poll() is None:
        if time.time() - T0 > WALL_LIMIT_S and not os.path.exists(f'{RUN}/PAUSE'):
            open(f'{RUN}/PAUSE', 'w').close(); log('wall clock near the session limit: the engine stops at its next checkpoint')
        time.sleep(30)
log(f'engine from {CKPT} to {STOP_S:g} s')
eng = subprocess.Popen([sys.executable, 'engine.py', RUN, '--pictures', '--no-upload', '--stop-s', str(STOP_S)], cwd=T, env=env,
                       stdout=open(f'{WORK}/engine.out', 'a'), stderr=subprocess.STDOUT)
threading.Thread(target=guard, daemon=True).start()
last = ''
while eng.poll() is None:
    time.sleep(60)
    try:
        l = open(f'{RUN}/run.log').read().splitlines()[-1]
        if l != last: last = l; log('engine: ' + l)
    except Exception: pass
log(f'engine exit {eng.returncode}')
# ---- 4. stream, picture numbers, land.json
r = subprocess.run([sys.executable, 'live.py', RUN], cwd=T, env=env, capture_output=True, text=True); log('live.py: ' + (r.stdout + r.stderr)[-1500:])
ks = sorted(int(os.path.basename(p)[1:-4]) for p in glob.glob(f'{RUN}/ckpt/k*.npz'))
files = []
def add(p, rel): files.append(dict(name=os.path.basename(p), rel=rel, sha256=sha(p), size=os.path.getsize(p)))
for k in ks:
    if k > k0 and (k % 1200000 == 0 or k == ks[-1]): add(f'{RUN}/ckpt/k{k:010d}.npz', f'state/k{k:010d}.npz')
for p in sorted(glob.glob(f'{RUN}/pics/t*.png') + glob.glob(f'{RUN}/pics/t*.json')): add(p, 'pics/' + os.path.basename(p))
for p in sorted(glob.glob(f'{RUN}/stream/c*.bin') + glob.glob(f'{RUN}/stream/c*.json')): add(p, 'stream/' + os.path.basename(p))
shutil.copyfile(f'{RUN}/run.log', f'{WORK}/run-{TAG}.log'); add(f'{WORK}/run-{TAG}.log', f'logs/run-{TAG}.log')
tm = dict(tag=TAG, commit=COMMIT, cpus=os.cpu_count(), from_step=k0, to_step=ks[-1], from_s=k0 * 0.05 / 120, to_s=ks[-1] * 0.05 / 120,
          wall_s=time.time() - T0, engine_exit=eng.returncode, stopped_early=os.path.exists(f'{RUN}/PAUSE'))
json.dump(tm, open(f'{WORK}/timing-{TAG}.json', 'w'), indent=1); add(f'{WORK}/timing-{TAG}.json', f'runs/{TAG}-timing.json')
names = [f['name'] for f in files]; assert len(names) == len(set(names)), 'two files share a name'
json.dump(dict(files=files, timing=tm), open(f'{WORK}/land.json', 'w'), indent=1)
log(f'land.json: {len(files)} files; {json.dumps(tm)}')
