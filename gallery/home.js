(()=>{
const array=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const svg=(v,g)=>'<svg aria-hidden="true" viewBox="'+v+'" xmlns="http://www.w3.org/2000/svg">'+g+'</svg>'
const info=[
 ['maths','Mathematics','Edexcel','Pure Mathematics','I'],
 ['cs','Computer Science','Eduqas','Component Two','II'],
 ['econ','Economics','AQA','Micro & Macro','III']
]
const stamp=svg('0 0 40 40',array(12,i=>'<path d="M18 1h4l-1 14h-2z" fill="currentColor" transform="rotate('+i*30+' 20 20)"/>'))
function datebook(){
 const now=new Date()
 const month=now.toLocaleDateString('en-GB',{month:'long'}).toUpperCase()
 const weekday=now.toLocaleDateString('en-GB',{weekday:'long'}).toUpperCase()
 return `<svg class="datebook" viewBox="0 0 1983 793" preserveAspectRatio="xMidYMid meet">
  <image width="1983" height="793" href="gallery/datebook.webp"/>
  <g text-anchor="middle" fill="#211710">
   <text x="1310" y="285" font-size="78" letter-spacing="12" fill="#a22917">${month}</text>
   <text x="1305" y="526" font-size="320" font-weight="600" letter-spacing="-18">${now.getDate()}</text>
   <text x="1310" y="590" font-size="42" letter-spacing="10">${weekday}</text>
  </g>
 </svg>`
}
const covers=[
 '<div class="original-photo"></div>',
 '<div class="bound">'+info.map(([key,name,board,sub,vol],i)=>'<div class="volume v'+i+'"><span>'+vol+'</span><strong>'+name+'</strong><b>'+stamp+'</b></div>').join('')+'</div>',
 '<img class="flash-photo" src="gallery/flashcards.webp?v=aces" alt="" draggable="false">',
 datebook,
 '<img class="brain-photo" src="gallery/brain.webp?v=neural1" alt="" draggable="false">',
 '<img class="driverPhoto" src="gallery/driver-night.webp?v=2" alt="" draggable="false">',
 '<img class="bounty-photo" src="gallery/bounty.webp" alt="" draggable="false">'
]
window.drawCover=i=>'<div class="crop crop'+i+'" aria-hidden="true"><div class="still">'+(typeof covers[i]==='function'?covers[i]():covers[i])+'</div></div>'
const cv=document.createElement('canvas');cv.width=cv.height=168
const g=cv.getContext('2d'),grain=g.createImageData(168,168)
for(let i=0;i<grain.data.length;i+=4){let n=Math.random()*255;grain.data.set([n,n,n,255],i)}
g.putImageData(grain,0,0)
document.documentElement.style.setProperty('--grain','url('+cv.toDataURL()+')')
})();
(()=>{
const A=window.A,e=A.esc
let opened='',more=false,collapsed=localStorage.getItem('brief.fold')==='1'
const caret='<svg aria-hidden="true" width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="m3 6 5 5 5-5"/></svg>'
const flag='<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><g transform="skewX(-12) translate(4 0)"><path d="M0 3h1.7v19H0zM2 3h4v4H2zm8 0h4v4h-4zm-4 4h4v4H6zm8 0h4v4h-4zM2 11h4v4H2zm8 0h4v4h-4z"/><path d="M2 3h16v12H2z" fill="none" stroke="currentColor"/></g></svg>'
function standing(){
 if(!A.season.begun())return 'Championship'
 const people=A.season.standings(),pos=people.findIndex(x=>x.id==='you')
 return 'P'+(pos+1)+' · '+(people[pos]?.total||0)+' pts'
}
window.driverCaption=standing
function trend(arr){
 if(arr.length<2)return '<span></span>'
 const lo=Math.min(...arr),hi=Math.max(...arr),delta=Math.max(1,hi-lo)
 let points=arr.map((v,i)=>[2+i*76/(arr.length-1),hi===lo?12:20-(v-lo)/delta*16])
 return '<svg class="trendline" viewBox="0 0 80 24" aria-hidden="true"><polyline points="'+points.map(p=>p.join(',')).join(' ')+'" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/><circle cx="78" cy="'+points.at(-1)[1]+'" r="2.2" fill="currentColor"/></svg>'
}
function ratings(){

 const r=A.overall(),before=A.valueAgo('all',7),rank=A.rank(r)
 const diff=(val,old)=>{if(val==null||old==null)return '<span class="change">—</span>'
 let d=Math.round(val)-Math.round(old);return '<span class="change '+(d>0?'rising':d<0?'falling':'')+'">'+(d>0?'+':'')+d+'</span>'}
 const subjects=A.state.subjects.map(s=>{
 const vals=Array.from({length:8},(_,k)=>k===7?A.subjectRating(s):A.valueAgo(s.id,7-k)).filter(x=>x!=null)
 const val=A.subjectRating(s),old=A.valueAgo(s.id,7)
 return `<a href="#/topics?s=${s.id}" class="ratingrow" style="--sub:${s.color}" aria-label="${e(s.name)} topic ratings"><span>${e(s.name)}</span>${trend(vals)}<b>${val==null?'—':A.fmt(val)}</b>${diff(val,old)}</a>`
 }).join('')
 return `<section class="gradebox"><div class="briefhead"><h2>Ratings</h2><button class="miniinfo" data-action="stats" aria-expanded="${more}">Last 7 days ${caret}</button></div>
 <div class="scores"><div class="aggregate"><small>Overall</small><div><strong>${A.fmt(r)}</strong>${diff(r,before)}</div><span>${r==null?'Unrated':rank.name}</span></div><div class="bySubject">${subjects}</div></div>
 ${more?`<div class="expanded"><p>${r!=null && rank.next?A.fmt(rank.next.min-r)+' points to '+rank.next.name+'. ':''}${'Ratings are based on topics you’ve attempted. A dash means there’s no result yet.'}</p><div class="quickstats"><a href="#/papers">Papers this week <b>${A.state.papers.filter(p=>p.ts>=Date.now()-7*A.DAY).length}</b></a><a href="#/papers">Time <b>${A.focusText(A.studyMs(7))}</b></a><a href="#/drivers">Drivers <b>${standing()}</b></a></div></div>`:''}</section>`
}
function recommended(p,input){
 const mins=p.sessions.reduce((sum,x)=>sum+x.minutes,0)
 const count=p.sessions.length
 let rows=p.sessions.map((s,i)=>{
 const subject=A.subject(s.subjectId),id=e(s.topicId),name=e(s.name.replace(/^[0-9.]+ /,'')),open=opened===s.topicId
 const answer=A.state.qfeedback?.find(f=>f.day===A.dayKey()&&f.topicId===s.topicId)?.answer
 return `<div class="suggestion"><div class="entry">
 <button class="whybutton" data-action="why" data-topic="${id}" aria-expanded="${open}" aria-label="Why ${name}?">
 <span class="badge-sub" style="--sub:${subject.color}">${e(subject.name)}</span><strong>${name}</strong>${caret}</button>
 <span class="duration">${s.minutes} min</span><button class="startQ" data-act="qtStart" data-t="${id}" data-z="${s.size}" aria-label="Start ${name}">Start</button></div>
 ${open?`<div class="expanded"><p>${e(s.why)}</p><div class="response">Good suggestion? ${['yes','no'].map(v=>'<button data-act="qtSmart" data-t="'+id+'" data-a="'+v+'" aria-pressed="'+(answer===v)+'">'+(v==='yes'?'Yes':'No')+'</button>').join('')}</div></div>`:''}</div>`
 }).join('')
 return `<section class="qualiBox"><div class="briefhead"><h2>${flag}Today’s Qualifying</h2><span class="briefmeta">${count?count+' session'+(count>1?'s':'')+' · '+mins+' min':p.done?p.done+' complete':input.cardsDone?'No sessions':'Cards first'}</span></div><div class="qrows">${input.cardsDone?'':'<a href="#/cards" class="study-tip">Cards first · '+input.cardsDue+' ready to study ↗</a>'}${rows||'<span class="nothing">'+e(p.notes[0]||'No qualifying sessions suggested today.')+' <a href="#/test">Browse drills</a></span>'}</div>${p.lessons.length?'<a class="study-tip" href="#/papers">Worth revisiting · '+e(p.lessons[0].name)+' ↗</a>':''}</section>`
}
window.dailyBrief=()=>{
 const input=A.qtodayInput(),p=A.ui.qtoday=A.qplan.plan(input)
 return `<div class="daily" data-folded="${collapsed}">
 <button class="fold" data-action="fold" aria-expanded="${!collapsed}" aria-label="${collapsed?'Show':'Hide'} ratings and Qualifying">${caret}</button>
 ${collapsed?`<button class="summarybar" data-action="fold">${flag} Today’s Qualifying · ${p.sessions.length} suggested <span>Ratings</span></button>`:recommended(p,input)+ratings()}</div>`
}
document.addEventListener('click',ev=>{
 const b=ev.target.closest('.daily [data-action]');if(!b)return
 const a=b.dataset.action
 if(a==='fold'){collapsed=!collapsed;localStorage.setItem('brief.fold',collapsed?'1':'0')}
 if(a==='stats')more=!more
 if(a==='why')opened=opened===b.dataset.topic?'':b.dataset.topic
 const root=b.closest('.daily')
 root.outerHTML=window.dailyBrief()
 const k=Array.from(document.querySelectorAll('.daily [data-action]')).find(n=>n.dataset.action===a&&n.dataset.topic===b.dataset.topic)
 k?.focus({preventScroll:true})
})
})();
(()=>{
const A=window.A

const $=(s,r=document)=>r.querySelector(s),all=(s,r=document)=>[...r.querySelectorAll(s)],e=A.esc,reduce=matchMedia('(prefers-reduced-motion: reduce)'),html=document.documentElement
html.classList.add('atelier')
const arrow='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65"><path d="M5 19 19 5M5 5h14v14"/></svg>',loupe='<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg>'
const seal='<svg viewBox="0 0 40 40" width="37" height="37" aria-hidden="true">'+Array.from({length:12},(_,i)=>'<path d="M18 1h4l-1 14h-2z" fill="currentColor" transform="rotate('+i*30+' 20 20)"/>').join('')+'</svg>'
let clock={dur:25,seconds:1500,until:0}
try{const cached=JSON.parse(localStorage.getItem('areteFocus27'));if(cached&&[15,25,45,60].includes(cached.dur)&&Number.isFinite(cached.seconds)&&Number.isFinite(cached.until))clock=cached}catch{}
const now=()=>performance.timeOrigin+performance.now(),remain=()=>clock.until?Math.max(0,Math.ceil((clock.until-now())/1000)):clock.seconds
const save=()=>localStorage.setItem('areteFocus27',JSON.stringify(clock)),fmt=t=>String(Math.floor(t/60)).padStart(2,'0')+':'+String(t%60).padStart(2,'0')
function tick(){
 const t=remain()
 if(!t&&clock.until){clock.seconds=0;clock.until=0;save()}
 all('[data-face]').forEach(el=>el.textContent=fmt(t))
 let b=$('#startFocus');if(b)b.textContent=clock.until?'Pause':t===clock.dur*60?'Start focus':t?'Resume':'Start again'
 let state=$('#focusState');if(state)state.textContent=clock.until?'In focus':!t?'Session complete':t===clock.dur*60?'Ready':'Paused'
}
setInterval(()=>{if(!document.hidden && (clock.until || $('#startFocus')))tick()},1000)
function toggle(){if(clock.until){clock.seconds=remain();clock.until=0}else clock.until=now()+1000*(clock.seconds||clock.dur*60);save();tick()}
function reset(n){clock={dur:n,seconds:n*60,until:0};save();tick()}
const data=()=>{
 const paper=A.paperInProgress()
 const next=A.focusExams().find(x=>x.ctg)
 const days=next?A.daysBetweenKeys(A.dayKey(),next.date):null
 let c=A.fc.counts(''),due=c.new+c.learn+c.review
 return [
 [paper?'Continue paper':'Practice papers',paper?'In progress':'Build a timed paper',paper?'papers/'+(paper.phase==='mark'?'mark':'sit'):'papers',paper?(paper.phase==='mark'?'Return to your mark scheme.':'Pick up where you left off.'):'Choose topics, difficulty and time.'],
 ['Mocks',days==null?'Study by topic':days===0?'Today':days+' days to go','test','Practise by topic or sit a mock.'],
 ['Flashcards',due?due+' today':'Your decks','cards','Review a deck or write new cards.'],
 ['Calendar','Exam dates','calendar','See what’s coming up.'],
 ['Brain',(A.state.notes.length||'No')+(A.state.notes.length===1?' note':' notes'),'brain','Write and connect ideas.'],
 ['Drivers',window.driverCaption(),'drivers','View standings, teams and form.'],
 ['Bounty','Track your progress','bounty','See your gains by subject and topic.']
 ]}
const photo=window.drawCover
const person=()=> A.state.name && A.state.name!=='You'?A.state.name.trim():''
const initials=()=>person()?person().split(/\s+/).slice(0,2).map(n=>n[0]).join('').toUpperCase():'⚙'
function header(home){
return `<header class="mast"><a href="#/" class="mark" aria-label="Areté home">${seal} Areté</a>
${home?'':'<a href="#/" class="return">← &nbsp; Home</a>'}
<div class="utility">${home ? A.calculatorButton?.() || '' : ''}${A.sync?.dotHtml()||""}${clock.until?'<a href="#/focus" data-face>'+fmt(remain())+'</a>':''}${A.updateButton()}<button id="find" data-act="findPage" aria-label="Search destinations">${loupe}<span>Search</span><kbd>/</kbd></button><a href="#/settings" aria-label="Settings" class="owner" title="Settings">${e(initials())}</a></div></header>`
}
function tile(i,seq,tiles){
 const [title,caption,href,hint]=tiles[i]
 return `<a class="tile t${i}" data-idx="${i}" href="#/${href}" aria-label="${title}">
 ${photo(i)}
 <div class="shade"></div><div class="topline"><span class="folio">0${seq+1}</span></div>
 <div class="caption"><span class="smallcap">${caption}</span><h2>${title}</h2><div class="hint"><p>${hint}</p></div></div></a>`
}
function workspace(){
 const tiles=data(), hour=new Date().getHours()
 const greeting=hour<12?'Good morning':hour<18?'Good afternoon':'Good evening'
 let d=new Date().toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'})
 return `<main class="space"><div class="intro"><h1>${greeting}${person()?', <i>'+e(person().split(/\s+/)[0])+'.</i>':'.'}</h1><span class="today">${d}</span></div>
 ${window.dailyBrief()}<div class="shelves">${[0,1,2,4,3,6,5].map((i,j)=>tile(i,j,tiles)).join('')}</div>
 <nav class="more-tools" aria-label="More tools"><a href="cg100-new/index.html#free">FX-CG100 calculator</a>${[['Overview','overview'],['Focus timer','focus'],['Pit wall','pitwall'],['Question bank','questions'],['Lyceum','lyceum'],['Telos','telos'],['Settings','settings']].map(([s,url])=>'<a href="#/'+url+'">'+s+'</a>').join('')}<span>${A.streak()} day streak</span></nav>
 ${A.sync&&!A.sync.signedIn()?'<a class="sign-link" href="#/settings?sync=1">Sign in to sync across devices ↗</a>':''}
 </main>`
}
const links=()=>[['Calculator · FX-CG100','cg100'],...data().map(([title,,path])=>[title,path]),['Subject ratings','topics'],['Question bank','questions'],['Lyceum','lyceum'],['Exam countdown','countdown'],['Settings','settings'],['Overview','overview'],['Focus timer','focus'],['Pit wall','pitwall'],['Race Simulator','papers'],['Manage cards','cards/manage'],['Telos','telos'],['Home','']]
function palette(){
 const dialog=document.createElement('dialog');dialog.className='lookup'
 dialog.innerHTML='<div>'+loupe+'<input placeholder="Where do you want to go?" aria-label="Search pages and topics" autocomplete="off"><button>Esc</button></div><section></section>'
 document.body.append(dialog)
 const input=$('input',dialog),items=$('section',dialog)
 const search=()=>{
 const q=input.value.toLowerCase().trim()
 let choices=links().filter(([s])=>(s==='Brain'?'brain notes':s.toLowerCase()).includes(q))
 if(q.length>1){
  const matches=A.lessons.filter(l=>l.start&&(l.teacher+' '+l.title).toLowerCase().includes(q)&&A.topic(l.topic))
  matches.sort((a,b)=>Number(b.title.toLowerCase()===q)-Number(a.title.toLowerCase()===q))
  const lessonResult=l=>[l.title+' · '+l.teacher,'topics?s='+l.subject+'&lesson='+encodeURIComponent(l.title)]
  if(matches[0]?.title.toLowerCase()===q) choices.push(lessonResult(matches.shift()))
  for(const sub of A.state.subjects)for(const t of sub.topics)if(t.name.toLowerCase().includes(q)) choices.push([t.name,'book?topic='+encodeURIComponent(t.id)])
  choices.push(...matches.map(lessonResult))
 }
 items.innerHTML=choices.slice(0,25).map(([s,path])=>'<a href="'+(path==='cg100'?'cg100-new/index.html#free':'#/'+e(path))+'">'+e(s)+arrow+'</a>').join('')||'<p>No matching pages or topics.</p>'
 }
 input.oninput=search
 dialog.onkeydown=ev=>{let entries=all('a',items),pos=entries.indexOf(document.activeElement)
 if(ev.key==='Enter'&&ev.target===input){ev.preventDefault();entries[0]?.click()}
 if(ev.key==='ArrowDown'||ev.key==='ArrowUp'){ev.preventDefault();(entries[pos+(ev.key==='ArrowDown'?1:-1)]||input).focus()}}
 dialog.onclick=ev=>{if(ev.target===dialog||ev.target.closest('button,a'))dialog.close()}
 dialog.onclose=()=>dialog.remove()
 search();dialog.showModal();input.focus()
}
function motion(){

 const list=all('.tile')
 list.forEach((t,i)=>{
 t.style.setProperty('--seq',i)
 if(!reduce.matches){
 t.onpointermove=ev=>{
 if(ev.pointerType!=='mouse')return
 let b=t.getBoundingClientRect(),x=(ev.clientX-b.x)/b.width-.5,y=(ev.clientY-b.y)/b.height-.5
 t.style.setProperty('--x',x);t.style.setProperty('--y',y)
 }
 t.onpointerleave=()=>{t.style.setProperty('--x',0);t.style.setProperty('--y',0)}
 }
 })
}
A.routes.focus={render:()=>`<section class="froom">${photo(0)}<div><span id="focusState">Ready</span><h1 data-face>${fmt(remain())}</h1>
 <div class="presets">${[15,25,45,60].map(n=>'<button data-preset="'+n+'" aria-pressed="'+(clock.dur===n)+'">'+n+' min</button>').join('')}</div>
 <div class="actions"><button class="btn" id="startFocus">Start focus</button><button id="resetFocus" class="btn ghost">Reset</button></div></div></section>`}

 A.routes.overview=A.routes.home
 A.routes.home={render:workspace,mount(){motion();tick()}}
 A.routes.focus.mount=()=>{
  $('#startFocus').onclick=toggle;$('#resetFocus').onclick=()=>reset(clock.dur)
  all('[data-preset]').forEach(b=>b.onclick=()=>{reset(+b.dataset.preset);all('[data-preset]').forEach(o=>o.setAttribute('aria-pressed',o===b))})
  tick()
 }
 A.galleryHeader=header
 A.acts.findPage=palette
 window.addEventListener('hashchange',()=>document.querySelectorAll('dialog.entry-goals,dialog.lookup').forEach(d=>d.close()))
 document.addEventListener('keydown',ev=>{
  if(ev.defaultPrevented||ev.target.closest('input,textarea,select,[contenteditable],dialog,#vault')||$('dialog[open]'))return
  if(ev.key==='/'||((ev.ctrlKey||ev.metaKey)&&ev.key==='k')){ev.preventDefault();A.acts.findPage()}
 })
})()
