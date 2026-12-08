"""Repaint every shape-slider map on scale "yr" (tools/fig13/watch_scale.py, 8 December 2026: yellow -> red -> dark red, black = not parted).

Painted from the STORED parting times t* of each map (Kaggle arrays, float32 seconds, -1 = not parted within the 31.9 s watch), never by
changing the colours of an earlier picture. One start per pixel, no smoothing. Every PNG is read back and compared with the colours it was
painted from (proof in frames.json). Also makes the small moving copies the slider shows first (WebP, quality 80; grid 320 x 180,
lines 640 x 360) with their colour error against the PNG reduced the same way.

Usage: python3 tools/fig13/shape_yr.py <grid npy folder> <line npz folder> <old frames folder> <out>
  <grid npy folder>: S_grid17.json and S_grid17_kick_KKK.npy (Kaggle numakoudsie/fig-13-shape-grid, R2 kaggle/grid17/)
  <line npz folder>: <line>.npz (arrays S_<line>_kick_KK) and S_<line>.json, read back from R2 kaggle/<line>/ by tools/fig13/grid17/act.py mode raw
  <old frames folder>: <set>/frames.json of the earlier paint (mu, lam, ij, axes window per frame; copied, with the new scale named)
Writes <out>/sweeps-yr/<set>/kick_*.png + frames.json, <out>/sweeps-yr-previews/<set>/kick_*.webp, and the R2 indexes
<out>/sweeps-yr.json, <out>/sweeps-yr-previews.json (key, size, SHA-256 of every file)."""
import hashlib, io, json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import watch_scale as WS

GRID, LINES, OLD, OUT = sys.argv[1:5]
P_MAP, P_PREV = "data/fig13/fractal-time/runs/sweeps-yr/", "data/fig13/fractal-time/runs/sweeps-yr-previews/"
SIZE = {"grid17": (320, 180)}; QUALITY = 80

def sha(b): return hashlib.sha256(b).hexdigest()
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
    rgb = np.round(WS.colour_yr(np.nan_to_num(t, nan=-1.0), watch)).astype(np.uint8)
    d = os.path.join(OUT, "sweeps-yr", c); os.makedirs(d, exist_ok=True)
    b = io.BytesIO(); Image.fromarray(rgb, "RGB").save(b, "PNG", optimize=True); png = b.getvalue(); open(os.path.join(d, old["file"]), "wb").write(png)
    ok = bool((np.asarray(Image.open(io.BytesIO(png)).convert("RGB")) == rgb).all())
    parted = float((t >= 0).mean()); assert abs(parted - old["parted"]) < 1e-9, (c, k, "parted share differs from the earlier paint")
    rows.append({"key": P_MAP + c + "/" + old["file"], "file": c + "/" + old["file"], "size": len(png), "sha256": sha(png)})
    frames.setdefault(c, []).append(dict(old, readback=ok))
    W, H = SIZE.get(c, (640, 360)); small = Image.fromarray(rgb, "RGB").resize((W, H), Image.LANCZOS)
    b = io.BytesIO(); small.save(b, "WEBP", quality=QUALITY, method=6); wp = b.getvalue()
    e = np.abs(np.asarray(Image.open(io.BytesIO(wp)).convert("RGB"), np.int16) - np.asarray(small, np.int16))
    pd = os.path.join(OUT, "sweeps-yr-previews", c); os.makedirs(pd, exist_ok=True); name = old["file"].replace(".png", ".webp")
    open(os.path.join(pd, name), "wb").write(wp)
    prows.append({"key": P_PREV + c + "/" + name, "file": c + "/" + name, "of": c + "/" + old["file"], "size": len(wp), "sha256": sha(wp),
                  "mean_abs_diff": round(float(e.mean()), 3), "p99_abs_diff": int(np.percentile(e, 99))})

SCALE = ("yr (tools/fig13/watch_scale.py): black = not parted within the watch; parted: s = ln(t / 0.3 s) / ln(10000 s / 0.3 s) clamped to 0..1, "
         "sRGB linear between s = 0 #ffe94a, s = 0.15 #ff6b5e, s = 0.40 #e00f1a, s = 1 #6a0010; the 31.9 s watch ends at s = 0.448")
for c, fr in frames.items():
    old = json.load(open(os.path.join(OLD, c, "frames.json")))
    old.update(scale=SCALE, frames=sorted(fr, key=lambda f: f["k"]), readback_all=all(f["readback"] for f in fr),
               painted="8 December 2026 by tools/fig13/shape_yr.py from the stored t* arrays")
    data = json.dumps(old, indent=1).encode(); open(os.path.join(OUT, "sweeps-yr", c, "frames.json"), "wb").write(data)
    rows.append({"key": P_MAP + c + "/frames.json", "file": c + "/frames.json", "size": len(data), "sha256": sha(data)})
    print(c, len(fr), "maps, read back identical:", old["readback_all"], flush=True)
base = {"store": "r2", "bucket": "phyein-usul-runs", "served_at": "/r2/"}
json.dump(dict(base, prefix=P_MAP, note="Shape-slider kick maps (17 x 17 grid, 285 maps of 480 x 270; four lines of 48, 960 x 540) painted on scale " + SCALE +
               ", from the stored t* arrays (indexes kaggle-grid17.json, kaggle-lam48.json, kaggle-mu48.json, kaggle-cdiag48.json; canti48 in kaggle/canti48/). Read by public/simulations/fig13/shapes.html.",
               total_bytes=sum(r["size"] for r in rows), files=rows), open(os.path.join(OUT, "sweeps-yr.json"), "w"), indent=1)
json.dump(dict(base, prefix=P_PREV, note="Small moving copies (WebP quality 80; grid 320 x 180, lines 640 x 360) of the sweeps-yr maps, shown first while they load; colour error against the PNG reduced the same way per file.",
               total_bytes=sum(r["size"] for r in prows), worst_mean_abs_diff=max(r["mean_abs_diff"] for r in prows), files=prows),
          open(os.path.join(OUT, "sweeps-yr-previews.json"), "w"), indent=1)
print(len(rows), "map files,", sum(r["size"] for r in rows), "bytes;", len(prows), "copies,", sum(r["size"] for r in prows), "bytes; worst mean |diff|",
      max(r["mean_abs_diff"] for r in prows))
