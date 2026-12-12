# Figure 10.2 of the Fig. 13 page (the curve-B film) repainted on the Fig. 13 colour scale v2 (12 December 2026).
# The first render (tools/fig13/sweep_film.py, R2 runs/sweeps-films-canti48/canti48-kick-smooth.mp4) used the 5 December scale of
# tools/fig13/watch_scale.py, which runs the other way (dark red = soonest); proof: notes/fig13/visuals-check/fig10-2-scale-proof.json
# (tools/fig13/curveb_v2/proof.py). This is sweep_film.py with three changes and nothing else:
#   1. every map is painted from its STORED t* with scale v2 (tools/fig13/curveb_v2/v2.py, the R2 scale file), never by changing old colours;
#   2. the colour bar is scale v2 from 0.3 s to 958 s, the part beyond this film's 31.9 s watch greyed as before;
#   3. two lines of legend in the band: what the colours mean, and the map's axes and the number line's quantity.
#   python3 tools/fig13/curveb_v2/film.py <sweep dir> <scale v2 json> <out.mp4> [seconds one way]
import sys, os, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(HERE, '..')); import watch_scale as WS
pos = WS.pos                                                                # log position 0.3 s .. 958 s, for the bar only
sys.path.insert(0, HERE); import v2
def colour(t, watch_s): return v2.colour(np.nan_to_num(np.asarray(t, float), nan=-1.0), watch_s)
def smooth(u): u = np.clip(u, 0, 1); return u * u * u * (u * (6 * u - 15) + 10)
to_lin = lambda c: (c / 255.0) ** 2.2
to_srgb = lambda l: np.clip(np.round(255 * np.clip(l, 0, 1) ** (1 / 2.2)), 0, 255).astype(np.uint8)
def font(size, mono=True):
    ttf = f'/tmp/plex-{"mono" if mono else "sans"}-400.ttf'
    if not os.path.exists(ttf):
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(os.environ.get('FIG13_FONTS', os.path.join(REPO, 'public/fonts')), 'ibm-plex-mono/ibm-plex-mono-400-latin.woff2' if mono else 'ibm-plex-sans/ibm-plex-sans-400-latin.woff2'))
        f.flavor = None; f.save(ttf)
    return ImageFont.truetype(ttf, size)

def main(d, sweep, kind, out, one_way=20.0, fps=60):
    m = json.load(open(os.path.join(d, f'S_{sweep}.json')))
    watch_s = m['RUN']['watch_units'] * math.sqrt(1 / m['g'])
    for f in m['frames']: assert abs(f['grid']['R'] ** 2 - 4 * f['E_top']) < 1e-6 * f['E_top'], f   # the legend's 'top edge: 4 x top energy'
    fr = sorted([f for f in m['frames'] if f['kind'] == kind], key=lambda r: r['k']); K = len(fr)
    par = np.array([f['lam'] if sweep == 'lam48' else f['mu'] for f in fr]); name = {'lam48': 'length ratio l2/l1', 'mu48': 'mass ratio m2/m1'}.get(sweep, 's')
    MU = np.array([f['mu'] for f in fr]); LAM = np.array([f['lam'] for f in fr])          # both ratios of every computed shape (task C, 7 Dec 2026)
    lin = [to_lin(colour(np.load(os.path.join(d, f['file'])), watch_s).astype(float)) for f in fr]   # linear light of each computed map
    H, W = lin[0].shape[:2]; sc = max(1, 1920 // W); pw, ph = W * sc, H * sc; SW = pw; SH = ph + 190; x0, y0 = 0, 0   # whole pixels: each start an sc x sc block
    F1, F2, F3 = font(30), font(22), font(40, mono=False)
    n1 = int(one_way * fps); hold = int(1.5 * fps); u_t = np.concatenate([np.zeros(hold), smooth(np.arange(n1) / (n1 - 1)), np.ones(hold), smooth(1 - np.arange(n1) / (n1 - 1))])
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{SW}x{SH}', '-r', str(fps), '-i', '-',
                           '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    bar = np.zeros((14, 600, 3), np.uint8); tb = np.exp(np.linspace(math.log(0.3), math.log(958), 600)); bar[:] = colour(tb, 1e9)[None]
    nT = len(u_t)
    for fi, u in enumerate(u_t):
        fade = min(1.0, fi / fps, (nT - 1 - fi) / fps); fade = float(smooth(np.array(fade)))
        x = u * (K - 1); k = min(int(x), K - 2); f = x - k
        pic = to_srgb((1 - f) * lin[k] + f * lin[k + 1]) if f > 1e-9 else to_srgb(lin[k] if x < K - 1 else lin[K - 1])
        exact = f < 1e-9 or f > 1 - 1e-9; kk = k + (1 if f > 0.5 else 0)
        val = math.exp((1 - f) * math.log(par[k]) + f * math.log(par[k + 1]))
        frame = np.zeros((SH, SW, 3), np.uint8); frame[:] = (11, 11, 18)
        frame[y0:y0 + ph, x0:x0 + pw] = pic.repeat(sc, 0).repeat(sc, 1)
        im = Image.fromarray(frame); g = ImageDraw.Draw(im); ty = y0 + ph + 14
        mu_v = math.exp((1 - f) * math.log(MU[k]) + f * math.log(MU[k + 1])); lam_v = math.exp((1 - f) * math.log(LAM[k]) + f * math.log(LAM[k + 1]))
        g.text((x0 + 24, ty), f'lower rod: length {lam_v:.3f} m, mass {mu_v:.3f} kg', font=F3, fill=(245, 241, 234))
        # the pendulum at this shape, top left over the map: upper rod 1 m and 1 kg (white), lower rod lam_v m (length to scale), its width
        # growing as the square root of its mass mu_v (orange); the scale is fixed, so lengths compare across the whole film
        px0, py0, S = x0 + 40, y0 + 40, 84; g.rectangle([px0 - 20, py0 - 20, px0 + 300, py0 + S * (1 + LAM.max()) + 30], fill=(13, 8, 9), outline=(90, 80, 78))
        cx = px0 + 90; g.line([cx, py0, cx, py0 + S], fill=(245, 241, 234), width=10)
        g.line([cx, py0 + S, cx, py0 + S * (1 + lam_v)], fill=(255, 176, 122), width=int(max(3, min(26, 9 * math.sqrt(mu_v)))))
        g.ellipse([cx - 7, py0 - 7, cx + 7, py0 + 7], fill=(185, 165, 155)); g.ellipse([cx - 7, py0 + S - 7, cx + 7, py0 + S + 7], fill=(13, 8, 9), outline=(245, 241, 234), width=2)
        g.text((cx + 26, py0 + S * 0.4), '1 m, 1 kg', font=F2, fill=(217, 205, 196)); g.text((cx + 26, py0 + S * (1 + lam_v / 2)), f'{lam_v:.2f} m\n{mu_v:.2f} kg', font=F2, fill=(255, 176, 122))
        g.text((x0 + 24, ty + 52), (f'computed shape {kk + 1} of {K}' if exact else f'cross-fade of computed shapes {k + 1} and {k + 2}')
               + f'   ·   watch {watch_s:.1f} s', font=F2, fill=(217, 205, 196))
        bx = x0 + pw - 700; im.paste(Image.fromarray(bar), (bx, ty + 8)); used = int(600 * pos(watch_s))
        g.rectangle([bx + used, ty + 8, bx + 600, ty + 22], fill=(42, 40, 52))
        for t in (0.3, 3, 20, 96, 300, 958):
            xx = bx + int(599 * pos(t)); g.line([xx, ty + 22, xx, ty + 28], fill=(217, 205, 196)); g.text((xx - 14, ty + 30), f'{t:g} s', font=F2, fill=(185, 165, 155))
        leg = f'yellow soonest · dark red latest · black: not parted in {watch_s:.1f} s'
        g.text((SW - 24 - g.textlength(leg, font=F2), ty + 60), leg, font=F2, fill=(217, 205, 196))
        g.text((x0 + 24, ty + 94), 'map: across spin X, up fold Y; top edge = 4 x this shape\'s top energy  ·  line below: m2/m1 = l1/l2', font=F2, fill=(185, 165, 155))
        # the parameter's number line: log axis, a tick per computed shape, the dot at the present value, its value riding on it
        lx0, lx1, ly = x0 + 24, x0 + pw - 24, ty + 132; lo, hi = math.log(par[0]), math.log(par[-1]); X = lambda v: lx0 + (lx1 - lx0) * (math.log(v) - lo) / (hi - lo)
        g.line([lx0, ly, lx1, ly], fill=(120, 108, 104), width=2)
        for i, pv in enumerate(par):
            xx = X(pv); big = i in (0, K - 1) or abs(pv - 1) < 1e-9
            g.line([xx, ly - (9 if big else 5), xx, ly + (9 if big else 5)], fill=(217, 205, 196) if big else (150, 138, 132), width=2 if big else 1)
        for pv in (par[0], 1.0, par[-1]): g.text((X(pv) - 18, ly + 14), f'{pv:g}', font=F2, fill=(185, 165, 155))
        xd = X(val); g.ellipse([xd - 9, ly - 9, xd + 9, ly + 9], fill=(226, 162, 170), outline=(245, 241, 234), width=2)
        if fade < 1: im = Image.fromarray((np.asarray(im).astype(np.float32) * fade).astype(np.uint8))
        ff.stdin.write(np.asarray(im).tobytes())
    ff.stdin.close(); ff.wait(); print(out, os.path.getsize(out), len(u_t), 'frames')

if __name__ == '__main__':
    a = sys.argv[1:]; v2.load(a[1]); main(a[0], 'canti48', 'kick', a[2], *(float(x) for x in a[3:4]))
