// Drives the live Race sim from picking to the result, with a reload in the middle. node tools/checks/race-sim.cjs maths|econ|cs 1440x900
// Pictures go to /tmp/race-sim-*.png. Any ERR, 404 or FAIL line is a problem.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const root=path.join(__dirname,'../..');
const T={'.js':'text/javascript','.html':'text/html','.webp':'image/webp','.svg':'image/svg+xml','.css':'text/css','.json':'application/json','.woff2':'font/woff2','.ttf':'font/ttf'};
const s=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e)console.log('404',q.url);r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})});
const open_=async(o,fn)=>{await new Promise(k=>s.listen(0,k));const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']});const c=await b.newContext({viewport:o.size||{width:1440,height:900},serviceWorkers:'block'}),p=await c.newPage();p.setDefaultTimeout(20000);
p.on('pageerror',e=>console.log('ERR',e.message,(e.stack||'').split('\n')[1]));p.on('console',m=>m.type()=='error'&&!/ERR_|Failed to load/.test(m.text())&&console.log('CON',m.text().slice(0,300)));p.on('dialog',d=>{console.log('DIALOG',d.message());d.accept()});
try{await p.goto('http://localhost:'+s.address().port+'/index.html'+(o.hash||''));await p.waitForFunction(()=>window.A&&A.state&&A.state.questions.length>1000);await fn(p,b)}catch(e){console.log('FAIL',String(e.stack).slice(0,900))}await b.close();s.close()};
const [,,sid='maths',size='1440x900']=process.argv,[W,H]=size.split('x').map(Number);
open_({size:{width:W,height:H},hash:'#/papers'},async(p)=>{const shot=n=>p.screenshot({path:`/tmp/race-sim-${sid}-${W}-${n}.png`}),w=ms=>p.waitForTimeout(ms);
const fr=async()=>{for(let i=0;i<60;i++){const f=p.frames().find(f=>/sim\/index/.test(f.url()));if(f&&await f.evaluate(()=>!!window.RACE).catch(()=>0))return f;await w(200)}throw Error('no sim')};
let f=await fr();const stop=()=>f.evaluate(async()=>{for(let i=0;i<40&&!RACE.drive();i++)await new Promise(r=>setTimeout(r,200));const d=RACE.drive();if(d){d.stop=true}});await stop();
await f.waitForSelector('#facts .go');await shot('1before');
// own race in this subject
await f.evaluate(sid=>{document.querySelectorAll('[data-pick]')[document.querySelectorAll('[data-pick]').length-1].click()},sid);await w(300);
await f.click(`[data-own=sid][data-v=${sid}]`);await f.click('[data-own=marks][data-v="25"]');await shot('2build');await f.click('[data-do=use]');await f.waitForSelector('[data-do=quali]');await w(300);await shot('3own');
await f.click('[data-do=quali]');await f.waitForSelector('.bk .pad');await w(600);
const write=async(sel='.bk .pad')=>{const b=await (await f.$(sel)).boundingBox();for(let k=0;k<3;k++){await p.mouse.move(b.x+60+k*50,b.y+20);await p.mouse.down();await p.mouse.move(b.x+90+k*50,b.y+40,{steps:5});await p.mouse.up()}};
await write();await shot('4quali');
for(let s=0;s<3;s++){await f.click('.dock [data-do=finish]');await w(400);if(s==0)await shot('5qmark');
 await f.evaluate(()=>{document.querySelectorAll('.pt[data-tick]').forEach(b=>b.getAttribute('aria-pressed')=='true'||b.click());document.querySelectorAll('[data-step="1"],[data-part][data-by="1"]').forEach(b=>{for(let i=0;i<9;i++)b.click()})});await w(200);if(s==0)await shot('5qmarked');const t=await f.textContent('[data-do=settle]');console.log('settle',t);await f.click('[data-do=settle]');await w(500);if(/Race/.test(t))break;await write()}
await f.waitForFunction(()=>document.body.dataset.view=='grid');await f.waitForFunction(()=>document.body.dataset.view=='sit',null,{timeout:30000});console.log('hash',await p.evaluate(()=>location.hash+' '+JSON.stringify({...A.ui.paper,sim:Object.keys(A.ui.paper.sim)}).slice(0,300)));await w(500);await shot('6cover');
const n=await f.evaluate(()=>RACE.paper().units.length);await f.click('[data-do=next]');await w(900);if(await f.$('.bk [data-opt]'))await f.click('.bk [data-opt]');else await write();await shot('7page');
await f.click('[data-split="1"]');await w(500);await shot('8split');
for(let i=1;i<n;i++){await f.click('[data-do=next]');await w(750);if(await f.$('.bk .pad'))await write()}await w(900);
// reload in the middle
await p.reload();await p.waitForFunction(()=>window.A&&A.state&&A.state.questions.length>1000);f=await fr();await stop();await f.waitForFunction(()=>document.body.dataset.view=='sit',null,{timeout:20000});await w(700);console.log('after reload',await f.evaluate(()=>[RACE.paper().pg,Object.keys(RACE.paper().ink).filter(k=>RACE.paper().ink[k].length).length,JSON.stringify(RACE.paper().picks),RACE.paper().spent.map(Math.round)].join(' | ')));await shot('9reload');
// leave and come back
await f.click('[data-do=home]');await w(600);await shot('10run');await f.click('[data-do=carry]');await f.waitForFunction(()=>document.body.dataset.view=='sit');await w(400);
await f.click('.dock [data-do=finish]');await w(700);console.log('mark',await p.evaluate(()=>location.hash));
for(let i=0;i<n;i++){await f.evaluate(()=>{[...document.querySelectorAll('.pt[data-tick]')].slice(0,-1).forEach(b=>b.click());document.querySelectorAll('[data-part][data-by="1"]').forEach(b=>{for(let i=0;i<7;i++)b.click()});document.querySelectorAll('[data-step="1"]').forEach(b=>b.click())});await w(150);if(i==n-1)await shot('11mark');if(i==0)await shot('11mark0');await f.click('[data-do=mnext]');await w(300)}
await f.waitForFunction(()=>document.body.dataset.view=='result');await w(900);await shot('12result');console.log('result',await p.evaluate(()=>location.hash+' '+JSON.stringify(A.state.papers.at(-1)).slice(0,260)+' running '+!!A.paperInProgress()));
await f.click('[data-do=board]');await w(200);await shot('13board');await f.click('.board [data-do=board]');await f.click('.finish ~ .nextup [data-do=home]');await w(500);console.log('home',await p.evaluate(()=>location.hash));await f.click('[data-do=past]');await w(600);await shot('14past');console.log('past',await p.evaluate(()=>location.hash+!!document.querySelector('#simhost')));await p.evaluate(()=>{location.hash='#/'});await w(500);console.log('app home',await p.evaluate(()=>!!document.querySelector('#simhost')+' '+document.getElementById('app').inert));});
