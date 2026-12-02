#!/usr/bin/env bash
# usage: launch_l45.sh SLUG COMMIT GPU(0|1) "K=V;K=V"   (pushes a new version of notebook SLUG running rest_variants.py: 4.5 by default, 4.4 with STEP4=1)
SP=${SP:-$(mktemp -d)}
cd "$(git rev-parse --show-toplevel)" && python3 tools/spill/build_l45_offline.py $SP/nb.py "$2" 0 "$4" | tail -1
python3 - "$SP" "$1" "$3" > $SP/k.json <<'PY'
import json, sys
print(json.dumps(dict(slug="numakoudsie/" + sys.argv[2], text=open(sys.argv[1] + "/nb.py").read(), language="python", kernelType="script", isPrivate=True,
  enableGpu=sys.argv[3] == "1", enableTpu=False, enableInternet=False, datasetDataSources=[], competitionDataSources=[], kernelDataSources=[], modelDataSources=[], categoryIds=[])))
PY
date -u '+%H:%M:%S UTC push'; curl -s -m 60 "https://api.kaggle.com/v1/kernels.KernelsApiService/SaveKernel" -H 'Content-Type: application/json' --data-binary @$SP/k.json; echo
