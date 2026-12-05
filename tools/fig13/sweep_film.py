# Fig. 13: a smooth film of a parameter sweep (lam48 or mu48), 60 frames a second; the map at whole-pixel scale (1920 x 1080 for the kick map), a 120 px band below.
# Motion as in 3Blue1Brown's manim: the parameter moves continuously, eased by smootherstep 6u^5 - 15u^4 + 10u^3 (manimlib's "smooth"),
# slow at both ends, there and back. Between two computed shapes the picture is a cross-fade of their two stored maps in linear light,
# weighted by the position between them; the label says "cross-fade" whenever the picture is not one computed shape. Each computed map is
# painted from its stored t* (one start per pixel, shown 2 x 2 per pixel, no smoothing) on the red variant of the fixed scale below.
#   python3 tools/fig13/sweep_film.py <sweep dir> <sweep> <kind> <out.mp4> [seconds one way]
import sys, os, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
# The fixed scale of watch_scale.py with its blues turned to reds (Numa, 5 December 2026); green (300 s) and yellow (958 s) unchanged.
ANCH = [(0.3, (0.16, 0.04, 0.05)), (3.0, (0.48, 0.08, 0.09)), (20.0, (0.80, 0.18, 0.14)), (96.0, (0.98, 0.56, 0.46)),
        (300.0, (0.40, 0.85, 0.45)), (958.0, (0.99, 0.91, 0.15))]
def pos(t): return np.clip(np.log(np.clip(t, 0.3, 958.0) / 0.3) / math.log(958.0 / 0.3), 0, 1)
XS = np.array([pos(a) for a, _ in ANCH]); RGB = np.array([c for _, c in ANCH]) * 255
def colour(t, watch_s):
    t = np.asarray(t, float); u = pos(t); rgb = np.stack([np.interp(u, XS, RGB[:, k]) for k in range(3)], -1)
    rgb[(t < 0) | (t > watch_s * (1 + 1e-9))] = 0; return np.round(rgb).astype(np.uint8)
def smooth(u): u = np.clip(u, 0, 1); return u * u * u * (u * (6 * u - 15) + 10)
to_lin = lambda c: (c / 255.0) ** 2.2
to_srgb = lambda l: np.clip(np.round(255 * np.clip(l, 0, 1) ** (1 / 2.2)), 0, 255).astype(np.uint8)
def font(size, mono=True):
    ttf = f'/tmp/plex-{"mono" if mono else "sans"}-400.ttf'
    if not os.path.exists(ttf):
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(REPO, 'public/fonts', 'ibm-plex-mono/ibm-plex-mono-400-latin.woff2' if mono else 'ibm-plex-sans/ibm-plex-sans-400-latin.woff2'))
        f.flavor = None; f.save(ttf)
    return ImageFont.truetype(ttf, size)

def main(d, sweep, kind, out, one_way=20.0, fps=60):
    m = json.load(open(os.path.join(d, f'S_{sweep}.json'))); watch_s = m['RUN']['watch_units'] * math.sqrt(1 / m['g'])
    fr = sorted([f for f in m['frames'] if f['kind'] == kind], key=lambda r: r['k']); K = len(fr)
    par = np.array([f['lam'] if sweep == 'lam48' else f['mu'] for f in fr]); name = 'length ratio l2/l1' if sweep == 'lam48' else 'mass ratio m2/m1'
    lin = [to_lin(colour(np.load(os.path.join(d, f['file'])), watch_s).astype(float)) for f in fr]   # linear light of each computed map
    H, W = lin[0].shape[:2]; sc = max(1, 1920 // W); pw, ph = W * sc, H * sc; SW = pw; SH = ph + 120; x0, y0 = 0, 0   # whole pixels: each start an sc x sc block
    F1, F2, F3 = font(30), font(22), font(40, mono=False)
    n1 = int(one_way * fps); hold = int(1.5 * fps); u_t = np.concatenate([np.zeros(hold), smooth(np.arange(n1) / (n1 - 1)), np.ones(hold), smooth(1 - np.arange(n1) / (n1 - 1))])
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{SW}x{SH}', '-r', str(fps), '-i', '-',
                           '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    bar = np.zeros((14, 600, 3), np.uint8); tb = np.exp(np.linspace(math.log(0.3), math.log(958), 600)); bar[:] = colour(tb, 1e9)[None]
    for u in u_t:
        x = u * (K - 1); k = min(int(x), K - 2); f = x - k
        pic = to_srgb((1 - f) * lin[k] + f * lin[k + 1]) if f > 1e-9 else to_srgb(lin[k] if x < K - 1 else lin[K - 1])
        exact = f < 1e-9 or f > 1 - 1e-9; kk = k + (1 if f > 0.5 else 0)
        val = math.exp((1 - f) * math.log(par[k]) + f * math.log(par[k + 1]))
        frame = np.zeros((SH, SW, 3), np.uint8); frame[:] = (11, 11, 18)
        frame[y0:y0 + ph, x0:x0 + pw] = pic.repeat(sc, 0).repeat(sc, 1)
        im = Image.fromarray(frame); g = ImageDraw.Draw(im); ty = y0 + ph + 14
        g.text((x0 + 24, ty), f'{name} = {val:.4f}', font=F3, fill=(245, 241, 234))
        g.text((x0 + 24, ty + 52), (f'computed shape {kk + 1} of {K}' if exact else f'cross-fade of computed shapes {k + 1} and {k + 2}')
               + f'   ·   watch {watch_s:.1f} s', font=F2, fill=(217, 205, 196))
        bx = x0 + pw - 640; im.paste(Image.fromarray(bar), (bx, ty + 8)); used = int(600 * pos(watch_s))
        g.rectangle([bx + used, ty + 8, bx + 600, ty + 22], fill=(42, 40, 52))
        for t in (0.3, 3, 20, 96, 300, 958):
            xx = bx + int(599 * pos(t)); g.line([xx, ty + 22, xx, ty + 28], fill=(217, 205, 196)); g.text((xx - 14, ty + 30), f'{t:g} s', font=F2, fill=(185, 165, 155))
        ff.stdin.write(np.asarray(im).tobytes())
    ff.stdin.close(); ff.wait(); print(out, os.path.getsize(out), len(u_t), 'frames')

if __name__ == '__main__':
    a = sys.argv[1:]; main(a[0], a[1], a[2], a[3], *(float(x) for x in a[4:5]))
