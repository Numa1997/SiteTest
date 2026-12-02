#!/usr/bin/env bash
# usage: launch_gpu.sh COMMIT SUBRUN RUNS   (GPU on, internet off, no machine shape)
SP=${SP:-$(mktemp -d)}
cd "$(git rev-parse --show-toplevel)" && python3 tools/spill/build_audit_0004.py $SP/nb.py "$1" "$2" slosh 0 1 "$3" gpu | tail -1
python3 - "$SP" > $SP/aud.json <<'PY'
import json, sys
print(json.dumps(dict(slug="numakoudsie/" + __import__("os").environ.get("SLUG", "step4-energy-audit-cpu"), text=open(sys.argv[1] + "/nb.py").read(), language="python", kernelType="script", isPrivate=True,
  enableGpu=True, enableTpu=False, enableInternet=False, datasetDataSources=[], competitionDataSources=[], kernelDataSources=[], modelDataSources=[], categoryIds=[])))
PY
date -u '+%H:%M:%S UTC push'; curl -s -m 60 "https://api.kaggle.com/v1/kernels.KernelsApiService/SaveKernel" -H 'Content-Type: application/json' --data-binary @$SP/aud.json; echo
