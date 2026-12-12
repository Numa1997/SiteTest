"""Fig. 13 PDF, step 2: stills cut from the recorded films (MP4 in R2, read over the public https://phyeinusul.com/r2/ address).
No film is rendered again: ffmpeg seeks to a time and decodes the one frame there.
Usage: python3 tools/fig13/pdf/stills.py https://phyeinusul.com <out-dir>   -> <out>/mp4/<id>-<k>.jpg and <out>/stills.json"""
import json, os, subprocess, sys

BASE, OUT = sys.argv[1].rstrip('/'), sys.argv[2]
# the films as the page shows them today (never the older versions): id, R2 key, where it stands
FILMS = [
    ('fig10-2', 'data/fig13/fractal-time/runs/sweeps-films-canti48-v2/canti48-kick-smooth-v2.mp4', 'Figure 10.2'),
    ('film14', 'data/fig13/fractal-time/runs/film-combined-v2/fig13-one-kick-one-map-one-book-v2.mp4', 'Film 14'),
    ('film13', 'data/fig13/fractal-time/2026-12-08/films-ruler/09-a-ruler-for-the-pendulum.mp4', 'Film 13 (recording)'),
    ('fig20-4', 'data/fig13/fractal-time/2026-12-08/eye-in-time/eye-in-time-v4-1024.mp4', 'Figure 20.4'),
    ('film15', 'data/fig13/fractal-time/2026-12-07/film-c/fig13-a-swing-you-cant-predict.mp4', 'Film 15'),
]
def n_stills(s): return 8 if s < 60 else 12 if s < 150 else 16 if s < 300 else 20

os.makedirs(os.path.join(OUT, 'mp4'), exist_ok=True)
res = {'films': [], 'errors': []}
for fid, key, where in FILMS:
    url = f'{BASE}/r2/{key}'
    try:
        pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=width,height,codec_type',
                                        '-of', 'json', url], capture_output=True, text=True, timeout=300).stdout)
        dur = float(pr['format']['duration']); size = int(pr['format'].get('size', 0))
        v = [s for s in pr['streams'] if s.get('codec_type') == 'video'][0]
        W, H = int(v['width']), int(v['height'])
        n = n_stills(dur); stills = []
        for k in range(n):
            t = round((k + 0.5) / n * dur, 2)
            f = f'mp4/{fid}-{k:02d}.jpg'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', url, '-frames:v', '1', '-q:v', '3', os.path.join(OUT, f)],
                           check=True, timeout=300)
            stills.append({'t': t, 'file': f})
        res['films'].append({'id': fid, 'key': key, 'url': url, 'where': where, 'seconds': dur, 'bytes': size, 'W': W, 'H': H, 'stills': stills})
        print(fid, f'{dur:.1f} s', f'{W}x{H}', f'{size / 1e6:.1f} MB', n, 'stills', flush=True)
    except Exception as e:
        res['errors'].append({'item': fid, 'error': str(e)[:400]}); print('FAIL', fid, e, flush=True)
json.dump(res, open(os.path.join(OUT, 'stills.json'), 'w'), indent=1)
