"""House look of the book's figures: Latin Modern lettering (the book's own text font), the site's ink, wine and night colours."""
import matplotlib
matplotlib.use('pdf')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import glob

LM = '/usr/share/texmf/fonts/opentype/public/lm/'
for f in glob.glob(LM + '*.otf'): fm.fontManager.addfont(f)
plt.rcParams.update({
    'font.family': 'Latin Modern Roman', 'font.size': 8.5, 'mathtext.fontset': 'cm',
    'axes.linewidth': 0.5, 'axes.edgecolor': '#1c1518', 'axes.labelcolor': '#1c1518', 'text.color': '#1c1518',
    'xtick.color': '#1c1518', 'ytick.color': '#1c1518', 'xtick.major.width': 0.5, 'ytick.major.width': 0.5,
    'xtick.major.size': 2.5, 'ytick.major.size': 2.5, 'xtick.direction': 'in', 'ytick.direction': 'in',
    'axes.spines.top': False, 'axes.spines.right': False, 'pdf.fonttype': 42, 'savefig.transparent': True,
    'axes.facecolor': 'none', 'figure.facecolor': 'none', 'lines.solid_capstyle': 'round'})

INK, WINE, NIGHT, PAPER = '#1c1518', '#7a1f2b', '#140d10', '#fbf8f3'
ROSE, GOLD, BLUE, MUTED, GREY = '#e2a2aa', '#ffd27a', '#8ce6ff', '#b9a59b', '#8a7e78'
GOLD_D, BLUE_D = '#b07d0c', '#2a7690'          # the gold and blue darkened for light paper
V2 = ['#ffe94a', '#ff9a2e', '#ff6b5e', '#d01020', '#6a0010', '#5a000c']   # Fig. 13 scale v2: earliest -> latest (then black)
MONO = 'Latin Modern Mono Prop Light'
MM = 1 / 25.4


def fig(w_mm, h_mm, **kw):
    return plt.figure(figsize=(w_mm * MM, h_mm * MM), **kw)


def save(f, path):
    f.savefig(path, bbox_inches='tight', pad_inches=0.015)
    plt.close(f)
