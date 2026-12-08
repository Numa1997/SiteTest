# Fig. 13, endless eye watch: the live side of a running engine, in its own process (the engine is never paused or touched).
#   python3 live.py RUN_DIR
# The stream. Every checkpoint ckpt/k<step>.npz (read-only, every 100 s of pendulum time) holds the parting step of every starting point.
# The starting points that parted between two checkpoints are the events of that stretch of time: stream/c<seq>.bin lists them, sorted
# by parting step, as three little-endian arrays: uint32 pixel (row * N + column of the N x N picture), uint32 parting step, uint8 class
# (1 chaos, 2 shear, 3 between, 4 not measurable). stream/c<seq>.json gives the stretch (t0, t1], the counts at t1, the wall-clock time
# the checkpoint was written, the measured compute rate and the latency of the last upload. seq = step / 240000, so c000001 is 0-100 s.
# The player page public/simulations/fig13/eye-live.html replays the picture from these files a safe buffer behind the frontier.
# Also writes pics/t<s>.json, the numbers of each picture the engine draws. Everything new goes to R2 with store.py, one upload at a time.
# EYELIVE_NO_UPLOAD=1 skips the upload (Kaggle run, landed afterwards by transit.py); EYELIVE_ONCE=1 with it makes one pass and exits.
import glob, json, os, subprocess, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phys
RUN = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); MARK = 240000
os.makedirs(f'{RUN}/stream', exist_ok=True)
def log(m): print(time.strftime('%Y-%m-%d %H:%M:%S UTC'), '[live]', m, flush=True)
G = np.load(f'{RUN}/setup.npz'); sel = G['sel'].astype(np.uint32); n = sel.size; N = int(G['N']); Kmax = float(G['Kmax'])
up = None; up_started = None; up_newest = None; latency = None
NO_UPLOAD = os.environ.get('EYELIVE_NO_UPLOAD') == '1'   # on Kaggle: build the stream and picture numbers only; R2 comes after the run
ONCE = os.environ.get('EYELIVE_ONCE') == '1'             # one pass over what exists, then exit

def ckpt(k): return f'{RUN}/ckpt/k{k:010d}.npz'
def write_json(path, rec):
    tmp = path + '.part'; json.dump(rec, open(tmp, 'w'), indent=1); os.replace(tmp, path)

def rate(seq):
    """Pendulum seconds computed per wall second: 100 s over the shortest of the last three checkpoint intervals (a restart of the
    container only lengthens an interval, so the shortest one is the machine's own pace)."""
    dt = [os.path.getmtime(ckpt(s * MARK)) - os.path.getmtime(ckpt((s - 1) * MARK)) for s in range(max(2, seq - 2), seq + 1)
          if os.path.exists(ckpt(s * MARK)) and os.path.exists(ckpt((s - 1) * MARK))]
    dt = [d for d in dt if d > 0]
    return MARK * phys.HRUN / min(dt) if dt else None

while True:
    # ---- stream chunks, in order; each from two checkpoints that both exist
    have = sorted(glob.glob(f'{RUN}/stream/c*.json'))
    if have: seq = int(os.path.basename(have[-1])[1:7]) + 1
    else:    # a run resumed elsewhere (Kaggle) starts its stream after its first checkpoint, which an earlier stream already covers
        ks = sorted(int(os.path.basename(p)[1:-4]) for p in glob.glob(f'{RUN}/ckpt/k*.npz'))
        seq = ks[0] // MARK + 1 if ks else 1
    while os.path.exists(ckpt(seq * MARK)):
        k1, k0 = seq * MARK, (seq - 1) * MARK
        z = np.load(ckpt(k1)); TS = z['TS']; cls = z['cls'].astype(np.uint8)
        idx = np.flatnonzero((TS > k0) & (TS <= k1)) if seq > 1 else np.flatnonzero((TS >= 0) & (TS <= k1))
        idx = idx[np.argsort(TS[idx], kind='stable')]
        b = f'{RUN}/stream/c{seq:06d}.bin'; tmp = b + '.part'
        with open(tmp, 'wb') as f:
            f.write(sel[idx].astype('<u4').tobytes()); f.write(TS[idx].astype('<u4').tobytes()); f.write(cls[idx].astype('u1').tobytes())
        os.replace(tmp, b)
        w1 = os.path.getmtime(ckpt(k1)); w0 = os.path.getmtime(ckpt(k0)) if seq > 1 else None
        act = TS < 0
        write_json(f'{RUN}/stream/c{seq:06d}.json', dict(
            seq=seq, t0_s=k0 * phys.HRUN, t1_s=k1 * phys.HRUN, step0=k0, step1=k1, h_s=phys.HRUN, events=int(idx.size), bytes_per_event=9,
            layout='uint32 pixel[events], uint32 parting_step[events], uint8 class[events]; little-endian; pixel = row * N + column, row 0 = top',
            classes={'1': 'chaos', '2': 'shear', '3': 'between', '4': 'not measurable'},
            N=N, Kmax_J=Kmax, starting_points=n, together=int(act.sum()), chaos=int((cls == 1).sum()), shear=int((cls == 2).sum()),
            between=int((cls == 3).sum()), unmeasured=int((cls == 4).sum()),
            checkpoint=os.path.basename(ckpt(k1)), checkpoint_sha256=open(ckpt(k1)[:-4] + '.sha256').read().strip(),
            written_unix=w1, written_utc=time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime(w1)),
            rate_s_per_s=rate(seq), last_upload_latency_s=latency))
        log(f'stream chunk {seq}: ({k0 * phys.HRUN:g}, {k1 * phys.HRUN:g}] s, {idx.size} partings'); seq += 1
    # ---- numbers of each picture the engine draws
    for png in sorted(glob.glob(f'{RUN}/pics/t*.png')):
        js = png[:-4] + '.json'; t = int(os.path.basename(png)[1:-4]); k = round(t / phys.HRUN)
        if os.path.exists(js) or not os.path.exists(ckpt(k)): continue
        z = np.load(ckpt(k)); cls = z['cls']; act = z['TS'] < 0
        write_json(js, dict(t_s=t, step=k, picture_utc=time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(os.path.getmtime(png))) + ' UTC',
                            starting_points=n, together=int(act.sum()), chaos=int((cls == 1).sum()), shear=int((cls == 2).sum()),
                            between=int((cls == 3).sum()), unmeasured=int((cls == 4).sum()),
                            max_rel_energy_error=float(z['dEmax'][act].max()) if act.any() else 0.0,
                            lyapunov_median_per_s=float(np.median(z['lam'])), checkpoint=os.path.basename(ckpt(k))))
        log(f'numbers of picture t = {t} s written')
    # ---- upload: one store.py at a time; latency = from the newest chunk's checkpoint to the end of its upload
    if up is not None and up.poll() is not None:
        if up.returncode == 0 and up_newest is not None:
            latency = time.time() - up_newest; log(f'upload done; chunk latency {latency:.0f} s')
        else: log(f'upload exit {up.returncode}; retry next round')
        up = None
    if up is None and NO_UPLOAD:
        if ONCE: break
    elif up is None:
        ks = sorted(int(os.path.basename(p)[1:-4]) for p in glob.glob(f'{RUN}/ckpt/k*.npz'))
        done = {os.path.basename(p)[:-5] for p in glob.glob(f'{RUN}/stored/*.json')}
        pend = [p for p in glob.glob(f'{RUN}/stream/c*.bin') + glob.glob(f'{RUN}/stream/c*.json') if 'stream_' + os.path.basename(p) not in done]
        pend += [p for p in glob.glob(f'{RUN}/pics/t*.json') if os.path.basename(p)[:-5] + '_json' not in done]
        pend += [p for p in glob.glob(f'{RUN}/pics/t*.png') if os.path.basename(p)[:-4] not in done]
        if pend and ks:
            last = sorted(glob.glob(f'{RUN}/stream/c*.json'))
            up_newest = json.load(open(last[-1]))['written_unix'] if last else None
            log(f'upload {len(pend)} files up to step {ks[-1]}')
            up = subprocess.Popen([sys.executable, os.path.join(HERE, 'store.py'), RUN, str(ks[-1])], cwd=HERE, env=dict(os.environ, EYELIVE_LOG='0'),
                                  stdout=open(f'{RUN}/store.log', 'a'), stderr=subprocess.STDOUT)
    time.sleep(15)
