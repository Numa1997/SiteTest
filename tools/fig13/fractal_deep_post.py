# Fig. 13 deep: everything that happens after a Kaggle run lands, written before the data, tested on stand-in data.
# Reads stored arrays only; integrates nothing; never recomputes a t* for display.
#
#   python3 fractal_deep_post.py merge  BASE_T.npy RUN_DIR NAME OUT_T.npy          tail run + base window -> t* (s) on the 2x2 sub-grid
#   python3 fractal_deep_post.py viewer T.npy OUT.html "TITLE" [WATCH_MAX_S]        slider page on the fixed ice-green-yellow scale
#   python3 fractal_deep_post.py unshear T.npy C1 C2 WIDTH OUT.png [PX]            the window on spin and fold axes, with read-back
#   python3 fractal_deep_post.py shares T.npy                                       parted share against the watch (E1 curve), JSON
#   python3 fractal_deep_post.py filmdata OUT_DIR SPEC.json                         frames + data.json for the film (after the storyboard's yes)
#   python3 fractal_deep_post.py selftest WORK_DIR                                   all of the above on stand-in data
#
# Arrays: t* in seconds, float32, shape (H, W), row 0 = largest p2, column 0 = smallest p1, -1 = not parted within the watch.
# Grid: pixel centres p1 = c1 + ((i + 1/2)/W - 1/2) w, p2 = c2 + (1/2 - (j + 1/2)/H) w H/W   (kaggle_fractal_deep.py, grid()).
import sys, os, io, json, math, base64
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import watch_scale as S

UNIT = math.sqrt(1 / 9.8)                       # s, sqrt(l/g)
NODATA = (40, 40, 46)                           # outside the computed window (unsheared view only); not black, which means "never"

# ------------------------------------------------------------------ 1. merge a tail run into its window
def merge_tail(base, run_dir, name, sub=2, thr_col=-1):
    """base: t* (s) of the window from the 300-unit run, (H, W). The tail run computed, to 3000 units, the kicks of the sub-grid
    (every sub-th row and column) that had not parted. Returns t* on the sub-grid (H/sub, W/sub) and a report of checks.
    Every number placed comes from the tail's stored steps x its stored step; nothing else changes."""
    meta = json.load(open(os.path.join(run_dir, name + '.json')))
    idx = np.load(os.path.join(run_dir, name + '_index.npy')).astype(np.int64)
    ts = np.load(os.path.join(run_dir, name + '_tsteps.npy'))[:, thr_col]
    W, H = meta['px']; assert base.shape == (H, W), f'base {base.shape} is not the run grid {(H, W)}'
    step = float(meta['step_s']); t_tail = np.where(ts >= 0, ts * step, -1.0)
    flat = base.ravel(); j, i = np.divmod(idx, W)
    rep = dict(kicks=int(idx.size), step_s=step, watch_s=meta['watch_s'],
               all_were_unparted=bool((flat[idx] < 0).all()),
               all_on_subgrid=bool(((j % sub) == 0).all() and ((i % sub) == 0).all()))
    sg = base[::sub, ::sub].copy(); need = sg < 0
    rep['subgrid_unparted'] = int(need.sum())
    sg[j // sub, i // sub] = t_tail
    rep['subgrid_unparted_all_covered'] = bool(rep['subgrid_unparted'] == idx.size)
    w300 = 300 * UNIT
    rep['tail_parted_before_300_units'] = int(((t_tail >= 0) & (t_tail < w300 * (1 - 1e-9))).sum())   # must be 0: same kicks, same steps
    rep['parted_300_to_1000_units'] = float(((t_tail >= w300) & (t_tail <= 1000 * UNIT)).mean())
    rep['parted_1000_to_3000_units'] = float(((t_tail > 1000 * UNIT)).mean())
    rep['still_not_parted'] = float((t_tail < 0).mean())
    rep['slowest_s'] = float(t_tail.max())
    rep['ok'] = rep['all_were_unparted'] and rep['all_on_subgrid'] and rep['subgrid_unparted_all_covered'] and rep['tail_parted_before_300_units'] == 0
    return sg.astype(np.float32), rep

# ------------------------------------------------------------------ 2. parted share against the watch (E1)
def shares(t, units=(10, 30, 100, 300, 1000, 3000)):
    """Share of kicks parted within each watch, read from stored t* only. A watch longer than the array's own watch is not reported."""
    tmax = float(t.max()); out = {}
    for u in units:
        ws = u * UNIT; out[f'{u:g}'] = float(((t >= 0) & (t <= ws * (1 + 1e-9))).mean())
    return dict(kicks=int(t.size), slowest_s=tmax, parted_within_units=out, never_within_array=float((t < 0).mean()))

# ------------------------------------------------------------------ 3. spin and fold (the "unshearing")
# X = (p1 + p2)/sqrt(2 Is), Y = sqrt(mu/2)(w2 - w1), Is = A + B + 2C, mu = det M / Is: then K = X^2 + Y^2 exactly
# (double-pendulum-momentum-map skill; tools/fig13/spin_fold.py checks the same identity).
A_, B_, C_ = 4 / 3, 1 / 3, 1 / 2
M = np.array([[A_, C_], [C_, B_]]); Mi = np.linalg.inv(M)
Is = A_ + B_ + 2 * C_; mu = np.linalg.det(M) / Is
T = np.vstack([np.array([1.0, 1.0]) / math.sqrt(2 * Is), math.sqrt(mu / 2) * (Mi[1] - Mi[0])])    # (X, Y) = T (p1, p2)
Ti = np.linalg.inv(T)
def _check_T():
    p = np.random.default_rng(0).normal(size=(500, 2)) * 10
    K = 0.5 * np.einsum('ni,ij,nj->n', p, Mi, p); u = p @ T.T
    assert np.allclose(K, (u ** 2).sum(1)), 'K is not X^2 + Y^2'
    assert np.allclose(T, [[math.sqrt(3) / 4] * 2, [-5 * math.sqrt(3 / 7) / 4, 11 * math.sqrt(3 / 7) / 4]]), 'T is not the skill matrix'
_check_T()

def unshear(t, centre, width, out_w=None):
    """Draw the window on the (X, Y) axes: every output pixel takes the t* of the nearest stored kick (no blending, no new values).
    Returns (t_xy, src) where src is the flat index of the kick each pixel shows (-1 = outside the window), and the (X, Y) extent."""
    H, W = t.shape; height = width * H / W
    corners = np.array([[centre[0] + sx * width / 2, centre[1] + sy * height / 2] for sx in (-1, 1) for sy in (-1, 1)]) @ T.T
    x0, y0 = corners.min(0); x1, y1 = corners.max(0)
    out_w = out_w or W; out_h = max(2, int(round(out_w * (y1 - y0) / (x1 - x0))))
    X = x0 + (np.arange(out_w) + .5) / out_w * (x1 - x0); Y = y1 - (np.arange(out_h) + .5) / out_h * (y1 - y0)
    XX, YY = np.meshgrid(X, Y); P = np.stack([XX.ravel(), YY.ravel()], 1) @ Ti.T
    i = np.floor((P[:, 0] - (centre[0] - width / 2)) / width * W).astype(np.int64)
    j = np.floor(((centre[1] + height / 2) - P[:, 1]) / height * H).astype(np.int64)
    inside = (i >= 0) & (i < W) & (j >= 0) & (j < H)
    src = np.where(inside, j * W + i, -1).reshape(out_h, out_w)
    t_xy = np.where(src >= 0, t.ravel()[np.maximum(src, 0)], np.nan).astype(np.float32)
    return t_xy, src, (float(x0), float(x1), float(y0), float(y1))

def paint_xy(t_xy, watch_s):
    rgb = S.colour(np.nan_to_num(t_xy, nan=-1.0), watch_s); rgb[np.isnan(t_xy)] = NODATA; return rgb.astype(np.uint8)

def readback_xy(png, t, src, watch_s):
    """Alpha first, then colour: every inside pixel must have the colour of the stored t* of the kick it names."""
    from PIL import Image
    a = np.asarray(Image.open(png).convert('RGBA')); h, w = src.shape; a = a[:h, :w]
    opaque = bool((a[..., 3] == 255).all()); inside = src >= 0
    want = S.colour(t.ravel()[src[inside]], watch_s).astype(np.uint8)
    same = (a[..., :3][inside] == want).all(-1)
    return dict(opaque=opaque, inside_pixels=int(inside.sum()), equal_to_stored_colour=float(same.mean()),
                never_share_kicks_shown=float((t.ravel()[src[inside]] < 0).mean()),
                black_share_pixels_inside=float((a[..., :3][inside] == 0).all(-1).mean()))

# ------------------------------------------------------------------ 4. slider viewer (wraps watch_viewer.py)
def viewer(t, out, title, watch_max_s=None, k=None):
    """k kicks per pixel side: 2 (2 x 2 kicks averaged in linear light) for 3840-wide arrays, 1 (one kick per pixel) for merged 1920-wide ones."""
    import watch_viewer as V
    V.build(out, title, t, watch_max_s or 3000 * UNIT, k or (2 if t.shape[1] > 1920 else 1))

# ------------------------------------------------------------------ 5. film data (used only after the storyboard's yes)
def film_data(out_dir, spec):
    """spec = {"windows": [{"key", "t": path, "centre": [c1, c2], "width": w, "watches_units": [...], "unshear": bool}], "px": 1920}.
    Writes one WebP per window and watch (and its unsheared twin), and data.json with every number the film may show, each
    with its source file, so the page draws and quotes, and computes nothing new."""
    from PIL import Image
    os.makedirs(out_dir, exist_ok=True); data = dict(scale=dict(anchors=S.ANCHORS, t_lo=S.T_LO, t_hi=S.T_HI), windows=[])
    for wdw in spec['windows']:
        t = np.load(wdw['t']).astype(np.float32); rec = dict(key=wdw['key'], source=os.path.basename(wdw['t']), shape=list(t.shape),
                                                              centre=wdw['centre'], width=wdw['width'], shares=shares(t), frames=[])
        for u in wdw.get('watches_units', S.WATCHES_UNITS):
            ws = u * UNIT
            if ws > max(float(t.max()), 300 * UNIT) * 1.0001 and u > 300: pass   # longer watches only if the array holds them
            im = Image.fromarray(S.colour(t, ws).astype(np.uint8)); f = f"{wdw['key']}_w{u:g}.webp"
            if im.width > spec.get('px', 1920): im = im.resize((spec.get('px', 1920), round(im.height * spec.get('px', 1920) / im.width)), Image.BOX)
            im.save(os.path.join(out_dir, f), 'WEBP', quality=92, method=6); rec['frames'].append(dict(units=u, s=round(ws, 3), file=f))
        if wdw.get('unshear'):
            txy, src, ext = unshear(t, wdw['centre'], wdw['width'], out_w=min(t.shape[1], spec.get('px', 1920)))
            f = f"{wdw['key']}_spinfold.webp"; Image.fromarray(paint_xy(txy, 3000 * UNIT)).save(os.path.join(out_dir, f), 'WEBP', quality=92, method=6)
            rec['spinfold'] = dict(file=f, extent_XY=ext, axes='X = (p1+p2) sqrt(3)/4, Y = sqrt(3/7)(11 p2 - 5 p1)/4; K = X^2 + Y^2 J')
        data['windows'].append(rec)
    json.dump(data, open(os.path.join(out_dir, 'data.json'), 'w'), indent=1); return data

# ------------------------------------------------------------------ 6. self-test on stand-in data
def selftest(work, base_path=None):
    """Builds a stand-in tail run from a real 300-unit window (fake parting times between 300 and 3000 units for the unparted
    kicks of the sub-grid), then runs merge, shares, unshear with read-back, viewer and film data. Real numbers are not produced."""
    from PIL import Image
    os.makedirs(work, exist_ok=True); rng = np.random.default_rng(3)
    if base_path: base = np.load(base_path).astype(np.float32)
    else:
        H, W = 216, 384; base = np.where(rng.random((H, W)) < .4, -1.0, rng.uniform(.3, 95, (H, W))).astype(np.float32)
    H, W = base.shape; c, w = [9.98546875, 7.6834765625], 1 / 64
    sub = np.zeros_like(base, bool); sub[::2, ::2] = True; idx = np.flatnonzero(sub.ravel() & (base.ravel() < 0))
    step = 2 * 0.05 / 120; nstep = int(math.ceil(3000 * UNIT / step))
    fake = np.where(rng.random(idx.size) < .5, rng.integers(int(math.ceil(300 * UNIT / step)), nstep, idx.size), -1).astype(np.int32)
    run = os.path.join(work, 'run'); os.makedirs(run, exist_ok=True); name = 'F_E1_test_tail3000'
    np.save(os.path.join(run, name + '_index.npy'), idx.astype(np.int32)); np.save(os.path.join(run, name + '_tsteps.npy'), np.stack([fake, fake], 1))
    json.dump(dict(px=[W, H], step_s=step, watch_s=nstep * step), open(os.path.join(run, name + '.json'), 'w'))
    t, rep = merge_tail(base, run, name); assert rep['ok'], rep
    sh = shares(t)
    txy, src, ext = unshear(t, c, w, out_w=t.shape[1]); png = os.path.join(work, 'spinfold.png')
    Image.fromarray(paint_xy(txy, 3000 * UNIT)).save(png); rb = readback_xy(png, t, src, 3000 * UNIT)
    assert rb['opaque'] and rb['equal_to_stored_colour'] == 1.0, rb
    viewer(t, os.path.join(work, 'viewer.html'), 'Self-test (stand-in data)')
    fd = film_data(os.path.join(work, 'film'), dict(px=960, windows=[dict(key='test', t=_save(work, t), centre=c, width=w,
                                                                          watches_units=[100, 300, 1000, 3000], unshear=True)]))
    res = dict(merge=rep, shares=sh, unshear_extent=ext, readback=rb, film_frames=len(fd['windows'][0]['frames']))
    print(json.dumps(res, indent=1)); return res
def _save(work, t): p = os.path.join(work, 'merged_t.npy'); np.save(p, t); return p

def main():
    a = sys.argv[1:]
    if a[0] == 'merge':
        t, rep = merge_tail(np.load(a[1]).astype(np.float32), a[2], a[3]); np.save(a[4], t); print(json.dumps(rep, indent=1))
    elif a[0] == 'viewer': viewer(np.load(a[1]).astype(np.float32), a[2], a[3], float(a[4]) if len(a) > 4 else None)
    elif a[0] == 'unshear':
        from PIL import Image
        t = np.load(a[1]).astype(np.float32); txy, src, ext = unshear(t, [float(a[2]), float(a[3])], float(a[4]), int(a[6]) if len(a) > 6 else None)
        Image.fromarray(paint_xy(txy, 3000 * UNIT)).save(a[5]); print(json.dumps(dict(extent_XY=ext, readback=readback_xy(a[5], t, src, 3000 * UNIT))))
    elif a[0] == 'shares': print(json.dumps(shares(np.load(a[1])), indent=1))
    elif a[0] == 'filmdata': film_data(a[1], json.load(open(a[2])))
    elif a[0] == 'selftest': selftest(a[1], a[2] if len(a) > 2 else None)

if __name__ == '__main__': main()
