# Fig. 13, eye watch: build the Kaggle GPU kernel of the 1024 fill from kaggle_fill.py and the Kaggle save request.
#   python3 fill_launch.py COMMIT CPU_CKPT CPU_CKPT_SHA SETUP_SHA TAG SLUG MACHINE CARDS OUT_DIR [RESUME RESUME_SHA]
# CARDS: 'strong64' (refuse cards slow in 64-bit) or 'any' (Numa's choice to run on T4s: exact float64, slower).
# CPU_CKPT: the landed checkpoint of the 512 run that the fill must reach (k<step>.npz); MACHINE: the Kaggle machineShape asked for.
# Writes OUT_DIR/kernel.py and OUT_DIR/request.json (the fields of the Kaggle connector's save_notebook; GPU on, internet on, private).
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
commit, ckpt, ckpt_sha, setup_sha, tag, slug, machine, cards, od = sys.argv[1:10]; resume, resume_sha = (sys.argv[10:12] + ['', ''])[:2]
assert cards in ('strong64', 'any')
os.makedirs(od, exist_ok=True); src = open(os.path.join(HERE, 'kaggle_fill.py')).read()
for k, v in dict(COMMIT=commit, CPU_CKPT=ckpt, CPU_CKPT_SHA=ckpt_sha, SETUP_SHA=setup_sha, TAG=tag, CARDS=cards, RESUME=resume, RESUME_SHA=resume_sha).items():
    assert src.count(f'@@{k}@@') == 1, k; src = src.replace(f'@@{k}@@', v)
assert not re.search(r'@@[A-Z_]+@@', src); compile(src, 'kernel', 'exec'); open(os.path.join(od, 'kernel.py'), 'w').write(src)
json.dump(dict(slug=slug, newTitle=slug.split('/')[-1], text=src, language='python', kernelType='script', isPrivate=True, enableGpu=True,
               enableInternet=True, machineShape=machine, sessionTimeoutSeconds=43200, kernelExecutionType='SaveAndRunAll'),
          open(os.path.join(od, 'request.json'), 'w'))
print(dict(chars=len(src), slug=slug, tag=tag, machine=machine, cpu_ckpt=ckpt))
