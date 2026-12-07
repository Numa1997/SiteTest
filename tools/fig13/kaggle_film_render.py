# Fig. 13: check and render an explainer film (an HTML page built from the skill explainer-film) on a Kaggle CPU session, not in a
# Claude container (Numa, 5 December 2026: "everything must run on Kaggle"). The launcher (tools/fig13/kaggle_film_launch.py) replaces
# @@FILES@@ with the page, its data and its fonts (zlib + base64). This script:
#   1. writes them under /kaggle/working/site/ with the repository's relative paths;
#   2. installs Playwright and Chromium (the notebook needs internet);
#   3. serves the folder over HTTP, opens the page with ?film=1, waits for window.__ready, and writes FILM.checks() to checks.json
#      (it stops if a check fails or the page throws an error);
#   4. saves the named still frames, then every frame as JPEG, and encodes the MP4 with ffmpeg (libx264, CRF 18, yuv420p, 30 fps,
#      index at the front), the settings of the skill's render_film.cjs; the frame rate is the page's FILM.fps if it has one, else 30.
# Files listed under __remote__ (6 December 2026) are downloaded from R2 and checked against their SHA-256 before the page opens.
import os, sys, json, zlib, base64, subprocess, time, threading, http.server, functools
OUT = '/kaggle/working'; SITE = os.path.join(OUT, 'site'); os.makedirs(SITE, exist_ok=True)
FILES = json.loads(zlib.decompress(base64.b64decode('@@FILES@@')).decode())
PAGE = FILES.pop('__page__'); NAME = FILES.pop('__name__'); STILLS = FILES.pop('__stills__'); REMOTE = FILES.pop('__remote__', [])
T0 = time.time()
def log(m):
    line = f'[{time.strftime("%H:%M:%S", time.gmtime(time.time() + 3600))} Berlin | {time.time() - T0:7.1f} s] {m}'; print(line, flush=True)
    open(os.path.join(OUT, 'progress.log'), 'a').write(line + '\n')
for rel, b64 in FILES.items():
    p = os.path.join(SITE, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(base64.b64decode(b64))
log(f'{len(FILES)} files written for {PAGE}')
import urllib.request, hashlib
for r in REMOTE:
    p = os.path.join(SITE, r['rel']); os.makedirs(os.path.dirname(p), exist_ok=True)
    data = urllib.request.urlopen(urllib.request.Request(r['url'], headers={'User-Agent': 'Mozilla/5.0 (fig13 film render)'}), timeout=600).read()
    assert hashlib.sha256(data).hexdigest() == r['sha256'], 'checksum ' + r['rel']; open(p, 'wb').write(data)
if REMOTE: log(f'{len(REMOTE)} data files fetched from R2, checksums match')
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'playwright==1.49.1'], check=True)
subprocess.run([sys.executable, '-m', 'playwright', 'install', '--with-deps', 'chromium'], check=True)
log('playwright and chromium installed')
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE)
class Quiet(Handler.func):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8766), functools.partial(Quiet, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
from playwright.sync_api import sync_playwright
url = f'http://127.0.0.1:8766/{PAGE}?film=1'
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append('console ' + m.text) if m.type == 'error' else None)
    t = time.time(); pg.goto(url); pg.wait_for_function('window.__ready === true', timeout=600000); log(f'page ready after {time.time() - t:.1f} s (simulation in the page)')
    total = pg.evaluate('FILM.frames()'); FPS = pg.evaluate('FILM.fps || 30'); scenes = pg.evaluate('FILM.scenes'); checks = pg.evaluate('FILM.checks()')
    json.dump(dict(page=PAGE, frames=total, fps=FPS, seconds=total / FPS, scenes=scenes, checks=checks, errors=errs), open(os.path.join(OUT, 'checks.json'), 'w'), indent=1)
    for c in checks: log(('PASS ' if c['pass'] else 'FAIL ') + c['name'] + ': ' + c['value'])
    if errs or not all(c['pass'] for c in checks): log('stopping: a check failed or the page reported an error: ' + json.dumps(errs)); raise SystemExit(1)
    os.makedirs(os.path.join(OUT, 'stills'), exist_ok=True); fr = os.path.join(OUT, 'frames'); os.makedirs(fr, exist_ok=True); st = pg.locator('#stage')
    for f in STILLS:
        pg.evaluate(f'renderFrame({f})'); st.screenshot(path=os.path.join(OUT, 'stills', f'f{f:05d}.png'))
    log(f'{len(STILLS)} stills saved')
    if pg.evaluate('!!FILM.stillsOnly'): log('stills only (a draft): no frames, no MP4'); b.close(); raise SystemExit(0)
    t = time.time()
    for f in range(total):
        pg.evaluate(f'renderFrame({f})'); st.screenshot(path=os.path.join(fr, f'{f:05d}.jpg'), type='jpeg', quality=92)
        if f % 300 == 0: log(f'frame {f} of {total} ({time.time() - t:.0f} s)')
    b.close()
mp4 = os.path.join(OUT, NAME + '.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fr, '%05d.jpg'), '-c:v', 'libx264', '-crf', '18', '-preset', 'slow',
                '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp4], check=True)
subprocess.run(['rm', '-rf', fr], check=True)
log(f'wrote {mp4}, {os.path.getsize(mp4)} bytes, {total} frames = {total / FPS:.1f} s at {FPS} fps')
