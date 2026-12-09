#!/usr/bin/env bash
# Fig. 13 eye fill on GitHub runners: fetch the 512 run's setup and checkpoint from their public R2 addresses (transit/fill.json gives keys
# and SHA-256) into in/, and stop unless both SHA-256 match. Used by every job of fill_workflow.yml.
set -euo pipefail
mkdir -p in out
get() {  # key sha file
  for i in 1 2 3 4; do curl -fsSL --retry 3 "https://phyeinusul.com/r2/$1" -o "in/$3" && break; sleep $((i * 10)); done
  echo "$2  in/$3" | sha256sum -c -
}
get "$(jq -r .setup_key transit/fill.json)" "$(jq -r .setup_sha transit/fill.json)" setup.npz
get "$(jq -r .cpu_key transit/fill.json)" "$(jq -r .cpu_sha transit/fill.json)" cpu.npz
lscpu | grep -m1 'Model name'; nproc
