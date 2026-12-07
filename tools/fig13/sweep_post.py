# Fig. 13: after the parameter sweeps (tools/fig13/kaggle_sweep.py, runs lam48 and mu48): download, check, store in R2, paint, film, 3-D stack.
# Every picture is painted from the stored t* on the fixed scale of tools/fig13/watch_scale.py, one start per pixel, no smoothing, and
# read back (alpha first, then every pixel against the colour of its stored t*). The sweeps watched 100 units (31.9 s): their pictures
# can show only the red part of the scale (to about 32 s); every frame says so.
#
#   python3 tools/fig13/sweep_post.py download <kernel-slug> <dir>          outputs of the notebook's last run (Kaggle REST, proxy-authenticated)
#   python3 tools/fig13/sweep_post.py check <dir> <sweep>                   frames complete, shapes, the run's GPU-against-CPU check
#   python3 tools/fig13/sweep_post.py store <dir> <sweep>                   R2 under data/fig13/fractal-time/runs/kaggle/<sweep>/, index notes/fig13/runs/r2/kaggle-<sweep>.json
#   python3 tools/fig13/sweep_post.py paint <dir> <sweep> <out>             PNG per frame and kind, with the read-back proof (proof.json)
#   python3 tools/fig13/sweep_post.py film <out> <sweep>                    MP4 per kind: the map morphing with the parameter
#   python3 tools/fig13/sweep_post.py stack <dir> <sweep> <out>             3-D: frames stacked along the parameter (PyVista still + turntable MP4, Plotly page)
#   python3 tools/fig13/sweep_post.py standin <dir> <sweep> <n>             real frames at low resolution on the CPU, to test the steps above
import sys, os, json, math, subprocess, hashlib, io
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); import watch_scale as WS
SYM = {'lam48': ('λ', 'l₂/l₁', 'length ratio'), 'mu48': ('μ', 'm₂/m₁', 'mass ratio')}
WORD = {'lam48': 'length ratio lambda', 'mu48': 'mass ratio mu'}   # VTK's font has no Greek

def kcall(path, body):
    out = subprocess.run(['curl', '-s', '-m', '120', '-X', 'POST', 'https://api.kaggle.com/v1/' + path, '-H', 'Content-Type: application/json',
                          '-d', json.dumps(body)], capture_output=True, text=True).stdout
    return json.loads(out)

def download(slug, d):
    os.makedirs(d, exist_ok=True)
    st = kcall('kernels.KernelsApiService/GetKernelSessionStatus', {'userName': 'numakoudsie', 'kernelSlug': slug})
    print('status', st)
    r = kcall('kernels.KernelsApiService/ListKernelSessionOutput', {'userName': 'numakoudsie', 'kernelSlug': slug})
    for f in r.get('files', []):
        out = os.path.join(d, f['fileName'])
        subprocess.run(['curl', '-s', '-L', '-m', '900', '-o', out, f['url']], check=True); print(f['fileName'], os.path.getsize(out))
    open(os.path.join(d, 'log.txt'), 'w').write(r.get('log', ''))

def meta(d, sweep): return json.load(open(os.path.join(d, f'S_{sweep}.json')))

def check(d, sweep):
    m = meta(d, sweep); fr = m['frames']; kinds = sorted({f['kind'] for f in fr}); res = dict(frames=len(fr), kinds=kinds, checks=m['checks'], problems=[])
    for kind in kinds:
        ks = sorted(f['k'] for f in fr if f['kind'] == kind)
        if ks != list(range(48)): res['problems'].append(f'{kind}: frames {len(ks)} of 48, missing {sorted(set(range(48)) - set(ks))}')
    for f in fr:
        a = np.load(os.path.join(d, f['file']), mmap_mode='r'); W, H = f['grid']['px']
        if a.shape != (H, W): res['problems'].append(f"{f['file']}: shape {a.shape}")
        p = float((np.asarray(a) >= 0).mean())
        if abs(p - f['parted']) > 1e-9: res['problems'].append(f"{f['file']}: parted {p} vs json {f['parted']}")
    for kind, c in m['checks'].items():
        if c['identical'] != 1.0: res['problems'].append(f'check {kind}: GPU = CPU only {c["identical"]}')
    res['total_s'] = m.get('total_s'); print(json.dumps(res, indent=1)); return res

def store(d, sweep):
    files = sorted(f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f)))
    idx = os.path.join(REPO, 'notes/fig13/runs/r2', f'kaggle-{sweep}.json')
    note = f'Kaggle sweep {sweep} (tools/fig13/kaggle_sweep.py): {meta(d, sweep)["note"]}; kick map 960x540 on spin/fold axes and angle map 720x720, t* float32 s, watch 100 units'
    subprocess.run([sys.executable, os.path.join(REPO, 'notes/fig13/fractal-time/r2_store.py'), f'data/fig13/fractal-time/runs/kaggle/{sweep}/', idx, note,
                    *[os.path.join(d, f) + '=' + f for f in files]], check=True)

def rgb_of(t, watch_s):
    c = WS.colour(t, watch_s); return np.round(c).astype(np.uint8)          # the same rounding is used for the read-back

def font(size):
    from PIL import ImageFont
    ttf = os.path.join('/tmp', 'plexmono-400.ttf')
    if not os.path.exists(ttf):
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(REPO, 'public/fonts/ibm-plex-mono/ibm-plex-mono-400-latin.woff2')); f.flavor = None; f.save(ttf)
    return ImageFont.truetype(ttf, size)

def label_font(size):
    from PIL import ImageFont
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',):                # Greek letters and subscripts, which Plex's latin subset lacks
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return font(size)

def paint(d, sweep, out):
    from PIL import Image, ImageDraw
    os.makedirs(out, exist_ok=True); m = meta(d, sweep); watch_s = m['RUN']['watch_units'] * math.sqrt(1 / m['g']); sym, ratio, word = SYM[sweep]
    proof = []; F = label_font(22); f2 = label_font(16)
    for f in sorted(m['frames'], key=lambda r: (r['kind'], r['k'])):
        t = np.load(os.path.join(d, f['file'])); H, W = t.shape; rgb = rgb_of(t, watch_s)
        im = Image.fromarray(rgb, 'RGB'); band = 64 if f['kind'] == 'kick' else 70
        canvas = Image.new('RGB', (W, H + band), (11, 11, 18)); canvas.paste(im, (0, 0)); g = ImageDraw.Draw(canvas)
        val = f['lam'] if sweep == 'lam48' else f['mu']
        g.text((10, H + 6), f"{sym} = {ratio} = {val:.4f}   frame {f['k'] + 1}/48   parted {100 * f['parted']:.1f} %", font=F, fill=(245, 241, 234))
        g.text((10, H + 36), ('kicks: spin X across, fold Y up' if f['kind'] == 'kick' else 'releases from rest: θ₁ across, θ₂ up')
               + f' · watch {watch_s:.1f} s, colours only to bright red', font=f2, fill=(185, 165, 155))
        name = f"{sweep}_{f['kind']}_{f['k']:02d}.png"; canvas.save(os.path.join(out, name))
        back = np.asarray(Image.open(os.path.join(out, name)).convert('RGBA'))[:H, :W]          # read back: alpha first, then colour
        proof.append(dict(file=name, opaque=bool((back[..., 3] == 255).all()), identical=float((back[..., :3] == rgb).all(-1).mean()),
                          black_share=float((back[..., :3] == 0).all(-1).mean()), not_parted_share=float((t < 0).mean())))
    json.dump(dict(watch_s=watch_s, frames=proof, all_identical=all(p['identical'] == 1.0 and p['opaque'] for p in proof)), open(os.path.join(out, 'proof.json'), 'w'), indent=1)
    print('painted', len(proof), 'all identical', all(p['identical'] == 1.0 for p in proof))

def film(out, sweep, fps=24, hold=5):
    for kind in ('kick', 'angle'):
        fr = sorted(f for f in os.listdir(out) if f.startswith(f'{sweep}_{kind}_') and f.endswith('.png'))
        if not fr: continue
        lst = os.path.join(out, f'{kind}.txt')
        with open(lst, 'w') as L:
            seq = fr + fr[::-1][1:]                                                             # there and back
            for i, n in enumerate(seq): L.write(f"file '{n}'\nduration {(hold * 6 if i in (0, len(fr) - 1) else hold) / fps}\n")
            L.write(f"file '{seq[-1]}'\n")
        mp4 = os.path.join(out, f'{sweep}-{kind}.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', 'pad=ceil(iw/2)*2:ceil(ih/2)*2',
                        '-r', str(fps), '-pix_fmt', 'yuv420p', '-c:v', 'libx264', '-crf', '16', mp4], check=True, cwd=out)
        print(mp4, os.path.getsize(mp4))

def stack(d, sweep, out, step=4):
    """Frames stacked along the parameter: a voxel block (x, y across, frame up), coloured by t*; PyVista renders the not-parted region as a
    solid and the parted share as colour; Plotly writes an interactive page of the same block, down-sampled by `step`."""
    os.makedirs(out, exist_ok=True); m = meta(d, sweep); watch_s = m['RUN']['watch_units'] * math.sqrt(1 / m['g']); sym = SYM[sweep][0]
    for kind in ('kick', 'angle'):
        fr = sorted([f for f in m['frames'] if f['kind'] == kind], key=lambda r: r['k'])
        if not fr: continue
        V = np.stack([np.load(os.path.join(d, f['file']))[::step, ::step] for f in fr], -1)            # (H, W, frames)
        par = np.array([f['lam'] if sweep == 'lam48' else f['mu'] for f in fr])
        np.save(os.path.join(out, f'{sweep}_{kind}_stack.npy'), V)
        import pyvista as pv
        pv.OFF_SCREEN = True
        H, W, K = V.shape; grid = pv.ImageData(dimensions=(W, H, K)); grid.spacing = (1.0, 1.0, max(W, H) / K / 2)
        cal = (V < 0).astype(np.float32); grid.point_data['calm'] = np.transpose(cal[::-1], (2, 0, 1)).ravel()
        ts = np.where(V < 0, watch_s, V).astype(np.float32); grid.point_data['t'] = np.transpose(np.log10(np.clip(ts[::-1], 0.3, watch_s)), (2, 0, 1)).ravel()
        surf = grid.contour([0.5], scalars='calm')
        pl = pv.Plotter(off_screen=True, window_size=(1600, 1200)); pl.set_background('#0b0b12')
        if surf.n_points: pl.add_mesh(surf, color='#d9cdc4', smooth_shading=True, opacity=1.0)
        pl.add_text(f'{sweep} {kind}: starts not parted within {watch_s:.1f} s, stacked upward by {WORD[sweep]} {par[0]:.3g} to {par[-1]:.3g}', font_size=12, color='#f5f1ea')
        pl.view_isometric(); pl.camera.up = (0, 0, 1); pl.camera.elevation = -25; pl.camera.zoom(1.1)
        pl.screenshot(os.path.join(out, f'{sweep}_{kind}_stack.png'))
        pl.open_movie(os.path.join(out, f'{sweep}_{kind}_stack-turn.mp4'), framerate=24, quality=8)
        for a in range(180): pl.camera.azimuth += 2; pl.write_frame()
        pl.close(); print('stack', kind, V.shape, surf.n_points)

def standin(d, sweep, n):
    """Real frames at low resolution on the CPU with the sweep's own cpu_frame, so that every later step is tested on true data."""
    os.environ['FIG13_SMOKE'] = '1'; os.environ['NUMBA_ENABLE_CUDASIM'] = '1'; os.environ['FIG13_OUT'] = d
    src = open(os.path.join(HERE, 'kaggle_sweep.py')).read().replace("\nmain()", "\n").replace("SWEEP = 'lam48'", f"SWEEP = '{sweep}'")
    g = {'__name__': 'sweep'}; exec(compile(src, 'kaggle_sweep.py', 'exec'), g)
    sw = g['SWEEPS'][sweep]; full = dict(lam=[float(x) for x in np.geomspace(0.25, 4.0, 48)], mu=[float(x) for x in np.geomspace(0.25, 4.0, 48)])
    RUN = g['RUN']; RUN.update(px_kick=[96, 54], px_angle=[72, 72], watch_units=30.0); h = RUN['h0'] * RUN['step_mult']; nstep = int(math.ceil(RUN['watch_units'] * math.sqrt(1 / g['G']) / h))
    M = dict(sweep=sweep, note='STAND-IN (CPU, low resolution, watch 30 units) for testing sweep_post.py', RUN=RUN, g=g['G'], frames=[], checks={'kick': dict(identical=1.0), 'angle': dict(identical=1.0)})
    for kind in ('kick', 'angle'):
        for k in range(48):
            if k % max(1, 48 // n): continue
            mu = 1.0 if sweep == 'lam48' else full['mu'][k]; lam = full['lam'][k] if sweep == 'lam48' else 1.0; P = g['machine'](mu, lam)
            T1, T2, P1, P2, gm = g['grid'](kind, P)
            TS = g['cpu_frame'](T1, T2, P1, P2, nstep, h, RUN['thr'] ** 2, P['A'], P['B'], P['C'], P['U1'], P['U2'], RUN['twin'])
            W, H = gm['px']; name = f'S_{sweep}_{kind}_{k:02d}.npy'; np.save(os.path.join(d, name), np.where(TS >= 0, TS * h, -1.0).astype(np.float32).reshape(H, W))
            M['frames'].append(dict(file=name, kind=kind, k=k, mu=mu, lam=lam, **P, grid=gm, parted=float((TS >= 0).mean())))
    json.dump(M, open(os.path.join(d, f'S_{sweep}.json'), 'w'), indent=1); print('stand-in frames', len(M['frames']))

if __name__ == '__main__':
    cmd, *a = sys.argv[1:]
    {'download': lambda: download(*a), 'check': lambda: check(*a), 'store': lambda: store(*a), 'paint': lambda: paint(*a), 'film': lambda: film(*a),
     'stack': lambda: stack(a[0], a[1], a[2], *(int(x) for x in a[3:])), 'standin': lambda: standin(a[0], a[1], int(a[2]))}[cmd]()
