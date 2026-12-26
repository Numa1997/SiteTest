const L=require('./audit.cjs');
(async()=>{const s=await L.serve(),base='http://127.0.0.1:'+s.address().port,b=await L.chromium.launch();
 const open=async(extra)=>{const p=await b.newPage({viewport:{width:1600,height:1000},reducedMotion:'reduce'}),err=[];p.on('pageerror',e=>err.push(e.message));p.on('console',m=>m.type()==='error'&&err.push(m.text()));await p.addInitScript(L.HOOK);await p.goto(base+L.PAGE);await p.waitForTimeout(1200);p.err=err;return p;};
 const state=p=>p.evaluate(()=>{const d=Sim.data.ds,c=document.getElementById('waves'),px=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let ink=0,h=0;for(let i=3;i<px.length;i+=4){if(px[i]){ink++;h=(h*31+px[i-1]+px[i-2]*7+px[i]+i)%1000000007;}}
  return{slider:document.getElementById('lambda').value,readouts:['r-v','r-t','r-k','r-al','cap-v'].map(i=>document.getElementById(i).textContent),ink,hash:h,notice:[...document.querySelectorAll('.simdata-fail')].map(e=>e.textContent),store:{lambda:d.get('lambda'),k:d.get('k'),xi5:d.get('xi')[5],N:d.get('N'),files:d.get('files')},arcs:window.__f.filter(c=>c[0]==='arc').length}});
 const move=async(p,id,v)=>{await p.evaluate(([id,v])=>{const e=document.getElementById(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));},[id,v]);await p.waitForTimeout(700);};
 const show=(t,o)=>console.log(t,JSON.stringify(o));
 /* refusals */
 for(const [name,m] of [['corrupt kx at load',{corrupt:'kx_220.bin'}],['corrupt common at load',{corrupt:'common.bin'}],['missing kx at load',{missing:'kx_220.bin'}],['truncated kx at load',{short:'kx_220.bin'}]]){
  L.setMode(m);const p=await open();show('\n['+name+']',await state(p));await p.close();}
 L.setMode({corrupt:'kx_300.bin'});let p=await open();show('\n[good, then damaged] good',await state(p));
 await move(p,'lambda',305);show('  moved to damaged file',await state(p));
 await move(p,'amp',40);await move(p,'count',40);show('  amp+count moved while refused',await state(p));
 L.requests.length=0;await p.evaluate(()=>{window.__churn=0;new MutationObserver(m=>m.forEach(r=>window.__churn+=r.addedNodes.length)).observe(document.querySelector('.sim__grid'),{childList:true})});
 await p.click('#play');await p.waitForTimeout(3000);show('  playing 3 s while refused: notices added',await p.evaluate(()=>window.__churn));show('  requests in those 3 s',L.requests.length);show('  after play',await state(p));
 await p.click('#play');await p.screenshot({path:L.T+'/refused.png'});
 await move(p,'lambda',220);show('  back to good λ',await state(p));show('  errors',p.err.slice(0,3));await p.close();
 /* slow file */
 L.setMode({delay:{'kx_300.bin':3000}});p=await open();await move(p,'lambda',305);show('\n[slow file, 0.7 s after moving]',await state(p));await move(p,'amp',5);show('  amp moved while loading',await state(p));await p.waitForTimeout(3000);show('  loaded',await state(p));await p.close();
 /* altered but correctly hashed data: the picture must follow the data */
 const alter=(f,body)=>{const h=body.readUInt32LE(4),hd=JSON.parse(body.slice(8,8+h));const out=Buffer.from(body);let off=8+h;for(const a of hd.arrays){const n=a.shape.reduce((x,y)=>x*y,1);
   const fac={sin_kx:0.5,k:1.1,cap:0.25,slope_deg:0.5,T:2,omega:3}[a.name];if(fac)for(let i=0;i<n;i++)out.writeDoubleLE(out.readDoubleLE(off+8*i)*fac,off+8*i);off+=8*n;}return out;};
 L.setMode({mutate:alter,gen:body=>{const g=JSON.parse(body);const e=g.generations.find(x=>x.sim==='transverse_longitudinal');for(const f of ['common.bin','kx_220.bin'])e.files[f].sha256=L.crypto.createHash('sha256').update(alter(f,L.fs.readFileSync(L.DATA+'/'+f))).digest('hex');return Buffer.from(JSON.stringify(g));}});
 p=await open();show('\n[altered tables: sin×0.5, k×1.1, cap×0.25, T×2, slope×0.5]',await p.evaluate(()=>{const d=Sim.data.ds,a=window.__f.filter(c=>c[0]==='arc');const s=(d.get('box_w')-44)/640;return{readouts:['r-t','r-k','r-al'].map(i=>document.getElementById(i).textContent),AL:d.get('AL'),slope:d.get('slope_deg'),xi1_over_A_sin:d.get('xi')[1]/(26*Math.sin(2*Math.PI/220*25.6)),drawn_bead1:(d.get('yT')-a[1][2])/s,xL1_minus_X:d.get('xL')[1]-25.6,crest:d.get('crest'),true_crest:55}}));await p.close();
 /* panel DOM against the store */
 L.setMode({});p=await open();if(await p.getAttribute('.dp-tab','aria-expanded')!=='true')await p.click('.dp-tab');await p.waitForTimeout(800);
 const pos=[[26,0.5,220,26],[40,2,100,40],[5,0.1,400,10],[33,1.35,163.7,17],[29,0.85,305.2,31]];let cmp=0,bad=[];
 for(const v of pos){await L.set(p,v);await p.waitForTimeout(900);
  const r=await p.evaluate(()=>[...document.querySelectorAll('.dp-tbl tr')].map(r=>({n:r.getAttribute('data-v'),sym:r.querySelector('.c-sym')?.textContent.trim(),val:r.querySelector('.c-val')?.textContent.trim()})).filter(x=>x.n&&x.val!==undefined).map(x=>{const d=Sim.data.ds.vars[x.n];return{...x,store:d&&!d.dims.length?d.data:null}}));
  for(const x of r){if(typeof x.store==='number'){const num=parseFloat(x.val.replace('−','-').replace(/\u2009|,/g,''));const dec=(x.val.split('.')[1]||'').match(/^\d*/)[0].length;cmp++;if(!/[eE×]/.test(x.val)&&!(Math.abs(num-x.store)<=0.5*10**-dec+1e-9))bad.push([v.join(),x.n,x.val,x.store]);}else if(typeof x.store==='string'&&x.store){cmp++;if(!x.val.includes(x.store.slice(0,12)))bad.push([x.n,x.val,x.store]);}}
  if(v===pos[0])await p.screenshot({path:L.T+'/panel.png'});}
 console.log('\n[panel table] scalar rows compared',cmp,'differing',bad.length,JSON.stringify(bad.slice(0,6)));
 await L.set(p,[26,0.5,220.3,26]);await p.waitForTimeout(500);
 for(const n of ['k','v','xi']){await p.evaluate(n=>{document.querySelector('.dp-tbl tr[data-v="'+n+'"] .dp-chk')?.click()},n);await p.waitForTimeout(500);
  console.log('check',n,(await p.evaluate(()=>document.querySelector('.dp-check__body')?.innerText||'')).replace(/\n+/g,' | ').slice(0,600));
  await p.evaluate(()=>document.querySelector('.dp-check__top .dp-back')?.click());}
 await p.close();await b.close();s.close();})();
