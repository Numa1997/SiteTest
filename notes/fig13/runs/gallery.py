# Writes notes/fig13/PLOTS.md: every picture, film and interactive page of the Fig. 13 fractal-time work stored in R2, with its link,
# grouped by index. Reads every *r2-index*.json under notes/fig13 and notes/fig13/runs/r2/*.json. Run again after any new upload.
import json, glob, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(REPO); EXT = ('.png', '.jpg', '.jpeg', '.webp', '.mp4', '.html', '.svg', '.gif')
idx = sorted(set(glob.glob('notes/fig13/**/*r2-index*.json', recursive=True) + glob.glob('notes/fig13/runs/r2/*.json')))
out = ['# Fig. 13: every picture, film and interactive page, with its link', '',
       'Written by `notes/fig13/runs/gallery.py` from the R2 indexes; run it again after any upload. Links open from phyeinusul.com',
       '(R2 bucket `phyein-usul-runs`, served under `/r2/`). Arrays are listed in `notes/fig13/RUNS.md`, not here.', '']
total = 0
for f in idx:
    d = json.load(open(f)); fl = [x for x in d.get('files', []) if isinstance(x, dict) and x.get('key', '').lower().endswith(EXT)]
    if not fl: continue
    out += [f'## {os.path.relpath(f, "notes/fig13")} ({len(fl)})', '', (d.get('note') or '').strip(), '']
    for x in sorted(fl, key=lambda x: x['key']):
        out.append(f"- [{x.get('file') or x['key'].rsplit('/', 1)[1]}](https://phyeinusul.com/r2/{x['key']}) · {x['size'] / 1e6:.2f} MB")
    out.append(''); total += len(fl)
out.insert(4, f'{total} items in {len([1 for f in idx])} indexes.'); out.insert(5, '')
open('notes/fig13/PLOTS.md', 'w').write('\n'.join(out) + '\n'); print(total, 'items')
