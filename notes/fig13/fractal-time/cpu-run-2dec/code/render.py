import numpy as np, sys, math
from PIL import Image, ImageDraw, ImageFont
UNIT = math.sqrt(1/9.8)
def colour(T, TMAX):
    # log t* in natural units from 0.5 to TMAX/UNIT: cream (fast) -> rose -> wine (slow); never parted: the night ground
    T0 = 1.5; u = np.log(np.clip(T, T0, None)/T0)/np.log(TMAX/T0); u = np.clip(u, 0, 1)
    stops = np.array([[255, 246, 234], [242, 196, 109], [226, 162, 170], [176, 72, 92], [70, 90, 170], [140, 230, 255]], float); xs = np.linspace(0, 1, len(stops))
    rgb = np.stack([np.interp(u, xs, stops[:, k]) for k in range(3)], -1)
    rgb[~np.isfinite(T)] = [20, 13, 16]; return rgb.astype(np.uint8)
def picture(npz, out, title, scale=2):
    z = np.load(npz); T = z['T']; TMAX = float(z['TMAX']); img = Image.fromarray(colour(T, TMAX)).resize((T.shape[1]*scale, T.shape[0]*scale), Image.NEAREST)
    W, Hh = img.size; pad = 70; bar = 120; can = Image.new('RGB', (W + 2*pad, Hh + pad + bar + 60), (20, 13, 16)); can.paste(img, (pad, pad))
    d = ImageDraw.Draw(can); fs = ImageFont.truetype('instrument-serif-400-latin.ttf', 40); fm = ImageFont.truetype('ibm-plex-mono-400-latin.ttf', 20); fl = ImageFont.truetype('ibm-plex-sans-400-latin.ttf', 22)
    d.text((pad, 14), title, font=fs, fill=(245, 241, 234))
    c1, c2, w, h = [float(z[k]) for k in ('c1', 'c2', 'w', 'h')]
    d.text((pad, pad + Hh + 8), f'p1 from {c1 - w/2:.7g} to {c1 + w/2:.7g} across,  p2 from {c2 - h/2:.7g} to {c2 + h/2:.7g} up  (kg m2/s)', font=fm, fill=(185, 165, 155))
    # colour bar in seconds
    by = pad + Hh + 50; bw = min(W, 900); tt = np.geomspace(1.5, TMAX, bw); col = colour(tt[None, :], TMAX)[0]
    for i in range(bw): d.line([(pad + i, by), (pad + i, by + 24)], fill=tuple(int(v) for v in col[i]))
    d.rectangle([pad + bw + 30, by, pad + bw + 60, by + 24], fill=(20, 13, 16), outline=(185, 165, 155))
    d.text((pad + bw + 70, by), 'never parted', font=fl, fill=(221, 210, 201))
    for s in [1.5, 2, 3, 5, 10, 20, 31.9]:
        if s < tt[0] or s > TMAX + 1e-9: continue
        x = pad + bw*math.log(s/tt[0])/math.log(TMAX/tt[0]); d.line([(x, by + 24), (x, by + 32)], fill=(185, 165, 155)); d.text((x - 12, by + 34), f'{s:g} s', font=fm, fill=(185, 165, 155))
    d.text((pad, by + 64), 'colour: time until the twin, 0.0001 rad apart at the start, is 0.1 away', font=fl, fill=(221, 210, 201))
    can.save(out)
def fractal_numbers(npz):
    z = np.load(npz); never = ~np.isfinite(z['T']); ny, nx = never.shape; res = []
    # uncertainty: a kick is uncertain at distance k pixels if moving it k pixels left/right/up/down changes the verdict
    for k in [1, 2, 4, 8, 16]:
        u = np.zeros((ny - 2*k, nx - 2*k), bool); c = never[k:ny-k, k:nx-k]
        for dy, dx in [(0, k), (0, -k), (k, 0), (-k, 0)]: u |= never[k+dy:ny-k+dy, k+dx:nx-k+dx] != c
        res.append((k, u.mean()))
    ks, fs = np.array(res).T; alpha = np.polyfit(np.log(ks), np.log(fs), 1)[0]
    # box count of the border (pixels with a neighbour of the other verdict)
    bd = np.zeros_like(never); bd[:, 1:] |= never[:, 1:] != never[:, :-1]; bd[1:, :] |= never[1:, :] != never[:-1, :]
    bc = []
    for s in [1, 2, 4, 8, 16, 32]:
        m = bd[:ny//s*s, :nx//s*s].reshape(ny//s, s, nx//s, s).any(axis=(1, 3)).sum(); bc.append((s, m))
    ss, ms = np.array(bc).T; Db = -np.polyfit(np.log(ss), np.log(ms), 1)[0]
    return dict(never=never.mean(), alpha=alpha, D_from_alpha=2 - alpha, D_box=Db, f=res, boxes=bc)
if __name__ == '__main__':
    picture(sys.argv[1], sys.argv[2], sys.argv[3]); print(fractal_numbers(sys.argv[1]))
