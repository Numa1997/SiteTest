#!/usr/bin/env bash
# usage: wait2.sh OUTDIR   (waits for the notebook to end, downloads outputs keeping their folders, prints UTC status changes)
SP=${SP:-$(mktemp -d)}
st() { curl -s -m 30 "https://api.kaggle.com/v1/kernels.KernelsApiService/GetKernelSessionStatus" -H 'Content-Type: application/json' -d "{\"userName\":\"numakoudsie\",\"kernelSlug\":\"${SLUG:-step4-energy-audit-cpu}\"}"; }
prev=""; while true; do s=$(st); [ "$s" != "$prev" ] && { echo "$(date -u +%H:%M:%S) UTC $s"; prev="$s"; }; case "$s" in *COMPLETE*|*ERROR*|*CANCEL*) break;; esac; sleep 20; done
curl -s -m 60 "https://api.kaggle.com/v1/kernels.KernelsApiService/ListKernelSessionOutput" -H 'Content-Type: application/json' -d "{\"userName\":\"numakoudsie\",\"kernelSlug\":\"${SLUG:-step4-energy-audit-cpu}\"}" > $SP/out.json
mkdir -p "$1"; python3 - "$SP" "$1" <<'PY'
import json, sys, subprocess, os
sp, D = sys.argv[1], sys.argv[2]; d = json.load(open(sp + "/out.json"))
for f in d.get("files", []):
    dst = os.path.join(D, f["fileName"]); os.makedirs(os.path.dirname(dst), exist_ok=True)
    subprocess.run(["curl", "-s", "-m", "300", "-o", dst, f["url"]], check=True)
open(D + "/kaggle_log.json", "w").write(d.get("log", ""))
for e in json.loads(d.get("log", "[]") or "[]"):
    t = e["data"]
    if "rror" in t or "Trace" in t or t.startswith("RUN") or "steps to" in t or "ident:" in t or "start " in t or "end rc" in t: print(t[:200].rstrip())
PY
