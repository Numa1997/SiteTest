# Fig. 13, eye watch: build the Kaggle kernel from kaggle_watch.py and the Kaggle save request (CPU only, internet on, private).
#   python3 kaggle_launch.py COMMIT CKPT CKPT_SHA SETUP_SHA SCALE_SHA STOP_S TAG SLUG OUT_DIR
# Writes OUT_DIR/kernel.py and OUT_DIR/request.json (the fields of the Kaggle connector's save_notebook).
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
commit, ckpt, ckpt_sha, setup_sha, scale_sha, stop_s, tag, slug, od = sys.argv[1:10]; os.makedirs(od, exist_ok=True)
src = open(os.path.join(HERE, 'kaggle_watch.py')).read()
for k, v in dict(COMMIT=commit, CKPT=ckpt, CKPT_SHA=ckpt_sha, SETUP_SHA=setup_sha, SCALE_SHA=scale_sha, STOP_S=stop_s, TAG=tag).items():
    assert src.count(f'@@{k}@@') == 1, k; src = src.replace(f'@@{k}@@', v)
import re; assert not re.search(r'@@[A-Z_]+@@', src); compile(src, 'kernel', 'exec'); open(os.path.join(od, 'kernel.py'), 'w').write(src)
json.dump(dict(slug=slug, newTitle=slug.split('/')[-1], text=src, language='python', kernelType='script', isPrivate=True, enableGpu=False,
               enableInternet=True, sessionTimeoutSeconds=43200, kernelExecutionType='SaveAndRunAll'), open(os.path.join(od, 'request.json'), 'w'))
print(dict(chars=len(src), slug=slug, tag=tag, stop_s=stop_s))
