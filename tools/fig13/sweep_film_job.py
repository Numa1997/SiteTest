# Fig. 13, task C: make the smooth film of every sweep found in <in> (S_<sweep>.json + its kick maps) with tools/fig13/sweep_film.py, on
# Kaggle CPU (tools/fig13/kaggle_cpu_launch.py ... --pack tools/fig13/sweep_film.py,tools/fig13/watch_scale.py). The house fonts are fetched
# from the live site (https://phyeinusul.com/fonts/...), the same files the repository holds.
import sys, os, glob, json, subprocess, urllib.request
IN, OUT = sys.argv[1], sys.argv[2]; FD = os.path.join(IN, 'fonts')
for rel in ('ibm-plex-mono/ibm-plex-mono-400-latin.woff2', 'ibm-plex-sans/ibm-plex-sans-400-latin.woff2'):
    os.makedirs(os.path.dirname(os.path.join(FD, rel)), exist_ok=True)
    open(os.path.join(FD, rel), 'wb').write(urllib.request.urlopen(urllib.request.Request('https://phyeinusul.com/fonts/' + rel, headers={'User-Agent': 'Mozilla/5.0 (fig13 film job)'})).read())
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'fonttools', 'brotli'], check=True)
env = dict(os.environ, FIG13_FONTS=FD)
for mf in sorted(glob.glob(os.path.join(IN, 'S_*.json'))):
    sweep = json.load(open(mf))['sweep']
    subprocess.run([sys.executable, os.path.join(IN, 'scripts', 'sweep_film.py'), IN, sweep, 'kick', os.path.join(OUT, f'{sweep}-kick-smooth.mp4')], check=True, env=env)
