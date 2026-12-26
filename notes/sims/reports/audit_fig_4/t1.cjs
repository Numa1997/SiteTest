const L=require('./audit.cjs');
(async()=>{const s=await L.serve(),base='http://127.0.0.1:'+s.address().port,b=await L.chromium.launch();
 for(const [w,dpr] of [[1600,1],[390,2]]){
 const p=await b.newPage({viewport:{width:w,height:900},deviceScaleFactor:dpr,reducedMotion:'reduce'}),err=[];
 p.on('pageerror',e=>err.push(e.message));p.on('console',m=>m.type()==='error'&&err.push(m.text()));
 await p.addInitScript(L.HOOK);await p.goto(base+L.PAGE);await p.evaluate(L.VERIFY);
 let seed=77123;const rnd=()=>(seed=(seed*48271)%2147483647)/2147483647,r=x=>Math.round(x*100)/100;
 const list=[[26,0.5,220,26]];
 for(let m=0;m<16;m++)list.push([m&1?40:5,m&2?2:0.1,m&4?400:100,m&8?40:10]);
 for(let e=110;e<=390;e+=10)list.push([40,1,r(e-0.1),25],[40,1,e,25]);
 list.push([33,1.35,399.9,13],[40,2,400,40]);
 for(let i=0;i<(w===1600?400:80);i++)list.push([5+Math.floor(rnd()*36),r(0.1+0.05*Math.floor(rnd()*39)),r(100+Math.floor(rnd()*3001)/10),10+Math.floor(rnd()*31)]);
 const worst={};let checks=0,fails=[],phases=[];
 for(let i=0;i<list.length;i++){
  if(i%3===2){await p.click('#play');await p.waitForTimeout(30+Math.floor(rnd()*120));await p.click('#play');}
  await L.set(p,list[i]);const o=await p.evaluate(()=>__verify());checks+=o.checks;phases.push(o.wt);
  for(const k in o.worst)worst[k]=Math.max(worst[k]||0,o.worst[k]);if(o.nbad)fails.push([list[i],o.nbad,o.bad]);}
 console.log(w,'positions',list.length,'panel checks',checks,'failing positions',fails.length,JSON.stringify(fails.slice(0,5)),'max phase',Math.max(...phases).toFixed(1),'errors',err);
 console.log(Object.entries(worst).map(([k,v])=>k+':'+v.toExponential(1)).join(' '));
 /* while playing: verify on live frames */
 await p.click('#play');let live=[];for(let i=0;i<25;i++){await p.waitForTimeout(80);const o=await p.evaluate(()=>__verify());if(o.nbad)live.push(o.bad);}console.log('live frames 25, failing',live.length,JSON.stringify(live.slice(0,3)));
 await p.close();}
 await b.close();s.close();})();
