"""Fill Table D.1 of notes/fig13/readability/chapters/D-kaggle.md from the six record notebooks (reads files, runs nothing).
Usage: python3 tools/fig13/kaggle_pdf/page_d.py"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jobs

MD = pathlib.Path(__file__).resolve().parents[3] / 'notes/fig13/readability/chapters/D-kaggle.md'


def cell(s):
    return (s or '').replace('|', '/').replace('\n', ' ').strip()


def table():
    rows = ['| Run | What it computed | Machine, wall time | Commit |', '|---|---|---|---|']
    for nb in jobs.load():
        for j in nb['jobs']:
            what = cell(j['what']).replace('kg m^2/s', 'kg·m²/s').replace(' x ', ' × ')
            mach = cell(j['machine']).replace('GPU T4 x2', '2×T4').replace('GPU (a T4 was given)', '1×T4')
            rows.append('| %s | %s | %s, %s | `%s` |' % (cell(j['name']), what, mach, cell(j['wall']) or 'not timed', cell(j['commit'])))
    return '\n'.join(rows)


s = MD.read_text(encoding='utf8')
s = re.sub(r'<!-- jobs-table -->.*?<!-- /jobs-table -->', lambda m: '<!-- jobs-table -->\n' + table() + '\n<!-- /jobs-table -->', s, flags=re.S)
MD.write_text(s, encoding='utf8')
print('table written,', table().count('\n') - 1, 'rows')
