# Fig. 13: rebuild the data of the three films (watch, strobe, wall) and of the combined film from the merged full-tail arrays.
# Runs on Kaggle CPU (tools/fig13/kaggle_cpu_launch.py with this script and its inputs; the three data scripts are packed by the launcher
# as text into IN/scripts/). Lays the inputs out as the scripts expect (SP/deep, SP/r1, SP/leaf, SP/kS1, SP/strobe-old), then runs
# wall_data.py, film_watch_data.py and film_strobe_data.py, and writes combined/data.json with eye_full_watch from merge.json.
import sys, os, json, shutil, subprocess
IN, OUT = sys.argv[1], sys.argv[2]; SP = os.path.join(OUT, 'sp'); os.makedirs(SP, exist_ok=True)
lay = {'deep/eye_t_full.npy': 'eye_t_full.npy', 'deep/eye_t_3000.npy': 'eye_t_3000.npy', 'r1/rings200_tstar_full.npy': 'rings200_tstar_full.npy',
       'r1/F_R1_rings200_tstar_s.npy': 'F_R1_rings200_tstar_s.npy', 'r1/F_R1_rings200_E.npy': 'F_R1_rings200_E.npy', 'r1/F_R1_rings200_phi.npy': 'F_R1_rings200_phi.npy',
       'leaf/sheet_E91_4k_t.npy': 'sheet_E91_4k_t.npy', 'kS1/F_L1_sheet_E91_4k.json': 'F_L1_sheet_E91_4k.json', 'kS1/F_L1_sheet_E91_4k_index.npy': 'F_L1_sheet_E91_4k_index.npy',
       'kS1/F_L1_sheet_E91_4k_tsteps.npy': 'F_L1_sheet_E91_4k_tsteps.npy', 'strobe-old/data.json': 'strobe_data.json'}
for dst, src in lay.items():
    if os.path.exists(os.path.join(IN, src)): os.makedirs(os.path.dirname(os.path.join(SP, dst)), exist_ok=True); os.symlink(os.path.join(IN, src), os.path.join(SP, dst))
S = os.path.join(IN, 'scripts'); run = lambda *a: subprocess.run([sys.executable, *a], check=True, cwd=S)
run('wall_data.py', SP, os.path.join(OUT, 'wall'))
run('film_watch_data.py', SP, os.path.join(OUT, 'wall'), os.path.join(OUT, 'watch'))
run('film_strobe_data.py', SP, os.path.join(OUT, 'strobe'))
m = json.load(open(os.path.join(IN, 'merge.json'))); c = json.load(open(os.path.join(IN, 'combined_data.json')))
c['eye_full_watch'] = bool(m.get('eye_full_watch')); c['merge'] = m['maps']
os.makedirs(os.path.join(OUT, 'combined'), exist_ok=True); json.dump(c, open(os.path.join(OUT, 'combined', 'data.json'), 'w'), indent=1)
shutil.rmtree(SP); print('done', json.dumps(m['maps'])[:2000])
