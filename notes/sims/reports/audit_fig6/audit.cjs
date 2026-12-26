/* Audit harness for Fig. 6 (26 December 2026). Build first (npm run build), put the stored files in $AUDIT_DIR/data, then:
   AUDIT_DIR=/tmp/a node notes/sims/reports/audit_fig6/audit.cjs main|panel|damage|slow|walk|compare
   'compare' also needs the page before wiring: git show 62dbd5e:public/simulations/wave-interference.html > dist/simulations/zz-before.html */
const fs=require('fs'),path=require('path'),http=require('http');const {chromium}=require('playwright');
const S=process.env.AUDIT_DIR||'.',DIST=path.resolve(__dirname,'../../../../dist');   // AUDIT_DIR/data holds the stored files
const T={'.html':'text/html; charset=utf-8','.js':'text/javascript','.css':'text/css','.json':'application/json','.woff2':'font/woff2','.svg':'image/svg+xml'};
let mode='ok';
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);try{let b;const slow=mode==='slow'&&u.endsWith('tables.bin');if(u.startsWith('/r2/')){const n=path.basename(u);if(mode==='404'&&n==='tables.bin')throw 0;b=fs.readFileSync(path.join(S,'data',n));if(mode==='flip'&&n==='tables.bin'){b=Buffer.from(b);b[30000]^=1;}srv.got=(srv.got||new Set).add(n);}else b=fs.readFileSync(path.join(DIST,path.normalize(u)));const go=()=>{r.writeHead(200,{'content-type':T[path.extname(u)]||'application/octet-stream'});r.end(b);};slow?setTimeout(go,6000):go();}catch(e){r.writeHead(404);r.end();}});
/* independent reference: equations written here, Math.sin, values read from the slider elements */
const REF=()=>{const ds=Sim.data.ds,g=n=>ds.get(n),cards=[...document.querySelectorAll('.wave')];
 const W=cards.map(c=>{const i=[...c.querySelectorAll('input')];return{A:+i[0].value,f:+i[1].value,p:+i[2].value,s:+i[3].value}});
 const t=g('t'),M=g('M'),A=g('A'),N=g('N'),bad={};const mx=(k,v)=>{if(!(v<=(bad[k]??0)))bad[k]=v};
 // store versus sliders
 W.forEach((w,i)=>{mx('slider_A',Math.abs(A[i]-w.A));mx('slider_f',Math.abs(g('f')[i]-w.f));mx('slider_phi',Math.abs(g('phi')[i]-w.p));mx('slider_s',Math.abs(g('s')[i]-w.s))});
 // use stored parameters (the sliders are compared above)
 const P=Array.from(A,(a,i)=>({A:a,f:g('f')[i],p:g('phi')[i],s:g('s')[i]}));
 const y=(w,X)=>w.A*Math.sin(2*Math.PI*w.f*(X/200-w.s*t)+w.p);
 let pk=0;for(let j=0;j<=M;j++){const X=800*j/M;let sum=0;P.forEach((w,i)=>{const v=y(w,X);sum+=v;mx('y_comp',Math.abs(g('y_comp')[i*(M+1)+j]-v))});mx('y_sum',Math.abs(g('y_sum')[j]-sum));pk=Math.max(pk,Math.abs(sum));}
 mx('peak',Math.abs(g('peak')-pk));
 const sA=P.reduce((a,w)=>a+w.A,0);mx('sum_A',Math.abs(g('sum_A')-sA));
 P.forEach((w,i)=>{mx('k',Math.abs(g('k')[i]-2*Math.PI*w.f/200));mx('omega',Math.abs(g('omega')[i]-2*Math.PI*w.f*w.s));mx('lam',Math.abs(g('lam')[i]-200/w.f));mx('v',Math.abs(g('v')[i]-200*w.s));mx('nu',Math.abs(g('nu')[i]-w.f*w.s))});
 // spectrum
 const G=new Map;P.forEach(w=>{const nu=Math.round(w.f*w.s*1e6)/1e6,e=G.get(nu)||[0,0];e[0]+=w.A*Math.cos(w.p);e[1]+=w.A*Math.sin(w.p);G.set(nu,e)});
 const L=[...G].map(([nu,e])=>[nu,nu===0?Math.abs(e[1]):Math.hypot(...e)]);if(L.length!==g('nu_line').length)bad.line_count=[L.length,g('nu_line').length];
 L.forEach((l,i)=>{mx('nu_line',Math.abs(g('nu_line')[i]-l[0]));mx('A_line',Math.abs(g('A_line')[i]-l[1]))});
 if(P.length>1){const[a,b]=P;if(a.f!==b.f){mx('bl',Math.abs(g('bl')-200/Math.abs(a.f-b.f)));mx('venv',Math.abs(g('venv')-200*(a.f*a.s-b.f*b.s)/(a.f-b.f)))}
  const n1=a.f*a.s,n2=b.f*b.s;if(Math.abs(n1-n2)>1e-9)mx('T_beat',Math.abs(g('T_beat')-1/Math.abs(n1-n2)));mx('vcar',Math.abs(g('vcar')-200*(n1+n2)/(a.f+b.f)))}
 // the panel's own Check and read-back hooks
 const chk=Sim.data.check,fails=[];let nc=0;for(const n in chk){const v=ds.vars[n];if(!v)continue;const arr=typeof v.data==='object';const len=arr?v.data.length:1;const step=Math.max(1,Math.floor(len/25));for(let i=0;i<len;i+=step){const r=chk[n](i),s=arr?v.data[i]:v.data;nc++;if(r&&!(Number.isNaN(s)&&Number.isNaN(r.value))&&!(Math.abs(r.value-s)<=1e-6+1e-9*Math.abs(s))&&!(r.value===undefined))fails.push([n,i,s,r.value])}}
 const D=Sim.data.drawn,drawn=[];for(const n in D){if(n.startsWith('py')){for(let i=0;i<(ds.vars[n].data.length);i+=Math.max(1,Math.floor(ds.vars[n].data.length/40))){const r=D[n](i);if(r.ok===false)drawn.push([n,i,r.drawn])}}else if(n==='y_line'){ds.vars.y_line.data.forEach((_,i)=>{const r=D[n](i);if(r.ok===false)drawn.push([n,i,r.drawn])})}}
 // independent read of the picture: ink of the sum curve at the height computed here
 const c=document.getElementById('plot'),x=c.getContext('2d'),dpr=c.width/c.clientWidth,R=Math.max(20,Math.ceil(sA/10)*10);let tried=0,hit=0;
 if(P.length)for(let j=3;j<M-3;j+=17){const X=800*j/M,sum=P.reduce((a,w)=>a+y(w,X),0),py=g('mid1')-sum/R*g('hSum')/2;const d=x.getImageData(Math.floor((44+j)*dpr)-1,Math.floor(py*dpr)-3,3,7).data;tried++;for(let k=0;k<d.length;k+=4)if(d[k+3]>200&&d[k]<80&&d[k+1]<70){hit++;break}}
 return{waves:N,cards:W.length,M,t:+t.toFixed(3),maxdiff:Object.fromEntries(Object.entries(bad).map(([k,v])=>[k,typeof v==='number'?+v.toExponential(2):v])),checks:nc,checkFails:fails.slice(0,4),drawnFails:drawn.slice(0,4),ink:hit+'/'+tried,rsum:document.getElementById('r-sum').textContent,rpeak:document.getElementById('r-peak').textContent,sA:g('sum_A'),pk:g('peak')}};
const frames=p=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
const set=(p,i,k,v)=>p.evaluate(([i,k,v])=>{const e=document.querySelectorAll('.wave')[i].querySelectorAll('input')[k];e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},[i,k,v]);
async function open(b,w,lang,errs){const p=await b.newPage({viewport:{width:w,height:1000}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));await p.goto('http://127.0.0.1:'+srv.address().port+'/'+(lang?lang+'/':'')+'simulations/wave-interference.html');await p.waitForTimeout(2500);return p}
(async()=>{await new Promise(r=>srv.listen(0,'127.0.0.1',r));const b=await chromium.launch();const what=process.argv[2];
if(what==='main'){for(const w of[1600,1100,390]){const errs=[],p=await open(b,w,'',errs);const show=async l=>{await frames(p);console.log(w,l,JSON.stringify(await p.evaluate(REF)))};
 await show('default running');await p.click('#play');await p.waitForTimeout(300);await show('paused');
 for(const n of['p-one','p-beats','p-square']){await p.click('#'+n);await p.waitForTimeout(200);await show(n)}
 console.log('square cards',await p.$$eval('.wave output',o=>o.map(e=>e.textContent).filter(t=>t.includes('px'))),'stored A',await p.evaluate(()=>Array.from(Sim.data.ds.get('A'))));
 await p.click('#add');await p.click('#add');await p.click('#add').catch(()=>{});await show('six');
 let seed=7;const rnd=n=>(seed=(seed*48271)%2147483647)%n;const worst={};let fails=[];
 for(let it=0;it<(w===1600?150:25);it++){const nw=await p.$$eval('.wave',e=>e.length);for(let i=0;i<nw;i++){await set(p,i,0,rnd(41));await set(p,i,1,(2+rnd(59))/20);await set(p,i,2,rnd(126)/20);await set(p,i,3,it%3?rnd(41)/20:[0,1,2][rnd(3)])}
  if(it%10==9){await p.click('#play');await p.waitForTimeout(150);await p.click('#play')}await frames(p);const r=await p.evaluate(REF);for(const[k,v]of Object.entries(r.maxdiff)){if(typeof v!=='number'){fails.push([it,k,v]);continue}worst[k]=Math.max(worst[k]||0,v)}if(r.checkFails.length||r.drawnFails.length)fails.push([it,r.checkFails,r.drawnFails]);const[h,t]=r.ink.split('/').map(Number);worst.ink_miss=Math.max(worst.ink_miss||0,t-h)}
 console.log(w,'random',JSON.stringify(worst),'fails',fails.length,JSON.stringify(fails.slice(0,4)));
 await p.click('#play');await p.waitForTimeout(1200);await p.click('#play');await p.waitForTimeout(300);await show('after run, paused');
 await p.screenshot({path:S+'/page-'+w+'.png'});
 while(await p.$('.wave__x'))await p.click('.wave__x');await frames(p);console.log(w,'no waves',JSON.stringify(await p.evaluate(()=>({N:Sim.data.ds.get('N'),peak:Sim.data.ds.get('peak'),live:Sim.live().sum}))));
 console.log(w,'errors',errs,'files fetched',[...srv.got])}}
if(what==='panel'){const errs=[],p=await open(b,1600,'',errs);await p.click('#p-beats');await p.click('#play');if(!await p.$('.dp-tab[aria-expanded=true]'))await p.click('.dp-tab');await p.waitForTimeout(1500);
 const rows=()=>p.$$eval('.dp-tbl tr',t=>t.map(r=>{const s=r.querySelector('th.c-sym'),v=r.querySelector('.c-val');return s&&v?[s.getAttribute('title'),v.textContent.trim()]:null}).filter(Boolean));
 for(const st of[[0,0,30],[1,1,2.2],[0,2,3.15],[1,3,0.35]]){await set(p,...st);await p.waitForTimeout(400);const c=await p.$('[data-catch]:not([hidden])');if(c)await c.click();await p.waitForTimeout(700);
  const r=await rows();const bad=await p.evaluate(rows=>{const out=[];for(const[n,txt]of rows){const v=Sim.data.ds.vars[n];if(!v||typeof v.data!=='number'||['dt','fps','frames','t'].includes(n))continue;const x=parseFloat(txt.replace(/−/g,'-').replace(/[\s,\u2009\u202f]/g,''));const d=(txt.split('.')[1]||'').match(/^\d*/)[0].length;if(!(Math.abs(x-v.data)<=0.6*10**-d)&&!(isNaN(x)&&isNaN(v.data)))out.push([n,txt,v.data])}return out},r);
  console.log('set',st,'rows',r.length,'mismatch',JSON.stringify(bad),'sample',JSON.stringify(r.filter(a=>/^(run|files|peak|sum_A|bl|T_beat|venv)$/.test(a[0]))))}
 await p.screenshot({path:S+'/panel.png'});console.log('about',await p.$eval('.dp-about__body',e=>e.textContent.slice(0,400)));console.log('run row src',await p.evaluate(()=>Sim.data.ds.vars.run.attrs?Sim.data.ds.vars.run.attrs.source:''));console.log('errors',errs)}
if(what==='damage'){for(const m of['flip','404']){mode=m;for(const lang of['','de','ar']){const errs=[],p=await open(b,1600,lang,errs);
 const state=async l=>console.log(m,lang||'en',l,JSON.stringify(await p.evaluate(()=>{const ink=id=>{const c=document.getElementById(id),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=4)if(d[i])n++;return n};const ds=Sim.data.ds;return{plotPx:ink('plot'),specPx:ink('spec'),msg:document.getElementById('cap-data').textContent,fail:(document.querySelector('.simdata-fail')||{}).textContent,rsum:document.getElementById('r-sum').textContent,rpeak:document.getElementById('r-peak').textContent,rn:document.getElementById('r-n').textContent,N:ds.get('N'),peak:ds.get('peak'),bl:ds.get('bl'),ysum:ds.get('y_sum')[0],t:ds.get('t'),dt:ds.get('dt'),liveSum:Sim.live().sum,liveR:Sim.live().R,liveA:Sim.live().A}})));
 await state('load');await p.click('#p-beats');await p.waitForTimeout(400);await state('after preset');await set(p,0,0,33);await p.waitForTimeout(600);await state('after slider');
 if(!lang){await p.screenshot({path:S+'/damage-'+m+'.png'});if(!await p.$('.dp-tab[aria-expanded=true]'))await p.click('.dp-tab');await p.waitForTimeout(1000);const t=await p.$$eval('.dp-tbl tr',t=>t.map(r=>{const s=r.querySelector('th.c-sym'),v=r.querySelector('.c-val');return s&&v?s.getAttribute('title')+'='+v.textContent.trim():null}).filter(x=>x&&/^(run|files|N|peak|sum_A|R|t|M)=/.test(x)));console.log(m,'panel',t);await p.screenshot({path:S+'/damage-panel-'+m+'.png'})}
 console.log(m,lang||'en','errors',[...new Set(errs)].slice(0,3))}}}
if(what==='slow'){mode='slow';const errs=[],p=await open(b,1600,'',errs);console.log('while loading (2.5 s)',await p.evaluate(()=>({msg:document.getElementById('cap-data').textContent,fail:!!document.querySelector('.simdata-fail'),rn:document.getElementById('r-n').textContent,rsum:document.getElementById('r-sum').textContent,rpeak:document.getElementById('r-peak').textContent})));await p.screenshot({path:S+'/slow.png'});await p.waitForTimeout(5000);console.log('after',await p.evaluate(()=>[document.getElementById('cap-data').textContent,document.getElementById('r-sum').textContent,Sim.data.ds.get('peak')]),errs)}
if(what==='walk'){mode='flip';const errs=[],p=await open(b,1600,'',errs);await p.click('#p-beats');await p.waitForTimeout(800);console.log(await p.evaluate(()=>[...document.querySelectorAll('#walk td, #walk [data-live], #walk .walk__now, #walk span')].map(e=>e.textContent).filter(t=>/undefined|NaN|no waves|0\.00 px/.test(t)).slice(0,12)))}
if(what==='compare'){for(const page of['zz-before','wave-interference']){let tot=0,bad=0,sumbad=0,sumtot=0;const errs=[],p=await b.newPage({viewport:{width:1100,height:1000}});await p.goto('http://127.0.0.1:'+srv.address().port+'/simulations/'+page+'.html');await p.waitForTimeout(2000);await p.click('#play');
 for(const n of['p-one','p-beats','p-square']){await p.click('#'+n);await p.waitForTimeout(100);await frames(p);const r=await p.evaluate(()=>{const ds=Sim.data.ds,D=Sim.data.drawn;let t=0,f=0;for(let i=0;i<ds.vars.py_comp.data.length;i++){t++;if(D.py_comp(i).ok===false)f++}return[t,f]});console.log(page,n,'component read-back says mismatch at',r[1],'of',r[0],'points')}await p.close()}}
await b.close();srv.close()})();
