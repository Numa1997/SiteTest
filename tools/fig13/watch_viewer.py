# Fig. 13 deep: build a one-file viewer with a watch slider (10 ... 3000 units) for one window.
# Usage: python3 watch_viewer.py OUT.html TITLE T_SECONDS.npy [WATCH_MAX_S]   (build(..., k=1) draws one kick per pixel)
#   T_SECONDS.npy: float, (H, W), t* in seconds, -1 = not parted within WATCH_MAX_S. H, W even (2 x 2 kicks per pixel).
# Each slider position is a picture painted from the stored t* (t* <= watch: its colour on the fixed scale of watch_scale.py; else
# black), embedded as WebP. The colour bar is drawn once and never changes; a marker shows the watch. Nothing reacts to the pointer.
import sys, os, io, json, base64, math
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import watch_scale as S

def lin(c): c = c / 255.0; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def srgb(l): return np.clip(np.where(l <= 0.0031308, 12.92 * l, 1.055 * l ** (1 / 2.4) - 0.055) * 255 + 0.5, 0, 255).astype(np.uint8)
def frame(t, watch_s, k=2):
    H, W = t.shape; L = lin(S.colour(t, watch_s)).reshape(H // k, k, W // k, k, 3).mean((1, 3)); return Image.fromarray(srgb(L))

def build(out, title, t, watch_max_s, k=2):
    frames = []
    for u in S.WATCHES_UNITS:
        ws = u * S.UNIT
        if ws > watch_max_s * (1 + 1e-6): break
        im = frame(t, ws, k); b = io.BytesIO(); im.save(b, 'WEBP', lossless=True, quality=100, method=6)
        frames.append(dict(units=u, s=round(ws, 2), parted=round(float(((t >= 0) & (t <= ws)).mean()) * 100, 3),
                           src='data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()))
    bar = [dict(s=a, rgb=[round(x * 255) for x in c], x=round(float(S.pos(a)), 4)) for a, c in S.ANCHORS]
    html = PAGE.replace('@@TITLE@@', title).replace('@@FRAMES@@', json.dumps(frames)).replace('@@BAR@@', json.dumps(bar)).replace(
        '@@LO@@', str(S.T_LO)).replace('@@HI@@', str(S.T_HI))
    open(out, 'w').write(html); print(out, len(frames), 'positions', os.path.getsize(out), 'bytes')

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@@TITLE@@</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono&family=IBM+Plex+Sans&family=Instrument+Serif&display=swap" rel="stylesheet">
<style>
:root{--ink:#f5f1ea;--dim:#b9a59b;--bg:#000}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:'IBM Plex Sans',sans-serif}
main{max-width:1600px;margin:0 auto;padding:16px}
h1{font-family:'Instrument Serif',serif;font-weight:400;font-size:clamp(28px,4vw,48px);margin:4px 0 12px}
img{width:100%;height:auto;display:block;image-rendering:auto}
.row{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:12px 0}
input[type=range]{flex:1;min-width:200px;accent-color:#7dc8ea}
.mono{font-family:'IBM Plex Mono',monospace}.dim{color:var(--dim)}
#bar{position:relative;height:30px;border:1px solid #6b5c55;margin:18px 0 34px}
#mark{position:absolute;top:-8px;bottom:-8px;width:2px;background:#fff}
.tick{position:absolute;top:34px;transform:translateX(-50%);font:13px 'IBM Plex Mono',monospace;color:var(--ink);white-space:nowrap}.tick:first-of-type{transform:none}.tick.last{transform:translateX(-100%)}
#cut{position:absolute;top:0;bottom:0;right:0;background:rgba(0,0,0,.72)}
p{max-width:75ch;line-height:1.5}
</style></head><body><main>
<h1>@@TITLE@@</h1>
<img id="pic" alt="Each kick coloured by the time until its twin parts">
<div class="row"><label for="w">Watch</label><input id="w" type="range" min="0" step="1"><span id="say" class="mono"></span></div>
<div id="bar"><div id="cut"></div><div id="mark"></div></div>
<p class="dim">Colour is the elapsed time until a kick and its twin (upper rod turned 0.0001 rad) are 0.1 apart: navy and blue for the first
seconds, light blue by 96 s, green by 300 s, yellow by 958 s. The scale is the same at every watch; a short watch only uses its
blue end. Black: not parted within the watch. Each pixel averages 2 &times; 2 kicks in linear light. How the pictures differ from the stored data: each kick's t* was computed once, on Kaggle, for the longest watch; the picture for a shorter watch is that same stored t* with every kick beyond the watch shown black. Nothing is recomputed and nothing is blended between watches.</p>
</main><script>
const F=@@FRAMES@@,B=@@BAR@@,LO=@@LO@@,HI=@@HI@@;const w=document.getElementById('w'),pic=document.getElementById('pic'),say=document.getElementById('say'),bar=document.getElementById('bar');
const pos=s=>Math.min(1,Math.max(0,Math.log(Math.min(Math.max(s,LO),HI)/LO)/Math.log(HI/LO)));
bar.style.background='linear-gradient(90deg,'+B.map(b=>`rgb(${b.rgb})`+' '+(b.x*100)+'%').join(',')+')';
[0.3,1,3,10,30,96,300,958].forEach(s=>{const d=document.createElement('div');d.className='tick';d.style.left=(pos(s)*100)+'%';d.textContent=s+' s';if(s===HI)d.classList.add('last');bar.appendChild(d)});
w.max=F.length-1;w.value=F.length-1;let shown=-1,last=0,timer=0;
function show(){const i=+w.value;if(i===shown)return;shown=i;const f=F[i];pic.src=f.src;const x=pos(f.s)*100;
document.getElementById('mark').style.left=x+'%';document.getElementById('cut').style.left=x+'%';
const now=performance.now(),txt=`${f.units} units = ${f.s} s; parted: ${f.parted} %`;clearTimeout(timer);
if(now-last>=250){say.textContent=txt;last=now}else timer=setTimeout(()=>{say.textContent=txt;last=performance.now()},250-(now-last));}
w.addEventListener('input',show);show();window.__watch={frames:F.length,show};
</script></body></html>"""

if __name__ == '__main__':
    t = np.load(sys.argv[3]); build(sys.argv[1], sys.argv[2], t, float(sys.argv[4]) if len(sys.argv) > 4 else 1e9)
