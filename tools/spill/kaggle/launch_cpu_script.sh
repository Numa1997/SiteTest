#!/usr/bin/env bash
# usage: launch_cpu_script.sh COMMIT SUBRUN SCRIPT ["K=V;K=V"]   (pushes a new CPU version of step4-energy-audit-cpu running one standalone script)
SP=${SP:-$(mktemp -d)}
cd "$(git rev-parse --show-toplevel)" && python3 tools/spill/build_noiseA.py $SP/nb.py "$1" "$2" "$3" "$4" | tail -1
python3 - "$SP" > $SP/aud.json <<'PY'
import json, sys
print(json.dumps(dict(slug="numakoudsie/step4-energy-audit-cpu", text=open(sys.argv[1] + "/nb.py").read(), language="python", kernelType="script", isPrivate=True,
  enableGpu=False, enableTpu=False, enableInternet=False, datasetDataSources=[], competitionDataSources=[], kernelDataSources=[], modelDataSources=[], categoryIds=[])))
PY
date -u '+%H:%M:%S UTC push'; curl -s -m 60 "https://api.kaggle.com/v1/kernels.KernelsApiService/SaveKernel" -H 'Content-Type: application/json' --data-binary @$SP/aud.json; echo
