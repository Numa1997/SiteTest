'use strict';
const fs=require('fs'),path=require('path'),http=require('http'),crypto=require('crypto');
const {chromium}=require('playwright');
const T=process.env.AUDIT_DIR||'/tmp/fig4', DIST=T+'/site/dist', DATA=T+'/data';/* data: transverse_longitudinal.py output; dist: npm run build */
const PAGE='/simulations/Transverse%20and%20longitudinal%20waves.html';
const TYPES={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.woff2':'font/woff2'};
let mode={}; const requests=[];
function serve(){return new Promise(ok=>{const s=http.createServer(async(q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);try{let body;
 if(u.startsWith('/r2/')){const f=path.basename(u);requests.push(f);if(mode.delay&&mode.delay[f])await new Promise(z=>setTimeout(z,mode.delay[f]));
   if(mode.missing===f)throw 0; body=fs.readFileSync(DATA+'/'+f); if(mode.mutate)body=mode.mutate(f,body); if(mode.corrupt===f){body=Buffer.from(body);body[body.length-100]^=1;} if(mode.short===f)body=body.slice(0,-8);}
 else {body=fs.readFileSync(path.join(DIST,path.normalize(u))); if(mode.gen&&u.endsWith('generations.json'))body=mode.gen(body);}
 r.writeHead(200,{'content-type':TYPES[path.extname(u)]||'application/octet-stream','cache-control':'no-store'});r.end(body);}catch(e){r.writeHead(404);r.end();}});s.listen(0,'127.0.0.1',()=>ok(s));});}
/* record every drawing call on the figure's canvas, frame by frame */
const HOOK=()=>{const P=CanvasRenderingContext2D.prototype; window.__f=[];
 ['arc','moveTo','lineTo','fillRect','fillText','clearRect'].forEach(n=>{const o=P[n];P[n]=function(...a){if(this.canvas.id==='waves'){if(n==='clearRect')window.__f=[];else window.__f.push([n,...a]);}return o.apply(this,a);};});
 const g=CanvasGradient.prototype.addColorStop;CanvasGradient.prototype.addColorStop=function(o,c){window.__f.push(['stop',o,c]);return g.call(this,o,c);};};
/* independent physics, from the formulas, no page code */
const VERIFY=()=>{window.__verify=function(){const ds=Sim.data.ds,g=n=>ds.get(n),bad=[],worst={};
 const up=(k,d,lim)=>{if(!(d<=(worst[k]||0)))worst[k]=d; if(!(d<=lim))bad.push(k+' off by '+d);};
 const V=id=>+document.getElementById(id).value,A=V("amp"),f=V("freq"),lam=V("lambda"),N=V("count"),wt=g("omegaT");
 const k=2*Math.PI/lam,om=2*Math.PI*f,AL=Math.min(A,0.8*lam/(2*Math.PI));
 const want={A,f,lambda:lam,N,k,omega:om,T:1/f,v:f*lam,L_over_lam:640/lam,AL,Ak:A*k,ALk:AL*k,rho_max:1/(1-AL*k),rho_min:1/(1+AL*k),slope_deg:Math.atan(A*k)*180/Math.PI,Aomega:A*om,follow:Math.floor((N-1)/2)};
 for(const n in want)up(n,Math.abs(g(n)-want[n]),1e-9*Math.max(1,Math.abs(want[n])));
 const box=document.getElementById('waves'),w=g('box_w'),h=g('box_h'),s=(w-44)/640,yT=0.3*h,yL=0.77*h;
 const P={X:[],phase:[],xi:[],vxi:[],yi_px:[],sL:[],xL:[],vs:[],rho:[],comp:[],xl_px:[]};
 for(let i=0;i<N;i++){const X=i*640/(N-1),p=k*X-wt,sn=Math.sin(p),cs=Math.cos(p);P.X.push(X);P.phase.push(p);P.xi.push(A*sn);P.vxi.push(-A*om*cs);P.yi_px.push(yT-A*s*sn);P.sL.push(AL*sn);P.xL.push(X+AL*sn);P.vs.push(-AL*om*cs);P.rho.push(1/(1+AL*k*cs));P.comp.push(Math.max(0,-cs));P.xl_px.push(22+(X+AL*sn)*s);}
 const lim={X:1e-9,phase:1e-9,xi:2e-5,vxi:2.5e-4,yi_px:6e-5,sL:2e-5,xL:2e-5,vs:2.5e-4,rho:2e-5,comp:1e-6,xl_px:6e-5};
 for(const n in P){const a=g(n);if(a.length!==N){bad.push(n+' length');continue;}for(let i=0;i<N;i++)up(n,Math.abs(a[i]-P[n][i]),lim[n]);}
 const mod=(x,m)=>((x%m)+m)%m, cr=mod((Math.PI/2+wt)/k,lam), co=mod((Math.PI+wt)/k,lam);
 up('crest',Math.abs(g('crest')-cr),1e-7);up('comp0',Math.abs(g('comp0')-co),1e-7);
 /* what was drawn */
 const F=window.__f, arcs=F.filter(c=>c[0]==='arc');
 if(arcs.length!==2*N)bad.push('arcs '+arcs.length); else for(let i=0;i<N;i++){up('px_Tbead',Math.hypot(arcs[i][1]-(22+P.X[i]*s),arcs[i][2]-P.yi_px[i]),1e-4);up('px_Lbead',Math.hypot(arcs[N+i][1]-P.xl_px[i],arcs[N+i][2]-yL),1e-4);}
 const marks=F.filter((c,i)=>c[0]==='lineTo'&&F[i-1]&&F[i-1][0]==='lineTo'&&F[i-2]&&F[i-2][0]==='moveTo'&&Math.abs(F[i-1][1]-F[i-2][1]-10)<1e-9);
 const wantM=[];for(let X=cr;X<=640;X+=lam)wantM.push([22+X*s,yT-A*s-8]);for(let X=co;X<=640;X+=lam)wantM.push([22+X*s,yL-34-6]);
 if(marks.length!==wantM.length)bad.push('markers '+marks.length+' vs '+wantM.length);else marks.forEach((m,i)=>up('px_marker',Math.hypot(m[1]-wantM[i][0],m[2]-wantM[i][1]),1e-5));
 const stops=F.filter(c=>c[0]==='stop');if(stops.length!==65)bad.push('stops '+stops.length);else stops.forEach((c,i)=>up('shade_alpha',Math.abs(parseFloat(c[2].split(',')[3])-(0.03+0.2*Math.max(0,-Math.cos(k*i*10-wt)))),0.00051));
 let j=F.findIndex(c=>c[0]==='moveTo'&&Math.abs(c[1]-22)<1e-9&&Math.abs(c[2]-(yT-A*s*Math.sin(-wt)))<1e-4&&F[F.indexOf(c)+2][0]==='lineTo');
 if(j<0)bad.push('curve start');else for(let q=1;q<=214;q++){const X=q<214?q*3:640,c=F[j+q];up('px_curve',Math.hypot(c[1]-(22+X*s),c[2]-(yT-A*s*Math.sin(k*X-wt))),1e-4);}
 const txt={'r-v':Math.round(f*lam)+' px/s','r-t':(1/f).toFixed(2)+' s','r-k':k.toFixed(4)+' /px','r-al':AL.toFixed(0)+' px'+(AL<A?' (cap)':'')};
 for(const id in txt){const got=document.getElementById(id).textContent;if(got!==txt[id])bad.push(id+' shows '+got+' want '+txt[id]);}
 /* the panel's own checks */
 let checks=0;for(const n in Sim.data.check){const v=ds.vars[n];if(!v||n.startsWith('cv_'))continue;const m=v.dims.length?v.data.length:1;for(let i=0;i<m;i++){const r=Sim.data.check[n](i),st=v.dims.length?v.data[i]:v.data;if(!r)continue;checks++;if(typeof st!=='number'){if(String(st)!==String(r.value))bad.push('panel check '+n);continue;}const tol=1e-9*Math.max(Math.abs(st),Math.abs(r.value),1e-12)+1e-12+(r.tol||0);if(!(Math.abs(st-r.value)<=tol))bad.push('panel check DIFFER '+n+'['+i+'] '+Math.abs(st-r.value));}}
 return {bad:bad.slice(0,8),nbad:bad.length,worst,checks,wt};};};
const set=async(page,v)=>page.evaluate(async v=>{['amp','freq','lambda','count'].forEach((id,i)=>{const e=document.getElementById(id);e.value=v[i];e.dispatchEvent(new Event('input',{bubbles:true}));});
 for(let n=0;n<600&&!Sim.play.ready();n++){Sim.play.ready(()=>{});await new Promise(z=>setTimeout(z,5));}
 document.getElementById('lambda').dispatchEvent(new Event('input',{bubbles:true}));
 await new Promise(z=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(z))));},v);
module.exports={serve,HOOK,VERIFY,set,chromium,PAGE,requests,fs,crypto,DATA,T,setMode:m=>{mode=m;}};
