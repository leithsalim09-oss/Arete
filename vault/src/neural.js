import {icon,esc,norm} from './common'
import {renderer} from './neuro-render'
const themes=[
 ['Aurora','ac85ff 628bff 4ce5ff 3ef7ac 24e3cb ff81be ff9569 fdd084 79bad7 66ebff','78e7e4','0b1c30'],
 ['Ember','ff4350 ff7653 ff9c55 ffdb70 ff6641 ff4f91 ff9875 ffd7a3 f78150 ffe09b','ff9569','31130e'],
 ['Glacier','a7c9ff 649dff 84f2ff 3fadde 81bbff d0deff 958bff d2ffff 71b4ff bbf8ff','91d7ff','0a213f'],
 ['Bloom','fc7adf aa6aff 8073ff ffa6de e452af ff597b ff87bb b98aff c572ff ff87ca','ec99e9','271130'],
 ['Jade','8afabb 16deb3 96ff7a 54f6e9 48d39c c0fa85 09caad b3ffed 39bc93 69ffd3','68edb4','082921'],
 ['Mono','dddfff b7c8e8 f0f2ff c4d3eb fcfbff aaafc0 c1d8f9 f8f8ff 9faabf e1e7fa','ebebf7','1b1d26']
]
const clamp=(x,l,h)=>Math.max(l,Math.min(h,x)),fmt=n=>n.toLocaleString('en-GB')
const packed=hex=>[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255)
const key='arete.neural.v1'
const defaults={theme:0,labels:true,body:true,signal:true,rotate:true,speed:28,glow:65,custom:''}
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
const btn=(name,action,title)=>`<button class="nbutton" data-n="${action}" aria-label="${title}" title="${title}">${icon(name,17)}</button>`
export function neural(host,nodes,edges,subjects,open){
 const $=s=>host.querySelector(s),all=s=>[...host.querySelectorAll(s)]
 const state={...defaults,rotate:!reduced,signal:!reduced,labels:host.clientWidth>=740}
 try{Object.assign(state,JSON.parse(localStorage.getItem(key)))}catch{}
 const save=()=>{try{localStorage.setItem(key,JSON.stringify(state))}catch{}}
 let filter=-1,selected=null,pinned=null,hover=null,angle=-1.14,pitch=.075,zoom=1,zoomTo=1,body=Number(state.body),last=0,time=0,frame=0,dirty=true,reveal=reduced?1:0.68,wait=0
 const groups=subjects.map(([name],i)=>({name,i,list:nodes.filter(n=>n.g===i).sort((a,b)=>b.rank-a.rank)})).filter(s=>s.list.length)
 const ranking=nodes.slice().filter(n=>n.t!==0).sort((a,b)=>b.deg-a.deg)
 const switches=[['rotate','Auto-rotate'],['signal','Nerve pulses'],['labels','Subject labels'],['body','Nervous system']]
 const sliders=[['glow','Glow'],['speed','Rotation speed']]
 host.className='neural'
 host.innerHTML=`
 <canvas class="nsky"></canvas><canvas class="nscene"></canvas><canvas class="nlink" tabindex="0" aria-label="Rotating neural map. Drag to rotate, scroll to zoom and choose a point to open a note."></canvas>
 <div class="nlabels"></div>
 <div class="athover" hidden></div>
 <section class="noverview">
  <h1>Neural map</h1>
  <div class="nnums"><span>${fmt(nodes.length)}</span> notes <em>·</em> <span>${fmt(edges.length)}</span> links</div>
  <div class="atsearch">${icon('Search',16)}<input placeholder="Find a note" aria-label="Search all notes" autocomplete="off"><kbd>/</kbd><div class="athits" hidden></div></div>
  <div class="ngroup">
   <div class="neyebrow">Subjects<button class="nclear" hidden>Show all</button></div>
   <div class="nsubjects">${groups.map(({name,i,list})=>`<button data-sub="${i}"><i></i>${esc(name)}<small>${list.length}</small></button>`).join('')}</div>
   <div class="nranks"></div>
  </div>
 </section>
 <button class="nshow" title="Toggle subjects" aria-label="Toggle subjects">${icon('Layers')}</button>
 <button class="nlook" aria-expanded="false">${icon('SlidersHorizontal',16)}<span>Appearance</span></button>
 <section class="nsettings">
  <div class="nheader">${icon('SlidersHorizontal',16)}Appearance${btn('X','close','Hide appearance')}</div>
  <div class="nbody">
  <div class="neyebrow">Theme</div>
  <div class="npalettes">${themes.map(([name,colors,accent,background],i)=>{
   const c=colors.split(' ')
   return `<button data-theme="${i}" style="--gl:#${accent};--one:#${c[1]};--two:#${c[5]};--three:#${c[3]};--deep:#${background}"><span></span>${name}</button>`
  }).join('')}</div>
  <div class="ncolor">Nerve colour <span class="nswatches">${['','70f7ec','84afff','c187ff','ff8cab','ffba6e'].map(c=>`<button style="--paint:#${c}" data-paint="${c}" title="${c?'#'+c:'Match theme'}" aria-label="${c?'Nerve colour #'+c:'Match theme'}"></button>`).join('')}<label title="Custom nerve colour"><input type="color" aria-label="Custom nerve colour"></label></span></div>
  <div class="nsliders">${sliders.map(([id,name])=>`<label>${name}<output></output><input type="range" min="0" max="100" name="${id}"></label>`).join('')}</div>
  <div class="nswitches">${switches.map(([id,name])=>`<label>${name}<input type="checkbox" role="switch" name="${id}"></label>`).join('')}</div>
  <button class="nreset">${icon('RotateCcw',13)}Reset appearance</button>
  </div>
 </section>
 <div class="nhelp">${icon('Rotate3d',16)}<span>Drag to rotate</span><em>·</em>Scroll to zoom</div>
 <div class="ndock">
  <button data-n="reframe" aria-pressed="true" title="Reset neural view">${icon('Brain',17)}Neural</button>
  <a href="#/brain/graph?view=circle">${icon('Orbit',17)}Circle</a>
  <a href="#/brain/graph?view=formula"><svg width="23" height="16" viewBox="0 0 29 18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"><circle cx="7" cy="12" r="3.5"/><circle cx="22" cy="12" r="3"/><path d="M3 12H1V5l3 .5 1 2 6-4h3l1 3h3l2 2 6 2 .5 2H28v1H25m-6 0h-8M1 5h6"/></svg>F1</a>
  <a href="#/brain/graph" title="Compare Circle and F1" aria-label="Compare Circle and F1">${icon('Columns2',17)}</a>
 </div>
 <div class="nzoom">${btn('Minus','less','Zoom out')}${btn('Plus','more','Zoom in')}${btn('Scan','reframe','Reset camera')}${btn('Maximize2','full','Focus mode')}</div>
 <a class="nexit" href="#/brain">${icon('Layers',14)}My notes${icon('ArrowUpRight',13)}</a>
 <div class="nfocus"><span>Neural map</span>${btn('Minimize2','full','Leave focus mode')}</div>`
 const input=$('.atsearch input'),hits=$('.athits'),tooltip=$('.athover'),labels=$('.nlabels'),sky=$('.nsky'),canvas=$('.nscene'),overlay=$('.nlink'),ctx=overlay.getContext('2d')
 const engine=renderer(canvas,nodes)
 const v={rot:[0,0,1,0],rgb:[],w:0,h:0}
 let colors=[],tiny=false
 function palette(){
   const [,list,accent,tint]=themes[state.theme]
   colors=list.split(' ').map(c=>'#'+c)
   if(state.custom){colors[8]=colors[9]='#'+state.custom}
   v.rgb=colors.flatMap(packed)
   host.style.setProperty('--pulse','#'+accent);host.style.setProperty('--tint','#'+tint)
   for(let b of all('[data-theme]'))b.setAttribute('aria-pressed',+b.dataset.theme===state.theme)
   for(let b of all('[data-paint]'))b.setAttribute('aria-pressed',b.dataset.paint===state.custom)
   $('.nswatches input').value=colors[8]
   for(const node of nodes)node.c=colors[node.g%8]
   for(const b of all('[data-sub]'))b.style.setProperty('--ac',colors[b.dataset.sub%8])
   dirty=true
 }
 function sync(){
  for(const el of all('.nsettings input[name]')){
    if(el.type==='checkbox')el.checked=state[el.name]
    else{
     el.value=state[el.name];el.style.setProperty('--value',el.value+'%');el.previousElementSibling.textContent=el.value+'%'
    }
  }
  palette();save()
 }
 function showRanks(){
  const list=filter===-1?ranking:groups.find(g=>g.i===filter).list
  $('.nranks').innerHTML=`<div class="neyebrow">Most connected</div>`+list.slice(0,3).map(n=>`<button data-open="${n.i}" title="${esc(n.title)} · ${n.deg} links">${icon('FileText',14)}<span>${esc(n.title)}</span><small>${n.deg}</small></button>`).join('')
 }
 const anchors=[[38,-37,42],[29,-51,-10],[38,-28,-56],[35,10,-69],[58,27,3],[27,2,65],[18,48,-50],[0,135,-25]]
 for(const g of groups.slice(0,8)){
   const b=document.createElement('button')
   b.dataset.sub=g.i;b.title=g.name;b.innerHTML='<i></i><span>'+esc(g.name)+'</span><small>'+esc(g.name.split(' ')[0])+'</small>';labels.appendChild(b)
   g.button=b
 }
 function select(i){
  filter=filter===i?-1:i;dirty=true;clearNote()
  for(const el of all('[data-sub]')){
    el.setAttribute('aria-pressed',+el.dataset.sub===filter)
    el.classList.toggle('nmuted',filter!==-1&&filter!==+el.dataset.sub)
  }
  $('.nclear').hidden=filter===-1
  showRanks()
 }
 function resize(){
   const w=host.clientWidth,h=host.clientHeight
   if(!w||!h)return
   tiny=w<820;for(const g of groups)g.ww=0
   const dpr=Math.min(2,Math.max(1.25,devicePixelRatio),Math.max(1,2000/w))
   Object.assign(v,{w,h,dpr})
   for(const c of [overlay,canvas]){c.width=Math.round(w*dpr);c.height=Math.round(h*dpr)}
   ctx.setTransform(dpr,0,0,dpr,0,0)
   sky.width=w;sky.height=h
   const c=sky.getContext('2d')
   let seed=12347
   const r=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296)
   for(let i=0;i<w*h*.0013;i++){
     c.fillStyle=i%4?'#cfe9ff':'#76bcff';c.globalAlpha=.08+r()**4*.5
     c.beginPath();c.arc(w*r(),h*r(),.32+r()*.69,0,6.29);c.fill()
   }
   dirty=true
 }
 let drawer=host.clientWidth>=1000
 function panel(val){drawer=val;$('.nsettings').hidden=!val;$('.nlook').hidden=val;$('.nlook').setAttribute('aria-expanded',val);if(val)host.classList.remove('nsubjectsOpen');dirty=true}
 function project(p,target){
   const [x,y,z]=p,[c,s,C,S]=v.rot,d=z*c-x*s,depth=(y-80)*S+d*C,ss=v.scale*840/(840-depth)
   target.x=v.x+ss*(x*c+z*s);target.y=v.y+ss*((y-80)*C-d*S+80);target.d=depth
   return target
 }
 function ring(x,y,r,color,fill=false){
   ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2)
   if(fill){ctx.fillStyle=color;ctx.fill()}else{ctx.strokeStyle=color;ctx.stroke()}
 }
 function annotate(){
  ctx.clearRect(0,0,v.w,v.h)
  const hot=hover||pinned,clean=host.classList.contains('nquiet')
  labels.hidden=!state.labels||zoom>1.6||v.h<440||v.w<1000&&drawer||!!hot||clean
  if(!labels.hidden){
    const start=v.w<740?8:v.w<1000?18:Math.max(256,v.w*.027+230),end=drawer?v.w-Math.max(299,v.w*.027+270):v.w-(v.w<740?8:20)
    const L=[],R=[]
    for(const g of groups.slice(0,8)){
      const i=g.i,pt=anchors[i]||anchors[i%7],n=project([i===7?0:pt[0]*(v.rot[1]>0?-1:1),...pt.slice(1)],{})
      const right=[1,2,3,6].includes(i)===(v.rot[1]<0)
      g.button.hidden=i===7&&body<.6
      if(g.button.hidden)continue
      ;(right?R:L).push({g,n})
    }
    for(const list of [L,R]){
      const side=list===R?1:-1
      let prev=v.w<1000?95:38
      list.sort((a,b)=>a.n.y-b.n.y)
      for(const {g,n} of list){
        const el=g.button,ww=g.ww||(g.ww=el.offsetWidth),x=v.x+side*v.scale*(g.i===7?65:101)
        const l=clamp(side>0?x:x-ww,start,end-ww),top=Math.max(prev,n.y-12)
        prev=top+(v.w<740?31:40)
        el.style.transform=`translate(${Math.round(l)}px,${Math.round(top-13)}px)`
        const u=side>0?l:l+ww,c=colors[g.i%8]
        ctx.globalAlpha=filter<0||filter===g.i?.55:.15;ctx.lineWidth=.8;ctx.strokeStyle=c
        ctx.beginPath();ctx.moveTo(u,top);ctx.lineTo(u-side*12,top);ctx.lineTo(n.x,n.y);ctx.stroke()
        ctx.globalAlpha*=1.5;ring(n.x,n.y,3.5,c);ring(n.x,n.y,1.5,'#fff',true)
      }
    }
    ctx.globalAlpha=1
  }
  if(!hot)return
  ctx.lineWidth=1
  for(const node of hot.adj){
    if(node.g===7&&!body)continue
    ctx.strokeStyle=hot.c+'8a';ctx.beginPath();ctx.moveTo(hot.x,hot.y);ctx.quadraticCurveTo((node.x+hot.x)/2,(node.y+hot.y)/2-17,node.x,node.y);ctx.stroke()
    ring(node.x,node.y,2.4,node.c,true)
  }
  ring(hot.x,hot.y,8,'#fff');ring(hot.x,hot.y,4,hot.c,true)
  if(selected!==hot){
    tooltip.innerHTML=`<span style="color:${hot.c}">${esc(hot.n.folder)}</span><b>${esc(hot.title)}</b><small>${hot.deg} links · Click to open</small>`
    tooltip.hidden=false;selected=hot
  }
  tooltip.style.left=clamp(hot.x-tooltip.offsetWidth/2,8,v.w-tooltip.offsetWidth-8)+'px'
  tooltip.style.top=(hot.y>tooltip.offsetHeight+29?hot.y-tooltip.offsetHeight-18:hot.y+18)+'px'
 }


 let drag=null,pinch=0,pointers=new Map()
 function draw(now){
  if(!overlay.isConnected)return
  frame=requestAnimationFrame(draw)
  const dt=Math.min(.16,(now-last)*.001)
  if(!dirty&&dt<.022)return
  last=now
  const rot=state.rotate&&!drag&&!pinch&&!pinned&&!hover&&now>wait&&state.speed
  if(!rot&&!state.signal&&!dirty&&body===+state.body&&zoom===zoomTo&&reveal===1)return
  dirty=false
  if(rot)angle+=dt*state.speed*.0033
  time+=dt
  const smooth=(a,b)=>Math.abs(b-a)<.001||reduced?b:a+(b-a)*(1-Math.exp(-dt*8))
  body=smooth(body,+state.body);zoom=smooth(zoom,zoomTo)
  reveal=Math.min(1,reveal+dt*.61)
  const quiet=host.classList.contains('nquiet')
  const pad=tiny&&!quiet?75:15,h=v.h-pad-(quiet?18:tiny?75:34)
  const free=v.w-(v.w>=1000&&!quiet?drawer?522:268:0)
  v.scale=Math.max(.3,Math.min(h/(166+159*body),free/(195+body*(tiny?28:76))))*zoom
  v.x=v.w*.5+(v.w>=1000&&!quiet?(drawer?-13:70):0)
  v.y=pad+h*(.5-.176*body)-v.scale*(5+body*21)
  v.rot=[Math.cos(angle),Math.sin(angle),Math.cos(pitch),Math.sin(pitch)]
  Object.assign(v,{time,signal:+state.signal,filterId:filter,body,brightness:state.glow/65,reveal})
  for(const node of nodes)project(node.pos,node)
  engine.draw(v);annotate()
 }
 function clearNote(){
   hover=pinned=selected=null;tooltip.hidden=true;dirty=true
   overlay.style.cursor='grab'
 }
 function reframe(){
   clearNote();pitch=.075;angle=-1.14;zoomTo=1;wait=performance.now()+600
   select(-1);input.value='';hits.hidden=true
 }
 function zoomBy(k){zoomTo=clamp(zoomTo*k,.54,3.9);clearNote()}
 function pick(x,y){
   let best=tiny?15:7,hit=null
   for(const n of nodes){
    if(filter!==-1&&filter!==n.g||n.g===7&&body<.4)continue
    const dist=Math.hypot(x-n.x,y-n.y)-n.d*.023
    if(dist<best){best=dist;hit=n}
   }
   return hit
 }
 overlay.onpointerdown=e=>{
   if(e.button!==0)return
   overlay.setPointerCapture(e.pointerId)
   if(v.w<1000)panel(false)
   host.classList.remove('nsubjectsOpen');hits.hidden=true
   const x=e.offsetX,y=e.offsetY
   pointers.set(e.pointerId,[x,y])
   if(pointers.size===2){
    const [[a,b],[c,d]]=[...pointers.values()];pinch=Math.max(1,Math.hypot(a-c,b-d));drag=null;return
   }
   drag={x,y,p:pick(x,y),moved:false}
 }
 overlay.onpointermove=e=>{
   const x=e.offsetX,y=e.offsetY
   if(pointers.has(e.pointerId))pointers.set(e.pointerId,[x,y])
   if(pinch&&pointers.size===2){
    const [[a,b],[c,d]]=[...pointers.values()],d2=Math.max(1,Math.hypot(a-c,b-d))
    zoomBy(d2/pinch);pinch=d2;return
   }
   if(drag){
    const dx=x-drag.x,dy=y-drag.y
    if(!drag.moved&&Math.hypot(dx,dy)<4)return
    angle+=dx*.008;pitch=clamp(pitch-dy*.006,-1.05,1.05)
    drag={x,y,moved:true};clearNote();overlay.style.cursor='grabbing'
   }else if(e.pointerType==='mouse'){
    hover=pick(x,y);dirty=true
    if(!hover&&!pinned)clearNote()
    overlay.style.cursor=hover?'pointer':'grab'
   }
 }
 overlay.onpointerleave=()=>{if(!drag&&!pinned)clearNote()}
 overlay.onpointerup=e=>{
   pointers.delete(e.pointerId);pinch=0
   const chosen=drag?.p
   if(drag?.moved)wait=performance.now()+2200
   drag=null;clearNote()
   if(chosen)open(chosen.n.id)
 }
 overlay.onpointercancel=e=>{pointers.delete(e.pointerId);pinch=0;drag=null;clearNote()}
 overlay.onwheel=e=>{e.preventDefault();zoomBy(Math.exp(-clamp(e.deltaY,-200,200)*.0019))}
 let results=[],ix=0
 function search(){
   const q=norm(input.value)
   results=nodes.filter(n=>norm(n.title).includes(q)).sort((a,b)=>Number(norm(b.title).startsWith(q))-Number(norm(a.title).startsWith(q))||b.rank-a.rank).slice(0,7)
   hits.hidden=!q;ix=0
   hits.innerHTML=results.map((n,i)=>`<button class="${!i?'chosen':''}" data-open="${n.i}" style="--ac:${n.c}"><i></i>${esc(n.title)}</button>`).join('')||'<small>No notes found</small>'
 }
 input.oninput=search
 input.onfocus=()=>{host.classList.remove('nsubjectsOpen');if(v.w<740)panel(false);search()}
 input.onkeydown=e=>{
   if(e.key==='Escape'){input.value='';input.blur();hits.hidden=true}
   if(e.key==='Enter'&&results[ix])open(results[ix].n.id)
   if(['ArrowDown','ArrowUp'].includes(e.key)&&results.length){
    e.preventDefault();ix=(ix+(e.key==='ArrowDown'?1:-1)+results.length)%results.length
    ;[...hits.children].forEach((el,i)=>el.classList.toggle('chosen',ix===i))
   }
 }
 overlay.onkeydown=e=>{
   if(e.key==='+'||e.key==='=')zoomBy(1.25)
   if(e.key==='-')zoomBy(.8)
   if(e.key==='Escape')reframe()
   if(e.key==='ArrowLeft'||e.key==='ArrowRight'){angle+=e.key==='ArrowLeft'?-.18:.18;wait=performance.now()+1800;dirty=true}
 }
 $('.nsettings').oninput=e=>{
  const el=e.target
  if(el.type==='color')state.custom=el.value.slice(1)
  else state[el.name]=el.type==='checkbox'?el.checked:+el.value
  if(el.name==='body'&&!state.body&&filter===7)select(-1)
  if(el.name==='rotate')wait=0
  if(el.name==='speed'&&state.speed>0){state.rotate=true;wait=0}
  sync()
 }
 host.onclick=e=>{
  const b=e.target.closest('button')
  if(!b)return
  const {sub,theme,paint,n}=b.dataset
  if(b.hasAttribute('data-open'))return open(nodes[+b.dataset.open].n.id)
  if(sub!==undefined){
    if(+sub===7&&!state.body){state.body=true;sync()}
    select(+sub);host.classList.remove('nsubjectsOpen')
  }
  if(theme!==undefined){state.theme=+theme;state.custom='';sync()}
  if(paint!==undefined){state.custom=paint;sync()}
  if(b.matches('.nclear'))select(-1)
  if(b.matches('.nreset')){Object.assign(state,defaults,{rotate:!reduced,signal:!reduced,labels:v.w>=740});sync();reframe()}
  if(b.matches('.nlook'))panel(true)
  if(b.matches('.nshow')){panel(false);host.classList.toggle('nsubjectsOpen')}
  if(n==='close')panel(false)
  if(n==='more'||n==='less')zoomBy(n==='more'?1.25:.8)
  if(n==='reframe')reframe()
  if(n==='full'){host.classList.toggle('nquiet');clearNote();dirty=true}
  hits.hidden=true
 }
 const escape=e=>{
  if(e.key==='Escape'){
   host.classList.remove('nquiet','nsubjectsOpen')
   if(v.w<1000)panel(false)
   dirty=true
  }
 }
 window.addEventListener('keydown',escape)
 panel(drawer);sync();showRanks();resize()
 const observer=new ResizeObserver(()=>{if(v.w>=1000&&host.clientWidth<1000)panel(false);resize()})
 observer.observe(host)
 frame=requestAnimationFrame(draw)
 return ()=>{observer.disconnect();cancelAnimationFrame(frame);engine.free();window.removeEventListener('keydown',escape)}
}
