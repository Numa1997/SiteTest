"""Small moving pictures for the shape slider (public/simulations/fig13/shapes.html), 8 December 2026.

The stored kick maps of the four shape curves (lam48, mu48, cdiag48, canti48: 192 PNGs of 960 x 540, 40.5 MB together) take about
32 s to arrive on a 10 Mbit/s phone line, so a first drag of the bars outran the pictures. This script makes one small lossy WebP per
map (640 x 360, quality 80, about 17 kB; 3.3 MB for all 192) that the page fetches first and shows WHILE a bar moves. When the bar
rests, the page shows the stored PNG itself. The WebP is a smaller copy of a stored map, not a new map; its colours differ from the
PNG's by the amount this script measures and writes into the index (mean and 99th percentile of |difference| per channel, against
the PNG reduced to 640 x 360 the same way).

Usage: python3 tools/fig13/shape_previews.py <folder with lam48/ mu48/ cdiag48/ canti48/ as stored in R2> <out folder>
       python3 tools/fig13/shape_previews.py <folder with grid17/> <out folder> grid17
       (the 17 x 17 grid of 8 December: maps of 480 x 270, copies of 320 x 180 under sweeps-grid17-previews/)
Writes <out>/<curve>/kick_KK.webp and <out>/index.json (R2 key, size, SHA-256, error of each picture)."""
import hashlib, io, json, os, sys
import numpy as np
from PIL import Image

W, H, QUALITY = 640, 360, 80
PREFIX = "data/fig13/fractal-time/runs/sweeps-curves-previews/"

def main(src, out, curves=("lam48", "mu48", "cdiag48", "canti48")):
    global W, H, PREFIX
    if curves == ("grid17",): W, H, PREFIX = 320, 180, "data/fig13/fractal-time/runs/sweeps-grid17-previews/"
    files, worst = [], 0.0
    for c in curves:
        fr = json.load(open(os.path.join(src, c, "frames.json")))["frames"]
        os.makedirs(os.path.join(out, c), exist_ok=True)
        for f in fr:
            small = Image.open(os.path.join(src, c, f["file"])).convert("RGB").resize((W, H), Image.LANCZOS)
            b = io.BytesIO(); small.save(b, "WEBP", quality=QUALITY, method=6); data = b.getvalue()
            back = np.asarray(Image.open(io.BytesIO(data)).convert("RGB"), dtype=np.int16)
            d = np.abs(back - np.asarray(small, dtype=np.int16))
            name = f["file"].replace(".png", ".webp"); open(os.path.join(out, c, name), "wb").write(data)
            files.append({"key": PREFIX + c + "/" + name, "file": c + "/" + name, "of": c + "/" + f["file"], "size": len(data),
                          "sha256": hashlib.sha256(data).hexdigest(), "mean_abs_diff": round(float(d.mean()), 3),
                          "p99_abs_diff": int(np.percentile(d, 99))})
            worst = max(worst, files[-1]["mean_abs_diff"])
    idx = {"store": "r2", "bucket": "phyein-usul-runs", "served_at": "/r2/", "prefix": PREFIX,
           "note": f"Moving previews of the {len(files)} shape-slider kick maps ({W} x {H}, WebP quality {QUALITY}) made by tools/fig13/shape_previews.py "
                   "from the stored PNGs (indexes " + ("sweeps-grid17.json" if curves == ("grid17",) else "sweeps-curves.json, sweeps-curves-cdiag48.json, canti48") + "). Shown only while a bar moves; "
                   "the PNG is shown when it rests. Colour error per channel against the PNG reduced the same way: see each file.",
           "total_bytes": sum(f["size"] for f in files), "worst_mean_abs_diff": worst, "files": files}
    json.dump(idx, open(os.path.join(out, "index.json"), "w"), indent=1)
    print(len(files), "previews,", idx["total_bytes"], "bytes, worst mean |diff|", worst,
          "largest p99", max(f["p99_abs_diff"] for f in files))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], *([tuple(sys.argv[3:])] if len(sys.argv) > 3 else []))
