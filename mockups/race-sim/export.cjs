const http=require('http'),fs=require('fs'),path=require('path');const {chromium}=require('playwright');const root=path.join(__dirname,'../..');
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.woff2':'font/woff2','.webp':'image/webp','.svg':'image/svg+xml'};
const s=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(d)})});
(async()=>{await new Promise(k=>s.listen(0,k));const b=await chromium.launch(),p=await(await b.newContext({serviceWorkers:'block',viewport:{width:1440,height:900}})).newPage();
await p.goto(`http://localhost:${s.address().port}/index.html`);await p.waitForFunction(()=>window.A&&A.state&&A.state.questions.length>1000);await p.waitForTimeout(1500);
const out=await p.evaluate(()=>{
 const res={},stat={};let packs={};
 const isAlt=r=>/^ALT\b/i.test(r[0]||'');
 const ser=q=>{
  const econ=q.subjectId==='econ',info=econ?A.aqa.plan([q])[0]:null;
  let html=q.subjectId==='cs'?A.eduqas.question(q,77):A.paperQ(q,77,info);const d=document.createElement('div');d.innerHTML=html;d.querySelectorAll('.ed-lines').forEach(x=>x.remove());
  if(q.diagram&&q.diagram.type!=='svg'&&q.subjectId==='cs')d.querySelectorAll('figure.dia').forEach(x=>x.classList.add('ed-dark'));
  const parts=(q.parts||[]);const groups=parts.length?parts.map(x=>({l:x.label,n:(x.scheme||[]).length,w:(x.scheme||[]).filter(r=>!isAlt(r)).reduce((a,r)=>a+A.qx.rowMarks(r),0)})):null;
  const fix=econ?A.aqa.schemeFix(info):null;
  const rows=A.qRows(q).map(r=>({c:String(r[0]||''),m:A.qx.rowMarks(r),l:r[2]||'',h:A.questionMath(fix?fix.text(r[1]):r[1],q.subjectId)}));
  return {id:q.id,t:q.topicId,m:A.qMarks(q),r:Math.round(A.qRating(q)),k:q.type,sub:q.subtopic||'',a:q.answer,f:info?info.first:0,h:d.innerHTML.replace(/\s*\n\s*/g,' '),g:groups,s:rows};
 };
 window.ser=ser;
 const subj=A.state.subjects.filter(s=>/^(maths|cs|econ)$/.test(s.id)).map(s=>({id:s.id,name:s.name,color:s.color,topics:s.topics.map(t=>({id:t.id,name:t.name,group:t.group||'Topics'}))}));
 for(const s of subj){res[s.id]=[];for(const t of s.topics){
  let pool=A.paperPool({subjectId:s.id,topicIds:[t.id]});pool.forEach(q=>{const k=(q.pack||q.id.split('-')[0]);packs[s.id+':'+k]=(packs[s.id+':'+k]||0)+1});
  pool=pool.filter(q=>q.pack!=='econ-mock');
  const byM={};const pick=[];const n=s.id==='econ'?12:8;const sorted=pool.slice().sort((a,b)=>A.qRating(a)-A.qRating(b));
  // spread over ratings and one of a family
  const fam=new Set();const step=Math.max(1,Math.floor(sorted.length/n));const order=[];for(let o=0;o<step;o++)for(let i=o;i<sorted.length;i+=step)order.push(sorted[i]);for(const q of order){if(pick.length>=n)break;const f=A.paperFamily?A.paperFamily(q):q.id;if(fam.has(f))continue;fam.add(f);pick.push(q)}
  t.n=pick.length;t.pool=pool.length;res[s.id].push(...pick.map(ser));}}
 const offers=[['econ',40],['maths',40],['cs',40]].map(([sid,m])=>{const e=A.v4.examFor(sid),id=A.v4.weakest(e,m)[0];const pl=A.paperPlan({subjectId:sid,topicIds:[id],sub:'',source:'',marks:m,grade:'next'});return{sid,topic:id,rank:pl.rank,marks:pl.marks,mins:pl.minutes,qs:pl.qs.map(q=>[q.id,q.pack,q.source]).slice(0,20),ser:pl.qs.map(ser)}});
 return{subj,res,offers,packs};
});
console.log(out.packs);for(const s of out.subj)console.log(s.id,s.name,out.res[s.id].length,(JSON.stringify(out.res[s.id]).length/1e6).toFixed(2)+'MB',s.topics.map(t=>t.name.slice(0,22)+':'+t.n+'/'+t.pool).join(' | '));
out.offers.forEach(o=>console.log(o.sid,o.topic,o.rank,o.marks,o.mins,JSON.stringify(o.qs)));
for(const o of out.offers){for(const q of o.ser)if(!out.res[o.sid].some(x=>x.id===q.id))out.res[o.sid].push(q);o.ids=o.ser.map(q=>q.id);delete o.ser;delete o.qs}
for(const k in out.res)fs.writeFileSync(''+__dirname+'/bank/'+k+'.json','['+out.res[k].map(x=>JSON.stringify(x)).join(',\n')+']');
fs.writeFileSync(''+__dirname+'/papers.js','// Written by export.cjs from the real app: subjects, topics and the three papers it would offer.\nwindow.DATA='+JSON.stringify({subjects:out.subj.map(s=>({...s,topics:s.topics.filter(t=>t.n)})),offers:out.offers},null,0)+';\n');await b.close();s.close()})()
