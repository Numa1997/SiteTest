# Fig. 13 eye fill on GitHub runners: start it. Makes the branch fill1024-<tag> from origin/main with the workflow (fill_workflow.yml, copied
# to .github/workflows/) and transit/fill.json, and pushes it; the push starts the workflow, which deletes the branch when it has stored
# everything in R2. Run it only with Numa's start.
#   python3 fill_gh_launch.py TAG STOP_STEP CPU_KEY CPU_SHA [--shards 40] [--steps C,M,U] [--test-step K] [--no-push]
# CPU_KEY is the 512 run's checkpoint at STOP_STEP (key under data/fig13/fractal-time/eye-live/v1/), CPU_SHA its SHA-256.
import argparse, json, os, shutil, subprocess, tempfile
ap = argparse.ArgumentParser(); ap.add_argument('tag'); ap.add_argument('stop', type=int); ap.add_argument('cpu_key'); ap.add_argument('cpu_sha')
ap.add_argument('--shards', type=int, default=40); ap.add_argument('--steps'); ap.add_argument('--test-step', type=int); ap.add_argument('--no-push', action='store_true')
a = ap.parse_args(); PFX = 'data/fig13/fractal-time/eye-live/v1/'; HERE = os.path.dirname(os.path.abspath(__file__))
cfg = dict(tag=a.tag, stop=a.stop, shards=a.shards, setup_key=PFX + 'setup/setup.npz',
           setup_sha='e954908118f14df3416a61af0354bfdd7f35c5bfc17339a6c970a0f9a9ac6d0e', cpu_key=PFX + a.cpu_key, cpu_sha=a.cpu_sha)
if a.steps: cfg['steps'] = a.steps
if a.test_step: cfg['test_step'] = a.test_step
git = lambda *x, **k: subprocess.run(['git', *x], check=True, text=True, capture_output=True, **k).stdout.strip()
root = git('rev-parse', '--show-toplevel', cwd=HERE); git('fetch', '-q', 'origin', 'main', cwd=root)
wt = tempfile.mkdtemp(prefix='fill1024-'); br = f'fill1024-{a.tag}'
git('worktree', 'add', '-q', '--detach', wt, 'origin/main', cwd=root)
try:
    os.makedirs(f'{wt}/.github/workflows', exist_ok=True); os.makedirs(f'{wt}/transit', exist_ok=True)
    shutil.copy(f'{wt}/tools/fig13/eye_live/fill_workflow.yml', f'{wt}/.github/workflows/fill1024.yml')
    json.dump(cfg, open(f'{wt}/transit/fill.json', 'w'), indent=1)
    git('add', '-A', '.github/workflows/fill1024.yml', 'transit/fill.json', cwd=wt)
    env = dict(os.environ, GIT_AUTHOR_NAME='Numa Koudsie', GIT_COMMITTER_NAME='Numa Koudsie',
               GIT_AUTHOR_EMAIL='170558205+Numa1997@users.noreply.github.com', GIT_COMMITTER_EMAIL='170558205+Numa1997@users.noreply.github.com')
    git('commit', '-qm', f'eye fill 1024: run {a.tag}', cwd=wt, env=env); sha = git('rev-parse', 'HEAD', cwd=wt)
    print(json.dumps(cfg, indent=1), '\ncommit', sha, '\nbranch', br)
    if not a.no_push: print(git('push', '-u', 'origin', f'HEAD:refs/heads/{br}', cwd=wt))
finally:
    git('worktree', 'remove', '--force', wt, cwd=root)
