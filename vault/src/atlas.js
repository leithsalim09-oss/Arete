import {neural} from './neural'
import {carView} from './formula.js'
import {icon,btn,esc,norm,notes,linksOf,short} from './common'
import {groups} from './atlas-data'

const types=[['Subjects','#ffe7ab'],['Topics','#b6a0ff'],['Concepts','#64d7d4'],['Practice','#779fff'],['Daily notes','#ff8787']]
const kinds={subject:0,hub:1,topic:2,method:2,question:3,daily:4}
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),fmt=n=>n.toLocaleString('en-GB')
let saved=null
export function constellation(host,focus,open,visual){
 const all=notes(),names=new Map(),extra=[...new Set(all.map(n=>n.folder||'Unsorted'))].filter(f=>!groups.some(g=>g[0]===f))
 const subjects=groups.concat(extra.map((f,i)=>[f,['#d1cedf','#98c2ce','#edcd9f'][i%3],0,0]))
 const nodes=all.map((n,i)=>{
  const g=subjects.findIndex(s=>s[0]===(n.folder||'Unsorted'))
  const a=i*2.39996,dist=380*Math.sqrt((i+.5)/all.length)
  const circular=[dist*Math.cos(a),dist*Math.sin(a)]
  const u=subjects[g][2]*420+circular[0]*.45,v=subjects[g][3]*270+circular[1]*.45
  const node={n,i,circular,title:n.title,g,t:kinds[n.kind]??2,u,v,adj:new Set(),jitter:(Math.sin(i*421)+1)/2}
  names.set(norm(n.title),node)
  return node
 })
 const edges=[]
 for(const a of nodes)for(const name of linksOf(a.n)){
   const b=names.get(norm(name))
   if(!b||b===a||a.adj.has(b))continue
   a.adj.add(b);b.adj.add(a);edges.push({a,b})
 }
 for(const p of nodes){
   if(!p.n.kind&&p.adj.size){
    const a=[...p.adj][0];p.u=a.u+Math.cos(2.4*p.i)*40;p.v=a.v+Math.sin(2.4*p.i)*40
   }
   if(!p.n.kind) p.t=p.n.folder==='Daily'?4:p.adj.size>=8?0:p.adj.size>=3?1:2
   p.deg=p.adj.size;p.rank=(p.t===0?200:p.t===1?45:p.t===4?-20:0)+p.deg+p.jitter
   p.base=p.t===0?8.7:Math.min(7.3,.91+Math.sqrt(p.deg)*.92+p.jitter*.6+(p.t===1?1:0))
 }
 if(visual==='neural')return neural(host,nodes,edges,subjects,open)
 const onlyCar=visual==='formula'
 const sorted=nodes.slice().sort((a,b)=>b.rank-a.rank)
 const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
 host.innerHTML=`<canvas aria-label="Interactive graph of ${fmt(nodes.length)} notes" tabindex="0"></canvas>
 <canvas class="atcar" aria-label="F1 silhouette of the same notes" tabindex="0"></canvas>
 <div class="attools">
 <div class="atsearch">${icon('Search',16)}<input placeholder="Find a note" aria-label="Find in graph" autocomplete="off"><kbd>/</kbd><div class="athits" hidden></div></div>
 <div class="attoolsR"><a class="toneural" title="Neural view" href="#/brain/graph?view=neural">${icon('Brain',16)}<span>Neural</span></a><button class="atreplay" title="Replay the graph building up" aria-label="Replay graph" aria-pressed="false">${icon('Play',15)}<span>Replay</span></button><button class="atcolour" title="Change colours">${icon('Layers',15)} <span>Subject</span>${icon('ChevronDown',13)}</button>
 <div class="atmenu" hidden></div>
 <button class="atset" aria-label="Graph settings">${icon('Settings2')}</button></div>
 </div>
 <div class="atconfig" hidden><b>Display</b>
 <label>Show F1 car<input type="checkbox" name="pair"></label>
 <label>Circular layout<input type="checkbox" name="round"></label>
 <label>Labels<input type="range" name="labels" min="0" max="3" step=".1"></label>
 <label>Node size<input type="range" name="size" min="0.5" max="2.3" step=".05"></label>
 <label>Links<input type="range" name="lines" min="0" max="2.5" step=".05"></label>
 <label>Shapes<input type="checkbox" name="shapes"></label><label>Glow<input type="checkbox" name="glow"></label>
 <button class="atreset">Reset display</button></div>
 <div class="atprogress" hidden><i></i></div><div class="athover" hidden></div><div class="atlegend"></div>
 <div class="atzoom">${btn('ZoomIn','plus','Zoom in')}${btn('ZoomOut','minus','Zoom out')}${btn('Scan','fit','Fit all notes')}</div>`
 const $=s=>host.querySelector(s),cv=$('canvas'),ctx=cv.getContext('2d'),input=$('.atsearch input'),tip=$('.athover'),hits=$('.athits'),config=$('.atconfig'),menu=$('.atmenu'),legend=$('.atlegend')
 if(visual) {
   const back=document.createElement('a');back.href='#/brain/graph';back.className='toneural bothgraphs';back.title='Compare circle and F1';back.innerHTML=icon('Columns2',16)+'<span>Compare</span>'
   $('.toneural').after(back)
 }
 const vehicle=$('.atcar'),car=carView(vehicle,nodes,edges)
 const defaults={pair:visual!=="circle",round:true,labels:1,size:1,lines:1,shapes:true,glow:true}
 let settings={...defaults,...saved?.settings},scheme=saved?.scheme||0,filter=saved?.filter??-1
 if(visual==='circle'||onlyCar){settings.pair=onlyCar;settings.round=true;config.querySelector('[name=pair]').parentNode.hidden=true}
 if(onlyCar)config.querySelector('[name=round]').parentNode.hidden=true
 let carHover=false,fullWidth=0,fitted=1,width,height,dpr,small,portrait,z=1,x=0,y=0,drag,hover,anim=0,pointers=new Map(),pinch,visible=[],links=[],labelNodes=[],query='',results=[],selected=0,pinned,paintID=0
 const palette=()=>scheme===1?types:subjects
 const modes=['Subject','Note type','Monochrome']
 let progress=null,replayFrame=null
 const buildOrder=nodes.map(p=>p).sort((a,b)=>(a.n.created||0)-(b.n.created||0)||a.i-b.i)
 const replay=$('.atreplay'),progressEl=$('.atprogress')
 function stopReplay(){
   if(progress===null)return
   cancelAnimationFrame(replayFrame);progress=null
   progressEl.hidden=true;replay.innerHTML=icon('Play',15)+'<span>Replay</span>';replay.title='Replay the graph building up'
   replay.setAttribute('aria-pressed','false');replay.setAttribute('aria-label','Replay graph')
   for(const p of visible)p.appears=1
   schedule()
 }
 replay.onclick=()=>{
   if(progress!==null)return stopReplay()
   dismiss();input.value='';requery('');hover=null;tip.hidden=true
   if(settings.pair)car.reset()
  fit(250)
   replay.setAttribute('aria-pressed','true');replay.setAttribute('aria-label','Stop replay');replay.title='Stop replay'
   replay.innerHTML=icon('Square',14)+'<span>Stop</span>'
   progressEl.hidden=false
   const pool=new Set(visible),order=buildOrder.filter(n=>pool.has(n))
   order.forEach((p,i)=>p.delay=Math.pow(i/order.length,.68)*.9)
   const begin=performance.now()
   function tick(now){
    if(!cv.isConnected)return
    progress=clamp((now-begin)/(filter===-1?7800:4600),0,1)
    progressEl.firstChild.style.width=progress*100+'%'
    if(progress>=1)return stopReplay()
    for(const p of order){
      const t=clamp((progress-p.delay)/.085,0,1)
      p.appears=reduced?Number(t>0):1-Math.pow(1-t,3)
    }
    paint();replayFrame=requestAnimationFrame(tick)
   }
   tick(begin)
 }
 function store(){if(!visual)saved={settings,scheme,filter}}
 function syncInputs(){for(const el of config.querySelectorAll('input')){if(el.type==='checkbox')el.checked=settings[el.name];else el.value=settings[el.name]}}
 function select(){
  stopReplay()
  if(filter>=0&&!nodes.some(p=>(scheme===1?p.t:p.g)===filter))filter=-1
  visible=sorted.filter(p=>filter===-1||(scheme===1?p.t:p.g)===filter)
  const vis=new Set(visible);links=edges.filter(({a,b})=>vis.has(a)&&vis.has(b))
  for(const p of nodes)p.c=scheme===2?'#d1d4dc':palette()[scheme===1?p.t:p.g][1]
  $('.atcolour span').textContent=modes[scheme]
  menu.innerHTML=modes.map((m,i)=>'<button data-style="'+i+'">'+m+(scheme===i?icon('Check',14):'')+'</button>').join('')
  const counts=host.closest('.vcenter')?.querySelector('.atcount')
  if(counts)counts.textContent=fmt(visible.length)+' notes  ·  '+fmt(links.length)+' links'
  legend.innerHTML=scheme===2?'':palette().map(([name,c],i)=>({name,c,i,num:nodes.filter(p=>(scheme===1?p.t:p.g)===i).length})).filter(g=>g.num).map(({name,c,i,num})=>`<button data-cluster="${i}" aria-pressed="${filter===i}" style="--ac:${c};opacity:${filter===-1||filter===i?1:.5}" title="${esc(name)} · ${num} notes"><i class="atshape${scheme===1?i:2}"></i>${esc(name)}</button>`).join('')
  input.value=query='';hits.hidden=true;hover=pinned=null;tip.hidden=true;store()
 }
 function resize(force=false){
  const w=host.clientWidth,h=host.clientHeight
  if(!w||!h||!force&&w===fullWidth&&h===height)return
  fullWidth=w
  width=onlyCar?0:settings.pair?Math.round(w*(w<700?.54:.51)):w
  cv.style.width=width+'px'
  vehicle.hidden=!settings.pair
  vehicle.style.width=(w-width)+'px'
  host.classList.toggle('paired',settings.pair)
  height=h;dpr=Math.min(2,Math.max(1,devicePixelRatio));small=width<760;portrait=h>w*1.1
  cv.width=Math.round(width*dpr);cv.height=Math.round(height*dpr)
  ctx.setTransform(dpr,0,0,dpr,0,0)
  if(settings.pair)car.size(w-width,height,dpr,70,(legend.offsetHeight||8)+30)
  position()
  fit(0)
 }
 function position(){
  const stretch=clamp((width/(height-95))/1.71,1,1.32)
  for(const p of nodes){
   const [u,v]=settings.round?p.circular:portrait?[p.v,p.u]:[p.u*stretch,p.v]
   p.x0=p.x=u;p.y0=p.y=v
  }
  host.classList.toggle('circular',settings.round)
 }
 function relayout(){
  stopReplay();show(null);pinned=null
  resize(true)
 }
 function go(nx,ny,nz,time=410){
  cancelAnimationFrame(anim)
  const X=x,Y=y,Z=z,start=performance.now()
  function next(now){
   if(!cv.isConnected)return
   const t=!time||reduced?1:clamp((now-start)/time,0,1),s=1-Math.pow(1-t,4)
   x=X+(nx-X)*s;y=Y+(ny-Y)*s;z=Z+(nz-Z)*s;paint()
   if(t<1)anim=requestAnimationFrame(next)
  }
  next(start)
 }
 function fit(time=410){
  if(onlyCar)return paint();if(!width)return
  const xs=visible.map(p=>p.x),ys=visible.map(p=>p.y)
  const a=Math.min(...xs),b=Math.max(...xs),c=Math.min(...ys),d=Math.max(...ys)
  if(!xs.length)return paint()
  const above=settings.pair?70:small?66:settings.round&&width>height*1.4?28:58,below=(legend.offsetHeight||8)+30,pad=settings.pair?Math.min(28,width*.067):small?17:40
  const target=Math.max(.1,Math.min(3,(width-pad*2)/Math.max(1,b-a),(height-above-below)/Math.max(1,d-c)))
  fitted=target
  if(!settings.pair&&!time&&!reduced&&z===1&&x===0&&y===0){z=target*.91;x=width/2-(a+b)*z/2;y=(height+above-below)/2-(c+d)*z/2;time=620}
  go((width-(a+b)*target)/2,(height+above-below-(c+d)*target)/2,target,time)
 }
 function shape(p,r){
   const a=p.sx,b=p.sy
   ctx.beginPath()
   if(settings.shapes&&p.t===0){
    for(let i=0;i<6;i++){const t=i*Math.PI/3;ctx.lineTo(a+r*Math.cos(t),b+r*Math.sin(t))}ctx.closePath()
   }else if(settings.shapes&&p.t===1){const h=r*1.16;ctx.moveTo(a,b-h);ctx.lineTo(a+h,b);ctx.lineTo(a,b+h);ctx.lineTo(a-h,b);ctx.closePath()}
   else if(settings.shapes&&p.t===4)ctx.roundRect(a-r*.9,b-r*.9,r*1.8,r*1.8,r*.36)
   else ctx.arc(a,b,r,0,2*Math.PI)
 }
 function paint(){
  ctx.clearRect(0,0,width,height)
  const active=hover||pinned
  if(settings.pair)car.paint({visible,links,settings,active,query,progress,filter,scheme})
  if(onlyCar)return
  const round=settings.round
  const detail=round?clamp((z/fitted-1)/1.9,0,1):1
  const accent=round&&!query&&!active&&filter===-1&&scheme===0
  const scale=clamp(Math.pow(z,.57),.5,3.8)*settings.size
  const highlight=p=>active?active===p||active.adj.has(p):!query||p.match
  for(const p of visible){
   p.sx=p.x*z+x;p.sy=p.y*z+y;p.hot=highlight(p)
   p.r=(round?Math.min(5.7,p.base*.72+.08):p.base)*scale*(active===p?1.44:1)*(progress===null?1:p.appears)
   p.on=p.sx>-40&&p.sx<width+40&&p.sy>-40&&p.sy<height+40
  }
  ctx.lineWidth=.7
  if(settings.lines>0)for(const {a,b} of links){
   if(!a.on&&!b.on||!a.r||!b.r)continue
   const cross=a.g!==b.g,hot=active===a||active===b
   const rim=round&&(a.deg===1||b.deg===1)
   let alpha=hot?.96:round?(rim?.125:cross?.165:.28):cross?.235:.35
   if(!hot&&(active||query))alpha*=a.hot&&b.hot?.65:.15
   ctx.globalAlpha=Math.min(1,alpha*settings.lines*(progress===null?1:Math.min(a.appears,b.appears)));ctx.strokeStyle=hot?active.c:round?(cross||a.i%3?'#b3c7e8':a.c):cross?'#9ba5c0':a.c
   ctx.lineWidth=hot?1.45:round?.58:cross?.64:.72
   ctx.beginPath();ctx.moveTo(a.sx,a.sy);ctx.lineTo(b.sx,b.sy);ctx.stroke()
  }
  for(let i=visible.length-1;i>=0;i--){
   const p=visible[i];if(!p.on||!p.r)continue
   const r=p.r,a=p.sx,b=p.sy
   const c=accent&&p.t>1&&p.jitter>.32+detail*.65?'#dce7fc':p.c
   if(settings.glow&&p.hot&&(p.base>4.7||p===active||query)){
    const R=r*(round?4.1:p.t===0?5.2:3.8),g=ctx.createRadialGradient(a,b,0,a,b,R)
    g.addColorStop(0,c+'69');g.addColorStop(.46,c+'1c');g.addColorStop(1,c+'00')
    ctx.globalAlpha=1;ctx.fillStyle=g;ctx.fillRect(a-R,b-R,R*2,R*2)
   }
   if(settings.pair&&p===active){
     ctx.globalAlpha=1;ctx.strokeStyle='#fff';ctx.lineWidth=1.4;ctx.beginPath();ctx.arc(a,b,r+8,0,Math.PI*2);ctx.stroke()
   }
   if((p.t===0&&detail>.5||p===active||query&&p.match)&&p.hot){
    ctx.strokeStyle=c;ctx.lineWidth=1;ctx.globalAlpha=.82;ctx.beginPath();ctx.arc(a,b,r+4,0,Math.PI*2);ctx.stroke()
   }
   ctx.fillStyle=c;ctx.globalAlpha=p.hot?(p.t===0||p===active?1:.78+.22*p.jitter):.17
   shape(p,r);ctx.fill()
   if(p.t===0||p===active){ctx.fillStyle='#ffffff';ctx.globalAlpha=p.hot?.95:.15;shape(p,r*.42);ctx.fill()}
  }
  labelNodes=[]
  if(round&&!active&&!query&&filter===-1&&z/fitted<1.36&&settings.labels<=1)return
  if(settings.pair&&z/fitted<1.25&&active&&!query)return
  const rects=[],budget=Math.max(1,Math.round(width*height/47000*settings.labels*clamp(z**.88,.7,7)))
  const font=small?11:13
  for(const p of visible){
   if(p===hover||!p.on||!p.hot||!settings.labels||progress!==null&&p.appears<.7)continue
   if(labelNodes.length>=(active?18:budget))break
   const major=p.t===0||filter!==-1&&p.t===1
   if(!major&&!active&&!query&&z<1.2&&p.t!==1&&p.deg<12)continue
   if(small&&z<.68&&!major&&!active&&!query)continue
   const title=p.title.length>29?p.title.slice(0,28)+'…':p.title
   const fs=font+(major?1:0)
   ctx.font=(major?600:480)+' '+fs+'px "DM Sans",sans-serif'
   const w=ctx.measureText(title).width,h=fs+6
   const l=clamp(p.sx-w/2,8,width-w-10),top=p.sy+p.r+6
   if(top<9||top>height-h-7||rects.some(b=>l<b[2]&&l+w>b[0]&&top<b[3]&&top+h>b[1]))continue
   rects.push([l-14,top-9,l+w+14,top+h+8]);labelNodes.push([l,top,l+w,top+h,p])
   ctx.globalAlpha=1;ctx.lineJoin='round';ctx.strokeStyle='#0f1013ec';ctx.lineWidth=4.5;ctx.textBaseline='top';ctx.strokeText(title,l,top+1)
   ctx.fillStyle=major?p.c:'#e3e4e6';ctx.fillText(title,l,top+1)
  }
  ctx.globalAlpha=1
 }
 function schedule(){if(!paintID)paintID=requestAnimationFrame(()=>{paintID=0;paint()})}
 function at(a,b){
  let best=null,dist=Infinity
  for(const p of visible){
   if(!p.on||!p.r)continue
   const d=Math.hypot(p.sx-a,p.sy-b)-p.r
   if(d<dist&&d<(small?8:3)){dist=d;best=p}
  }
  if(!best){const rect=labelNodes.find(([x0,y0,x1,y1])=>a>=x0&&a<=x1&&b>=y0&&b<=y1);best=rect?.[4]}
  return best
 }
 function show(p,fromCar=false){
  if(hover===p&&carHover===fromCar)return
  carHover=fromCar
  hover=p;(fromCar?vehicle:cv).style.cursor=p?'pointer':'grab';tip.hidden=!p
  if(p){
   tip.innerHTML=`<span style="color:${p.c}">${esc(p.n.folder||'Notes')}</span><b>${esc(p.title)}</b><small>${p.deg} ${p.deg===1?'link':'links'} · ${types[p.t][0]}</small>`
   const tx=fromCar?p.cx+width:p.sx,ty=fromCar?p.cy:p.sy
   tip.style.left=clamp(tx-tip.offsetWidth/2,8,fullWidth-tip.offsetWidth-8)+'px'
   tip.style.top=(ty>tip.offsetHeight+32?ty-tip.offsetHeight-21:ty+23)+'px'
  }
  schedule()
 }
 function zoom(f,px=width/2,py=height/2,smooth=0){
  const target=clamp(z*f,.12,16)
  go(px-(px-x)*target/z,py-(py-y)*target/z,target,smooth)
 }
 function coord(e){const r=cv.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]}
 function dismiss(){menu.hidden=config.hidden=hits.hidden=true}
 cv.onpointerdown=e=>{
  if(e.button!==0)return
  stopReplay();cancelAnimationFrame(anim);dismiss();cv.setPointerCapture(e.pointerId)
  const [a,b]=coord(e);pointers.set(e.pointerId,[a,b]);const p=at(a,b)
  drag={a,b,x,y,p,ox:p?.x,oy:p?.y,moved:false}
  if(pointers.size===2){
   const [[a,b],[c,d]]=[...pointers.values()]
   pinch={start:Math.max(1,Math.hypot(a-c,b-d)),cx:((a+c)/2-x)/z,cy:((b+d)/2-y)/z,z}
   drag=null
  }
 }
 cv.onpointermove=e=>{
  const [a,b]=coord(e)
  if(pointers.has(e.pointerId))pointers.set(e.pointerId,[a,b])
  if(pinch&&pointers.size===2){
   const [[a,b],[c,d]]=[...pointers.values()]
   z=clamp(pinch.z*Math.hypot(a-c,b-d)/pinch.start,.12,16);x=(a+c)/2-pinch.cx*z;y=(b+d)/2-pinch.cy*z
   schedule();return
  }
  if(!drag){if(progress!==null)return;if(e.pointerType==='mouse')show(at(a,b));return}
  const dx=a-drag.a,dy=b-drag.b,p=drag.p
  if(!drag.moved&&Math.hypot(dx,dy)<4)return
  drag.moved=true;tip.hidden=true
  if(p){p.x=drag.ox+dx/z;p.y=drag.oy+dy/z}
  else{x=drag.x+dx;y=drag.y+dy}
  cv.style.cursor='grabbing';schedule()
 }
 cv.onpointerleave=()=>{if(!drag)show(null)}
 cv.onpointerup=e=>{
  pointers.delete(e.pointerId);pinch=null;cv.style.cursor='grab'
  const target=drag?.p;const moved=drag?.moved;drag=null;show(null)
  if(!moved&&target)open(target.n.id)
  else if(!moved){pinned=null;requery('');input.value=''}
 }
 cv.onpointercancel=e=>{pointers.delete(e.pointerId);drag=pinch=null;show(null)}
 cv.onwheel=e=>{e.preventDefault();const [a,b]=coord(e);show(null);zoom(Math.exp(-clamp(e.deltaY,-180,180)*.0019),a,b)}
 function requery(q){
  query=norm(q);pinned=null;results=[]
  for(const p of visible){p.match=norm(p.title).includes(query);if(p.match&&query)results.push(p)}
  selected=0;results.sort((a,b)=>Number(norm(b.title).startsWith(query))-Number(norm(a.title).startsWith(query)))
  results=results.slice(0,7)
  hits.innerHTML=results.map((p,i)=>`<button data-hit="${i}" style="--ac:${p.c}"><i></i>${esc(p.title)}</button>`).join('')||'<small>No notes found</small>'
  hits.hidden=!query;hits.firstElementChild?.classList.add('chosen')
  schedule()
 }
 function locate(p){
  if(!p)return
  input.value=p.title;hits.hidden=true;pinned=p
  const scale=Math.max(z,2.65)
  if(settings.pair)car.center(p);if(onlyCar)paint()
  go(width/2-p.x*scale,height/2-p.y*scale,scale)
  cv.focus()
 }
 input.oninput=()=>requery(input.value)
 input.onfocus=()=>{stopReplay();if(input.value)requery(input.value)}
 input.onkeydown=e=>{
  if(e.key==='Enter')locate(results[selected])
  if(e.key==='Escape'){input.value='';requery('');input.blur();fit()}
  if(['ArrowDown','ArrowUp'].includes(e.key)&&results.length){
   e.preventDefault();selected=(selected+(e.key==='ArrowDown'?1:-1)+results.length)%results.length
   ;[...hits.children].forEach((el,i)=>el.classList.toggle('chosen',i===selected))
  }
 }
 hits.onclick=e=>locate(results[+e.target.closest('button')?.dataset.hit])
 cv.onkeydown=e=>{
  if(e.key==='Enter'&&pinned)open(pinned.n.id)
  if(e.key==='Escape'){input.value='';requery('');if(settings.pair)car.reset();fit()}
  if(e.key==='+'||e.key==='=')zoom(1.45,width/2,height/2,240)
  if(e.key==='-')zoom(.69,width/2,height/2,240)
 }
 $('.atzoom').onclick=e=>{
  const action=e.target.closest('button')?.dataset.v
  if(action==='fit'){for(const p of nodes){p.x=p.x0;p.y=p.y0}input.value='';requery('');if(settings.pair)car.reset();fit()}
  else if(action){const f=action==='plus'?1.5:1/1.5;if(settings.pair)car.zoom(f);zoom(f,width/2,height/2,220)}
 }
 $('.atset').onclick=()=>{menu.hidden=hits.hidden=true;config.hidden=!config.hidden}
 $('.atcolour').onclick=()=>{config.hidden=hits.hidden=true;menu.hidden=!menu.hidden}
 menu.onclick=e=>{
  const b=e.target.closest('button');if(!b)return
  scheme=Number(b.dataset.style);filter=-1;dismiss();select();resize(true)
 }
 config.oninput=e=>{const el=e.target;settings[el.name]=el.type==='checkbox'?el.checked:Number(el.value);store();if(el.name==='round'||el.name==='pair')relayout();else paint()}
 $('.atreset').onclick=()=>{settings={...defaults};syncInputs();store();relayout()}
 legend.onclick=e=>{
  const b=e.target.closest('button');if(!b)return
  filter=filter===+b.dataset.cluster?-1:+b.dataset.cluster;dismiss();select();resize(true)
 }
 let carDrag=null,carPinch=null
 const touches=new Map()
 const carPoint=e=>{const r=vehicle.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]}
 vehicle.onpointerdown=e=>{
   if(e.button!==0)return
   stopReplay();dismiss();vehicle.setPointerCapture(e.pointerId)
   const [u,v]=carPoint(e)
   touches.set(e.pointerId,[u,v])
   carDrag={u,v,p:car.hit(u,v),moved:false}
   if(touches.size===2){
    const [[a,b],[c,d]]=[...touches.values()]
    carPinch=Math.max(1,Math.hypot(a-c,b-d));carDrag=null
   }
 }
 vehicle.onpointermove=e=>{
   const [u,v]=carPoint(e)
   if(touches.has(e.pointerId))touches.set(e.pointerId,[u,v])
   if(carPinch&&touches.size===2){
     const [[a,b],[c,d]]=[...touches.values()],dist=Math.max(1,Math.hypot(a-c,b-d))
     car.zoom(dist/carPinch,(a+c)/2,(b+d)/2);carPinch=dist;schedule();return
   }
   if(!carDrag){if(progress===null&&e.pointerType==='mouse')show(car.hit(u,v),true);return}
   const dx=u-carDrag.u,dy=v-carDrag.v
   if(!carDrag.moved&&Math.hypot(dx,dy)<4)return
   carDrag.moved=true;carDrag.u=u;carDrag.v=v
   tip.hidden=true;vehicle.style.cursor='grabbing';car.move(carDrag.p,dx,dy);schedule()
 }
 vehicle.onpointerup=e=>{
   touches.delete(e.pointerId);carPinch=null;vehicle.style.cursor='grab'
   const picked=carDrag&&!carDrag.moved&&carDrag.p
   carDrag=null;show(null,true)
   if(picked)open(picked.n.id)
 }
 vehicle.onpointercancel=e=>{touches.delete(e.pointerId);carDrag=carPinch=null;show(null,true)}
 vehicle.onpointerleave=()=>{if(!carDrag)show(null,true)}
 vehicle.onwheel=e=>{e.preventDefault();show(null,true);car.zoom(Math.exp(-clamp(e.deltaY,-180,180)*.0019),...carPoint(e));schedule()}
 vehicle.onkeydown=e=>{
   if(e.key==='+'||e.key==='='||e.key==='-'){car.zoom(e.key==='-'?.69:1.45);schedule()}
   else cv.onkeydown(e)
 }
 select();syncInputs();resize()
 const observer=new ResizeObserver(()=>resize());observer.observe(host)
 document.fonts.ready.then(()=>{if(cv.isConnected)paint()})
 return ()=>{observer.disconnect();cancelAnimationFrame(replayFrame);cancelAnimationFrame(anim);cancelAnimationFrame(paintID)}
}
