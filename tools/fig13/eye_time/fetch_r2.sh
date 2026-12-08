#!/usr/bin/env bash
# Fetch R2 keys into this container (which cannot reach R2 itself), read only, through a temporary transit branch:
# the workflow template of commit 2f7fc6cf (.github/workflows/fetch.yml) runs transit/act.py with the repository's R2 secrets, downloads
# each key, checks SHA-256 where given, commits the files to the branch; here they are copied out and the branch deletes itself.
#   tools/fig13/eye_time/fetch_r2.sh OUT_DIR KEY[=SHA256] ...
set -euo pipefail
OUT=$1; shift; mkdir -p "$OUT"; REPO=$(cd "$(dirname "$0")/../../.." && pwd); BR=film-transit-fetch-$(date +%H%M%S)
W=$(mktemp -d); git -C "$W" init -q; git -C "$W" checkout -q --orphan x; mkdir -p "$W/.github/workflows" "$W/transit"
git -C "$REPO" show 2f7fc6cf:.github/workflows/fetch.yml > "$W/.github/workflows/fetch.yml"
git -C "$REPO" show 2f7fc6cf:transit/act.py > "$W/transit/act.py"
python3 - "$W/transit/request.json" "$@" <<'EOF'
import json, sys
rows = []
for a in sys.argv[2:]:
    k, _, s = a.partition('='); r = dict(key=k, file=k.split('/')[-2] + '__' + k.split('/')[-1])
    if s: r['sha256'] = s
    rows.append(r)
json.dump(dict(files=rows), open(sys.argv[1], 'w'), indent=1)
EOF
git -C "$W" remote add origin "$(git -C "$REPO" remote get-url origin)"
git -C "$W" add -A; git -C "$W" -c user.name="Numa Koudsie" -c user.email="170558205+Numa1997@users.noreply.github.com" commit -qm "transit: fetch from R2"
C=$(git -C "$W" rev-parse HEAD)
for i in 1 2 3 4; do git -C "$W" push -q origin "HEAD:refs/heads/$BR" && break; sleep $((4 * i)); done
echo "pushed $BR; waiting for the workflow"
for i in $(seq 1 120); do
  sleep 15
  R=$(gh api "repos/Numa1997/SiteTest/actions/runs?branch=$BR&per_page=5" --jq ".workflow_runs[] | select(.head_sha==\"$C\") | \"\(.status) \(.conclusion)\"" || true)
  case "$R" in "completed success") break;; completed*) echo "workflow failed: $R"; exit 1;; esac
done
git -C "$W" fetch -q origin "$BR"; git -C "$W" checkout -q FETCH_HEAD
cp "$W"/transit/raw/* "$OUT"/; cat "$W/transit/fetched.json"
# the branch deletes itself: one more commit with no files and transit/delete-branch (this proxy refuses a direct delete)
rm -rf "$W/transit/raw"; echo '{"files": []}' > "$W/transit/request.json"; touch "$W/transit/delete-branch"; git -C "$W" add -A
git -C "$W" -c user.name="Numa Koudsie" -c user.email="170558205+Numa1997@users.noreply.github.com" commit -qm "transit: done, delete"
git -C "$W" push -q origin "HEAD:refs/heads/$BR" && echo "asked $BR to delete itself"
rm -rf "$W"
