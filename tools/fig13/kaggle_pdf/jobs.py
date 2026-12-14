"""The jobs of the six Fig. 13 record notebooks (tools/kaggle/figures/fig-13/<slug>/<slug>.ipynb), read without running anything:
the JOBS table of each notebook's second cell is a Python literal, read with json.loads (it is written as JSON). One source for the page appendix D,
the computation PDF and the notes.   python3 jobs.py   prints the count."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, '..', '..', 'kaggle', 'figures', 'fig-13')
ORDER = ['fig-13-chaos-map', 'fig-13-parting-time', 'fig-13-energy-stack', 'fig-13-pendulum-shapes', 'fig-13-eye-long-watch',
         'fig-13-islands']
KAGGLE_SLUG = {'fig-13-chaos-map': 'fig-13-chaos-map-mean-twin-gap', 'fig-13-parting-time': 'fig-13-parting-time-of-the-twins',
               'fig-13-energy-stack': 'fig-13-energy-stack-the-trees', 'fig-13-pendulum-shapes': 'fig-13-other-pendulum-shapes-mu-lam',
               'fig-13-eye-long-watch': 'fig-13-the-eye-watched-to-3900-s', 'fig-13-islands': 'fig-13-islands-at-40-j'}


def load():
    out = []
    for slug in ORDER:
        nb = json.load(open(os.path.join(FIG, slug, slug + '.ipynb')))
        meta = json.load(open(os.path.join(FIG, slug, 'kernel-metadata.json')))
        src = ''.join(nb['cells'][1]['source'])
        jobs = json.loads(src.split("JOBS = ", 1)[1])
        out.append(dict(slug=slug, kaggle=KAGGLE_SLUG[slug], title=meta['title'], jobs=list(jobs.values())))
    return out


def seconds(w):
    """'8,663 s' -> 8663; '~39,600 s' -> 39600; anything else -> None."""
    w = w.replace('~', '').replace(',', '').strip()
    return int(w[:-2]) if w.endswith(' s') and w[:-2].isdigit() else None


if __name__ == '__main__':
    nb = load(); print(sum(len(n['jobs']) for n in nb), 'jobs in', len(nb), 'notebooks')
