"""Repaint every shape-slider map on a frozen Fig. 13 colour scale given as JSON: knots of s against t and a 1024-entry colour table,
in the format of R2 data/fig13/scale-tests/2026-12-08/fig13-scale*.json (made by tools/fig13/scale/fig13_scale.py in the eye-film thread).
s(t) is linear in ln t between the knots, clamped at the ends (v2: an open tail after t_end); colour = lut_1024[round(1023 s)]; never parted within the watch = #000000.

Painted from the STORED parting times t* of each map (Kaggle arrays, float32 seconds, -1 = not parted within the 31.9 s watch), never by
changing the colours of an earlier picture. One start per pixel, no smoothing. Every PNG is read back and compared with the colours it was
painted from (proof in frames.json). Also makes the small moving copies the slider shows first (WebP, quality 80; grid 320 x 180,
lines 640 x 360) with their colour error against the PNG reduced the same way.

Usage: python3 tools/fig13/shape_paint.py <scale json> <R2 key of the scale> <name> <grid npy folder> <line npz folder> <old frames folder> <out>
  <name>: e.g. sweeps-v2: maps go to R2 data/fig13/fractal-time/runs/<name>/<set>/, copies to <name>-previews/<set>/
  <grid npy folder>: S_grid17.json and S_grid17_kick_KKK.npy (Kaggle numakoudsie/fig-13-shape-grid, R2 kaggle/grid17/)
  <line npz folder>: <line>.npz (arrays S_<line>_kick_KK) and S_<line>.json, read back from R2 kaggle/<line>/ by tools/fig13/grid17/act.py mode raw
  <old frames folder>: <set>/frames.json of the earlier paint (mu, lam, ij, axes window per frame; copied, with the scale named)
Writes <out>/<name>/<set>/kick_*.png + frames.json, <out>/<name>-previews/<set>/kick_*.webp, and the R2 indexes <out>/<name>.json,
<out>/<name>-previews.json (key, size, SHA-256 of every file). The scale itself stays where it is in R2, named with its SHA-256."""
import hashlib, io, json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import watch_scale as WS

SJ, SKEY, NAME, GRID, LINES, OLD, OUT = sys.argv[1:8]
P_MAP, P_PREV = f"data/fig13/fractal-time/runs/{NAME}/", f"data/fig13/fractal-time/runs/{NAME}-previews/"
SIZE = {"grid17": (320, 180)}; QUALITY = 80
def sha(b): return hashlib.sha256(b).hexdigest()

SB = open(SJ, "rb").read(); J = json.loads(SB); KN = np.array(J["knots"], float); LUT = np.array(J["lut_1024"], np.uint8)
assert LUT.shape == (1024, 3) and np.all(np.diff(np.log(KN[:, 0])) > 0), "scale JSON: need increasing knots and a 1024 x 3 table"
T_END, S_TAIL = J.get("t_end"), J.get("s_tail")                 # v2: an open tail after t_end, s = s_tail / (1 + log10(t / t_end))
def s_of(t):
    t = np.asarray(t, float); s = np.interp(np.log(np.clip(t, 1e-12, None)), np.log(KN[:, 0]), KN[:, 1])
    if T_END: s = np.where(t > T_END, S_TAIL / (1 + np.log10(np.maximum(t, T_END) / T_END)), s)
    return s
if "functions" in J:                                             # the scale's own reference function must give the same colours
    ns = {}; exec(J["functions"]["python"], ns)
    for tt in [0.2, 0.3, 1, 2.7, 5.4, 15.5, 31.9, 958, 2000, 2e4]:
        assert tuple(ns["fig13_rgb"](tt, J["knots"], J["lut_1024"])) == tuple(int(v) for v in LUT[int(np.round(s_of(tt) * 1023))]), tt
def colour(t, watch):
    t = np.asarray(t, float); never = (t < 0) | (t > watch * (1 + 1e-9))
    rgb = LUT[np.round(s_of(np.where(never, 1.0, t)) * 1023).astype(int)]; rgb[never] = 0; return rgb

def maps():
    M = json.load(open(os.path.join(GRID, "S_grid17.json")))
    for f in M["frames"]:
        yield "grid17", f["k"], np.load(os.path.join(GRID, f["file"])), M["RUN"]["watch_units"] * WS.UNIT
    for c in ["lam48", "mu48", "cdiag48", "canti48"]:
        M = json.load(open(os.path.join(LINES, f"S_{c}.json"))); A = np.load(os.path.join(LINES, f"{c}.npz"))
        for f in M["frames"]:
            if f["kind"] == "kick": yield c, f["k"], A[f["file"][:-4]], M["RUN"]["watch_units"] * WS.UNIT

rows, prows, frames = [], [], {}
for c, k, t, watch in maps():
    old = {f["k"]: f for f in json.load(open(os.path.join(OLD, c, "frames.json")))["frames"]}[k]
    rgb = colour(np.nan_to_num(t, nan=-1.0), watch)
    d = os.path.join(OUT, NAME, c); os.makedirs(d, exist_ok=True)
    b = io.BytesIO(); Image.fromarray(rgb, "RGB").save(b, "PNG", optimize=True); png = b.getvalue(); open(os.path.join(d, old["file"]), "wb").write(png)
    ok = bool((np.asarray(Image.open(io.BytesIO(png)).convert("RGB")) == rgb).all())
    parted = float((t >= 0).mean()); assert abs(parted - old["parted"]) < 1e-9, (c, k, "parted share differs from the earlier paint")
    rows.append({"key": P_MAP + c + "/" + old["file"], "file": c + "/" + old["file"], "size": len(png), "sha256": sha(png)})
    frames.setdefault(c, []).append(dict(old, readback=ok))
    W, H = SIZE.get(c, (640, 360)); small = Image.fromarray(rgb, "RGB").resize((W, H), Image.LANCZOS)
    b = io.BytesIO(); small.save(b, "WEBP", quality=QUALITY, method=6); wp = b.getvalue()
    e = np.abs(np.asarray(Image.open(io.BytesIO(wp)).convert("RGB"), np.int16) - np.asarray(small, np.int16))
    pd = os.path.join(OUT, NAME + "-previews", c); os.makedirs(pd, exist_ok=True); name = old["file"].replace(".png", ".webp")
    open(os.path.join(pd, name), "wb").write(wp)
    prows.append({"key": P_PREV + c + "/" + name, "file": c + "/" + name, "of": c + "/" + old["file"], "size": len(wp), "sha256": sha(wp),
                  "mean_abs_diff": round(float(e.mean()), 3), "p99_abs_diff": int(np.percentile(e, 99))})

SCALE = dict(key=SKEY, sha256=sha(SB), what=J.get("what", ""),
             rule="s linear in ln t between the knots, clamped at the ends; colour = lut_1024[round(1023 s)]; never parted within the watch = #000000")
for c, fr in frames.items():
    old = json.load(open(os.path.join(OLD, c, "frames.json")))
    old.update(scale=SCALE, frames=sorted(fr, key=lambda f: f["k"]), readback_all=all(f["readback"] for f in fr),
               painted="by tools/fig13/shape_paint.py from the stored t* arrays")
    data = json.dumps(old, indent=1).encode(); open(os.path.join(OUT, NAME, c, "frames.json"), "wb").write(data)
    rows.append({"key": P_MAP + c + "/frames.json", "file": c + "/frames.json", "size": len(data), "sha256": sha(data)})
    print(c, len(fr), "maps, read back identical:", old["readback_all"], flush=True)
base = {"store": "r2", "bucket": "phyein-usul-runs", "served_at": "/r2/"}
json.dump(dict(base, prefix=P_MAP, scale=SCALE,
               note="Shape-slider kick maps (17 x 17 grid, 285 maps of 480 x 270; four lines of 48, 960 x 540) painted on the scale named in 'scale', "
                    "from the stored t* arrays (indexes kaggle-grid17.json, kaggle-lam48.json, kaggle-mu48.json, kaggle-cdiag48.json; canti48 in kaggle/canti48/). "
                    "Read by public/simulations/fig13/shapes.html.",
               total_bytes=sum(r["size"] for r in rows), files=rows), open(os.path.join(OUT, NAME + ".json"), "w"), indent=1)
json.dump(dict(base, prefix=P_PREV, note="Small moving copies (WebP quality 80; grid 320 x 180, lines 640 x 360) of the " + NAME +
               " maps, shown first while they load; colour error against the PNG reduced the same way per file.",
               total_bytes=sum(r["size"] for r in prows), worst_mean_abs_diff=max(r["mean_abs_diff"] for r in prows), files=prows),
          open(os.path.join(OUT, NAME + "-previews.json"), "w"), indent=1)
print(len(rows), "map files,", sum(r["size"] for r in rows), "bytes;", len(prows), "copies,", sum(r["size"] for r in prows), "bytes; worst mean |diff|",
      max(r["mean_abs_diff"] for r in prows))
