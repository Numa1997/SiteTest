"""After run 3: merge, check and measure the 9 x 9 grid of ratio maps (Fig. 13, section #ratios).

Usage:  python3 notes/fig13/ratio-study/post_run3.py RUN2 RUN3 OUT
RUN2, RUN3 hold the Kaggle output of tools/fig13/kaggle_ratio_study.py (maps.json and <name>.npy), runs 2 ('all41') and 3
('grid9-new'). OUT receives every array of both runs side by side, a merged maps.json, measures.json and sheet.png.
Run paint.py on OUT afterwards for the page pictures.

Written before run 3 ended, and tested on stand-in data (selftest below), so that the real data only has to be run through it.
Every check fails loudly. Nothing is recomputed for display: the measures read the stored arrays.

Steps
 1. plan     the expected maps, from the kernel's own plan() (the kernel file is read, its run section is not executed).
 2. merge    run 3 must hold exactly the 56 new grid maps; each map: shape 720 x 1280, finite, 0 <= d <= 1 (capped mean gap),
             step count, step and window as the plan says; run 3's GPU check below half a colour step; run-2 arrays copied
             byte for byte (no value of an earlier map changes).
 3. axes     the 'nat' maps are computed directly on spin and fold axes (X, Y), so they need no unshearing; this step proves it:
             for random pixels of every map, the strike (p1, p2) the kernel used has energy K(p1, p2) = X^2 + Y^2.
 4. measures per map: chaotic share (v > 0.5); the streak angle measured from chaotic pixels far outside the top circle,
             against alpha from cos^2 alpha = I_f/I_s; the 9 x 9 table, and the largest jump of the chaotic share between
             neighbouring grid points (the continuity of the grid).
 5. sheet    a 9 x 9 contact sheet of all maps in the page colours, to look at before painting.
"""
import sys, os, json, math, shutil, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
KERNEL = os.path.join(HERE, '..', '..', '..', 'tools', 'fig13', 'kaggle_ratio_study.py')
W, H = 1280, 720


def kernel_defs():
    """The kernel's parameters and plan(), without its GPU part or its run section."""
    src = open(KERNEL).read()
    head = src[:src.index('# ------------------------------------------------------------------ the processor')]
    ns = {'__name__': 'kernel_defs'}
    os.environ.setdefault('FIG13_OUT', os.path.join('/tmp', 'fig13_kernel_defs_unused'))
    exec(head, ns)
    assert (ns['W'], ns['H']) == (W, H), 'kernel window size is not the full run (FIG13_SMOKE or FIG13_PREVIEW set?)'
    return ns


def bright(d): return np.clip(np.log(1000 * np.maximum(d, 1e-12)) / np.log(1000), 0, 1)


def sha(path): return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def merge(run2, run3, out, K):
    plan2 = {m['name']: m for m in K['plan'](K['GRID'])}
    plan9 = {m['name']: m for m in K['plan'](K['GRID9']) if m['name'].startswith('nat-mu')}
    new = {n: m for n, m in plan9.items() if not (m['mu'] in K['GRID'] and m['lam'] in K['GRID'])}
    assert len(plan2) == 41 and len(plan9) == 81 and len(new) == 56, (len(plan2), len(plan9), len(new))
    R2 = json.load(open(os.path.join(run2, 'maps.json'))); R3 = json.load(open(os.path.join(run3, 'maps.json')))
    names2 = [m['name'] for m in R2['maps']]; names3 = [m['name'] for m in R3['maps']]
    assert sorted(names2) == sorted(plan2), 'run 2 does not hold the 41 planned maps'
    assert sorted(names3) == sorted(new), f'run 3 maps differ from the 56 planned: missing {sorted(set(new) - set(names3))}, extra {sorted(set(names3) - set(new))}'
    c = R3['check']
    assert 'max_dv_all' in c, 'run 3 has no GPU check (was it run without a GPU?)'
    assert c['max_dv_all'] < c['dv_limit'], f'run 3 GPU check failed: {c}'
    rows = []
    for run, R, plan in ((run2, R2, plan2), (run3, R3, new)):     # check everything first, copy only when all is well
        for m in R['maps']:
            p = plan[m['name']]
            for k in ('steps', 'h', 'offset', 'm1', 'm2', 'l1', 'l2', 'g'):
                assert m[k] == p[k], f"{m['name']}: {k} = {m[k]}, plan {p[k]}"
            assert (m['width'], m['height']) == (W, H), m['name']
            if m['family'] == 'nat':
                R_ = K['r_nat'](m['mu'], m['lam'])
                assert math.isclose(m['y_half'], R_, rel_tol=1e-12) and math.isclose(m['x_half'], R_ * K['ASPECT'], rel_tol=1e-12), m['name']
            src = os.path.join(run, m['name'] + '.npy')
            d = np.load(src)
            assert d.shape == (H, W) and d.dtype == np.float32, (m['name'], d.shape, d.dtype)
            assert np.isfinite(d).all(), m['name'] + ': not finite'
            assert d.min() >= 0 and d.max() <= 1.0 + 1e-6, (m['name'], float(d.min()), float(d.max()))
            rows.append(dict(m, run=2 if run is run2 else 3, src=src))
    os.makedirs(out, exist_ok=True)
    for r in rows:
        dst = os.path.join(out, r['name'] + '.npy'); shutil.copyfile(r['src'], dst)
        assert sha(r['src']) == sha(dst), r['name'] + ': copy differs'
    for r in rows: del r['src']
    merged = dict(maps=rows, check_run2=R2['check'], check_run3=R3['check'], timing_run2=R2['timing'], timing_run3=R3['timing'])
    json.dump(merged, open(os.path.join(out, 'maps.json'), 'w'), indent=1)
    # a second look: no run-2 array in OUT differs from the source
    for n in names2: assert sha(os.path.join(run2, n + '.npy')) == sha(os.path.join(out, n + '.npy')), n
    return merged, plan9


def axes_check(K, maps, n=2000, seed=1):
    """K(p1, p2) at the strike the kernel builds for a pixel equals X^2 + Y^2 of that pixel: the map is drawn on spin and fold axes."""
    rng = np.random.default_rng(seed); worst = 0.0
    for m in maps:
        if m['family'] != 'nat': continue
        P1, P2, ax = K['strikes'](m)
        X = np.tile(np.linspace(-ax['x_half'], ax['x_half'], W, endpoint=False) + ax['x_half'] / W, H)
        Y = np.repeat(ax['y_half'] - (np.arange(H) + .5) * 2 * ax['y_half'] / H, W)
        A, B, C, _, _ = K['coef'](m['m1'], m['m2'], m['l1'], m['l2'], m['g'])
        k = rng.integers(0, P1.size, n)
        Kp = (B * P1[k] ** 2 - 2 * C * P1[k] * P2[k] + A * P2[k] ** 2) / (2 * (A * B - C * C))
        Kxy = X[k] ** 2 + Y[k] ** 2
        err = float(np.max(np.abs(Kp - Kxy) / np.maximum(1.0, Kxy)))
        assert err < 1e-12, (m['name'], err)
        worst = max(worst, err)
    return worst


def streak_angle(v, m, K):
    """Angle from the X axis (degrees, 0..90) of chaotic pixels beyond twice the top threshold circle, folded into one quadrant;
    the median over those pixels, and how many there were."""
    A, B, C, U1, U2 = K['coef'](m['m1'], m['m2'], m['l1'], m['l2'], m['g'])
    Etop = 2 * (U1 + U2)
    x = np.linspace(-m['x_half'], m['x_half'], W, endpoint=False) + m['x_half'] / W
    y = m['y_half'] - (np.arange(H) + .5) * 2 * m['y_half'] / H
    X, Y = np.meshgrid(x, y)
    sel = (v > 0.5) & (X ** 2 + Y ** 2 > 4 * Etop)
    if sel.sum() < 20: return None, int(sel.sum())
    return float(np.degrees(np.median(np.arctan2(np.abs(Y[sel]), np.abs(X[sel]))))), int(sel.sum())


def measures(out, merged, K):
    res = {}
    for m in merged['maps']:
        v = bright(np.load(os.path.join(out, m['name'] + '.npy')).astype(np.float64))
        r = dict(chaotic_share=float((v > 0.5).mean()))
        if m['family'] == 'nat':
            A, B, C, _, _ = K['coef'](m['m1'], m['m2'], m['l1'], m['l2'], m['g'])
            Is, If = A + B + 2 * C, A + B - 2 * C
            alpha = math.degrees(math.acos(math.sqrt(If / Is)))
            ang, npx = streak_angle(v, m, K)
            r.update(alpha_deg=alpha, streak_measured_deg=ang, streak_pixels=npx,
                     streak_error_deg=None if ang is None else ang - alpha)
        res[m['name']] = r
    G9 = K['GRID9']
    name = lambda mu, lam: f'nat-mu{mu:g}-lam{lam:g}'
    T = np.array([[res[name(mu, lam)]['chaotic_share'] for lam in G9] for mu in G9])
    jumps = np.concatenate([np.abs(np.diff(T, axis=0)).ravel(), np.abs(np.diff(T, axis=1)).ravel()])
    run = {m['name']: m['run'] for m in merged['maps']}
    errs = [abs(r['streak_error_deg']) for r in res.values() if r.get('streak_error_deg') is not None]
    err_by_run = {k: max([abs(r['streak_error_deg']) for n, r in res.items() if r.get('streak_error_deg') is not None and run[n] == k], default=None) for k in (2, 3)}
    summary = dict(grid=[float(g) for g in G9], chaotic_share_table=T.tolist(),
                   largest_neighbour_jump=float(jumps.max()), median_neighbour_jump=float(np.median(jumps)),
                   streak_error_max_deg=max(errs) if errs else None, streak_error_max_deg_by_run=err_by_run, streak_maps_measured=len(errs))
    json.dump(dict(per_map=res, summary=summary), open(os.path.join(out, 'measures.json'), 'w'), indent=1)
    return res, summary


def sheet(out, K, cell=(256, 144)):
    from PIL import Image, ImageDraw
    sys.path.insert(0, HERE)
    STOPS = np.array([[0.00, 20, 13, 16], [0.25, 46, 18, 28], [0.50, 122, 31, 43], [0.72, 196, 96, 112], [0.88, 226, 162, 170],
                      [1.00, 255, 240, 226]])                      # the ramp of paint.py
    G9 = K['GRID9']; cw, ch = cell; pad = 22
    img = Image.new('RGB', (pad + 9 * cw, pad + 9 * ch), (250, 248, 244)); dr = ImageDraw.Draw(img)
    for i, mu in enumerate(G9):
        dr.text((2, pad + i * ch + ch // 2), f'{mu:.3g}', fill=(0, 0, 0))
        for j, lam in enumerate(G9):
            if i == 0: dr.text((pad + j * cw + cw // 2 - 10, 4), f'{lam:.3g}', fill=(0, 0, 0))
            v = bright(np.load(os.path.join(out, f'nat-mu{mu:g}-lam{lam:g}.npy')).astype(np.float64))
            rgb = np.zeros(v.shape + (3,))
            for c in range(3): rgb[..., c] = np.interp(v, STOPS[:, 0], STOPS[:, c + 1])
            img.paste(Image.fromarray(rgb.round().astype(np.uint8)).resize(cell, Image.BOX), (pad + j * cw, pad + i * ch))
    img.save(os.path.join(out, 'sheet.png'))
    return os.path.join(out, 'sheet.png')


def main(run2, run3, out):
    K = kernel_defs()
    merged, plan9 = merge(run2, run3, out, K)
    worst = axes_check(K, merged['maps'])
    res, summary = measures(out, merged, K)
    path = sheet(out, K)
    print(f"merged {len(merged['maps'])} maps into {out}")
    print(f"run 3 GPU check: max dv {merged['check_run3']['max_dv_all']:.3e} (limit {merged['check_run3']['dv_limit']:.3e})")
    print(f'axes: K(p1,p2) = X^2 + Y^2 on every nat map, largest relative difference {worst:.2e}')
    print(f"chaotic share between neighbours: largest jump {100 * summary['largest_neighbour_jump']:.2f} points, median {100 * summary['median_neighbour_jump']:.2f}")
    print(f"streak angle against alpha: {summary['streak_maps_measured']} maps measured, largest error {summary['streak_error_max_deg']:.2f} deg (run 2: {summary['streak_error_max_deg_by_run'][2]:.2f}, run 3: {summary['streak_error_max_deg_by_run'][3]:.2f})")
    print('sheet:', path)
    return merged, res, summary


def selftest(run2, scratch):
    """Stand-in data: each of the 56 new maps is the run-2 map of the nearest grid point (in log mu, log lam), with the plan's
    numbers in maps.json and run 2's GPU check. Then: the real path must pass, and every planted fault must be caught."""
    K = kernel_defs()
    plan9 = [m for m in K['plan'](K['GRID9']) if m['name'].startswith('nat-mu') and not (m['mu'] in K['GRID'] and m['lam'] in K['GRID'])]
    R2 = json.load(open(os.path.join(run2, 'maps.json')))
    near = lambda x: min(K['GRID'], key=lambda g: abs(math.log(g / x)))
    def build(dirname):
        d3 = os.path.join(scratch, dirname); shutil.rmtree(d3, ignore_errors=True); os.makedirs(d3)
        rows = []
        for m in plan9:
            os.symlink(os.path.abspath(os.path.join(run2, f"nat-mu{near(m['mu']):g}-lam{near(m['lam']):g}.npy")), os.path.join(d3, m['name'] + '.npy'))
            _, _, ax = K['strikes'](m)
            rows.append(dict(m, **ax, width=W, height=H, seconds=0.0, chaotic_share=None))
        json.dump(dict(maps=rows, check=R2['check'], timing={}, smoke=False), open(os.path.join(d3, 'maps.json'), 'w'), indent=1)
        return d3
    d3 = build('standin3')
    main(run2, d3, os.path.join(scratch, 'standin_out'))
    caught = []
    def expect_fail(label, fn):
        try: fn()
        except AssertionError as e: caught.append(label); print(f'  caught ({label}): {str(e)[:110]}'); return
        raise SystemExit(f'self-test: fault "{label}" was NOT caught')
    print('planted faults:')
    d = build('fault_missing'); os.remove(os.path.join(d, plan9[0]['name'] + '.npy'))
    J = json.load(open(os.path.join(d, 'maps.json'))); J['maps'] = J['maps'][1:]; json.dump(J, open(os.path.join(d, 'maps.json'), 'w'))
    expect_fail('a map missing', lambda: merge(run2, d, os.path.join(scratch, 'f1'), K))
    d = build('fault_steps'); J = json.load(open(os.path.join(d, 'maps.json'))); J['maps'][3]['steps'] += 1; json.dump(J, open(os.path.join(d, 'maps.json'), 'w'))
    expect_fail('wrong step count', lambda: merge(run2, d, os.path.join(scratch, 'f2'), K))
    d = build('fault_nan'); a = np.load(os.path.join(d, plan9[5]['name'] + '.npy')); a[10, 10] = np.nan; os.remove(os.path.join(d, plan9[5]['name'] + '.npy')); np.save(os.path.join(d, plan9[5]['name'] + '.npy'), a)
    expect_fail('a NaN value', lambda: merge(run2, d, os.path.join(scratch, 'f3'), K))
    d = build('fault_shape'); os.remove(os.path.join(d, plan9[7]['name'] + '.npy')); np.save(os.path.join(d, plan9[7]['name'] + '.npy'), np.zeros((360, 640), np.float32))
    expect_fail('wrong shape', lambda: merge(run2, d, os.path.join(scratch, 'f4'), K))
    d = build('fault_gpu'); J = json.load(open(os.path.join(d, 'maps.json'))); J['check'] = dict(J['check'], max_dv_all=0.01); json.dump(J, open(os.path.join(d, 'maps.json'), 'w'))
    expect_fail('GPU check over the limit', lambda: merge(run2, d, os.path.join(scratch, 'f5'), K))
    d = build('fault_window'); J = json.load(open(os.path.join(d, 'maps.json'))); J['maps'][9]['y_half'] *= 1.01; json.dump(J, open(os.path.join(d, 'maps.json'), 'w'))
    expect_fail('wrong window', lambda: merge(run2, d, os.path.join(scratch, 'f6'), K))
    for f in ['fault_missing', 'fault_steps', 'fault_nan', 'fault_shape', 'fault_gpu', 'fault_window', 'standin3']:
        shutil.rmtree(os.path.join(scratch, f), ignore_errors=True)
    print(f'self-test passed: the stand-in run went through; {len(caught)} of 6 planted faults caught')


if __name__ == '__main__':
    if sys.argv[1] == 'selftest': selftest(sys.argv[2], sys.argv[3])
    else: main(*sys.argv[1:4])
