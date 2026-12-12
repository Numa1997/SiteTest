"""Print {named destination: 1-based page} of a PDF as JSON (Chromium writes one named destination per #id that a link points to)."""
import json, sys, pymupdf
d = pymupdf.open(sys.argv[1])
print(json.dumps({k: v['page'] + 1 for k, v in d.resolve_names().items() if v.get('page', -1) >= 0}))
