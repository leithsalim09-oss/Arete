const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');const root=__dirname;
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.woff2':'font/woff2','.ttf':'font/ttf','.webp':'image/webp','.svg':'image/svg+xml'};
const s=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})});
(async()=>{await new Promise(k=>s.listen(0,k));const b=await chromium.launch(),[w,h]=(process.argv[2]||'1440x900').split('x').map(Number),p=await(await b.newContext({viewport:{width:w,height:h}})).newPage();p.setDefaultTimeout(4000);
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()==='error'&&console.log('CON',m.text(),m.location().url));
const tag=w,sh=async n=>{await p.waitForTimeout(900);await p.screenshot({path:`/tmp/n-${tag}-${n}.jpg`,type:'jpeg',quality:80})};
await p.goto(`http://localhost:${s.address().port}/index.html`);
if(w<1000){await sh('1desk');await p.click('[data-at="3"]');await sh('2own')}
await p.click('[data-at="1"]');await p.evaluate(()=>RACE.jump('mark'));await p.keyboard.press('ArrowRight');await p.keyboard.press('ArrowRight');await sh('6mark');await p.click('.pt >> nth=0');
await p.evaluate(()=>RACE.jump('desk'));await p.click('[data-at="3"]');
const res=[];for(const [sid,m,g] of [['maths',100,'A*'],['cs',25,'B'],['econ',75,'A']]){await p.click(`[data-own=sid][data-v=${sid}]`);await p.click(`[data-own=marks][data-v="${m}"]`);await p.click(`[data-own=rank][data-v="${g}"]`);const t=p.locator('.tops [aria-pressed=false]');const n=Math.min(2,await t.count());for(let i=0;i<n;i++)await t.first().click();await p.click('[data-go=own]');await p.click('.over');await p.waitForTimeout(900);const c=await p.locator('.pace button').count();for(let i=1;i<c;i++){await p.locator('.pace button').nth(i).click();if(i<3)await p.waitForTimeout(100)}
res.push(sid+' asked '+m+' units '+c+' '+await p.locator('.scr').first().innerText().then(x=>x.slice(0,50).replace(/\n/g,' ')));
if(sid=='econ'){await p.waitForTimeout(900);await sh('econown')}
await p.click('[data-do=finish]');await p.click('[data-do=all]').catch(()=>{});res.push(await p.locator('#left').innerText());await p.click('.race [data-do=result]');await p.waitForTimeout(100);res.push(await p.locator('.rsay h1').innerText());await p.click('[data-do=desk]');await p.click('[data-at="3"]')}
console.log(res.join('\n'));
await p.click('[data-at="0"]');await p.evaluate(()=>RACE.jump('desk'));await p.click('[data-at="0"]');await p.evaluate(()=>RACE.jump('mark'));await sh('9econmark');await p.evaluate(()=>RACE.jump('result'));await sh('9result');
console.log('overflowX',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
await b.close();s.close()})().catch(e=>{console.log(e);process.exit(1)})
