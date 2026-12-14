import {forceSimulation,forceLink,forceManyBody,forceCollide,forceX,forceY} from 'd3-force'
import {notes,targets,linksOf,esc,color,byId,btn,icon,norm} from './common'
export function graph(host,focus,local,open,query='',group=''){
 const all=notes(), list=all.filter(n=>!group||n.folder===group)
 let edges=[],seen=new Set()
 const index=new Map(list.map(n=>[norm(n.title),n]))
 const set=new Set(list.map(n=>n.id))
 for(const n of list)for(const t of linksOf(n).map(t=>index.get(norm(t))).filter(t=>t&&t!==n)){
   const k=[n.id,t.id].sort().join('/')
   if(set.has(t.id)&&!seen.has(k)){seen.add(k);edges.push({source:n.id,target:t.id})}
 }
 function adjacent(current){
 const ids=new Set(current)
 edges.forEach(e=>{if(current.has(e.source))ids.add(e.target);if(current.has(e.target))ids.add(e.source)})
 return ids
 }
 const degree=new Map()
 for(const e of edges)for(const id of [e.source,e.target])degree.set(id,(degree.get(id)||0)+1)
 const first=adjacent(new Set([focus])),second=adjacent(first)
 if(local&&second.size>40){
   const order=[...first,...second]
   second.clear()
   for(const id of order)if(second.size<40)second.add(id)
 }
 const W=local?320:Math.max(380,host.clientWidth),H=local?222:Math.max(350,host.clientHeight)
 const nodes=list.filter(n=>!local||second.has(n.id)).map((n,i)=>{
 const deg=degree.get(n.id)||0
 return {id:n.id,label:n.title,folder:n.folder,deg,r:n.id===focus?(local?7.6:11):(local?2.6:5)+Math.min(6,deg)*(local?.52:.86),x:W/2+90*Math.cos(i*2.4),y:H/2+70*Math.sin(i*2.4)}
 })
 if(local)edges=edges.filter(e=>second.has(e.source)&&second.has(e.target))
 const center=nodes.find(n=>n.id===focus)
 if(center&&local){center.fx=W/2;center.fy=H/2}
 const k=local?1:Math.min(1,Math.sqrt(W*H/(Math.max(1,nodes.length)*18000)))
 const sim=forceSimulation(nodes).force('links',forceLink(edges).id(d=>d.id).distance(local?53:125*k).strength(.53)).force('charge',forceManyBody().strength(local?-225:-1450*k)).force('collide',forceCollide(local?18:52*k)).force('x',forceX(W/2).strength(local?.095:.06)).force('y',forceY(H/2).strength(.16)).stop()
 sim.tick(nodes.length>200?60:180)
 const dx=Math.max(1,...nodes.map(n=>Math.abs(n.x-W/2))),dy=Math.max(1,...nodes.map(n=>Math.abs(n.y-H/2)))
 const sx=(W/2-(local?25:Math.min(W*.19,95)))/dx,sy=(H/2-(local?23:43))/dy
 nodes.forEach(n=>{n.x=W/2+(n.x-W/2)*Math.min(sx,1.7);n.y=H/2+(n.y-H/2)*Math.min(sy,1.6)})
 const initial=nodes.map(n=>({x:n.x,y:n.y}))
 const rest=nodes.map(n=>({x:n.x,y:n.y}))
 const reduced=matchMedia('(prefers-reduced-motion:reduce)').matches
 function settle(){
   if(!svg.isConnected||reduced)return
   let moving=false
   for(const [i,n] of nodes.entries()){
    if(n===drag?.node)continue
    const linked=drag?.node&&edges.some(e=>e.source===n&&e.target===drag.node||e.target===n&&e.source===drag.node)
    const dx=linked?(drag.node.x-rest[drag.node.index].x)*.19:0,dy=linked?(drag.node.y-rest[drag.node.index].y)*.19:0
    const ax=rest[i].x+dx-n.x,ay=rest[i].y+dy-n.y
    n.vx=(n.vx+ax*.18)*.73;n.vy=(n.vy+ay*.18)*.73
    n.x+=n.vx;n.y+=n.vy
    if(Math.abs(ax)+Math.abs(ay)+Math.abs(n.vx)+Math.abs(n.vy)>.08)moving=true
   }
   update()
   frame=moving?requestAnimationFrame(settle):0
 }
 const key=n=>n.id===focus
 const label=n=>n.label.length>23?n.label.slice(0,22)+'…':n.label
 const nodeColor=n=>key(n)?'#ffceac':local&&!first.has(n.id)?'#91939f':color(n.folder)
 host.innerHTML=`<svg viewBox="0 0 ${W} ${H}" aria-label="${nodes.length} notes and ${edges.length} links"><g class="vplane">${edges.map(e=>'<line class="'+(key(e.source)||key(e.target)?'bright':'')+'"/>').join('')}${nodes.map((n,i)=>`<g data-node="${i}" role="link" aria-label="${esc(n.label)}" tabindex="0" style="color:${nodeColor(n)}"><title>${esc(n.label)}</title><circle r="${n.r+7}" fill="transparent"/>${key(n)?`<circle r="${n.r+6}" fill="currentColor" fill-opacity=".15" stroke="currentColor" stroke-opacity=".5"/>`:''}<circle r="${n.r}" fill="currentColor"/><text y="${n.r+(local?16:21)}" text-anchor="middle" class="${key(n)?'thisnode':''}">${esc(label(n))}</text></g>`).join('')}</g></svg>${!local?'<div class="vzoom">'+btn('ZoomOut','minus','Zoom out')+btn('Scan','fit','Fit graph')+btn('ZoomIn','plus','Zoom in')+'</div>':''}`
 const svg=host.firstChild,plane=svg.firstChild,ls=[...plane.querySelectorAll('line')],gs=[...plane.querySelectorAll('[data-node]')]
 let x=0,y=0,z=1,drag=null,frame=0,hover=null
 function update(){
  plane.setAttribute('transform',`translate(${x},${y}) scale(${z})`)
  edges.forEach((e,i)=>{const a=ls[i];for(const [attr,v] of [['x1',e.source.x],['y1',e.source.y],['x2',e.target.x],['y2',e.target.y]])a.setAttribute(attr,v)})
  const bounds=[],near=new Set([hover])
  ls.forEach((el,i)=>{const e=edges[i],yes=e.source===hover||e.target===hover;el.classList.toggle('hot',yes);el.style.opacity=hover&&!yes?.13:'';if(yes){near.add(e.source);near.add(e.target)}})
  const order=nodes.map((n,i)=>i).sort((a,b)=>score(nodes[b])-score(nodes[a]))
  function score(n){return (n===hover?200:0)+(key(n)?100:0)+(first.has(n.id)?50:0)+n.deg}
  order.forEach(i=>{
   const n=nodes[i],el=gs[i],t=el.lastElementChild
   el.setAttribute('transform',`translate(${n.x},${n.y})`)
   el.style.opacity=(hover&&!near.has(n))||(query&&!norm(n.label).includes(norm(query)))?.16:1
   const f=(local?11:13)/z,w=label(n).length*f*.51
   const left=Math.max((2-x)/z+w/2-n.x,Math.min(0,(W-x)/z-w/2-n.x))
   t.setAttribute('x',left);t.style.fontSize=f+'px'
   const area=[n.x+left-w/2-4,n.y+n.r+4,n.x+left+w/2+4,n.y+n.r+f+9]
   t.setAttribute('y',n.r+f+5)
   let show=(!local||key(n)||hover===n||first.has(n.id)&&bounds.length<4)&&!bounds.some(b=>b[0]<area[2]&&b[2]>area[0]&&b[1]<area[3]&&b[3]>area[1])
   if(show)bounds.push(area)
   t.style.display=show?'':'none'
  })
 }
 function getNode(e){const a=e.target.closest('[data-node]');return a?nodes[+a.dataset.node]:null}
 function xy(e){return new DOMPoint(e.clientX,e.clientY).matrixTransform(svg.getScreenCTM().inverse())}
 function zoom(d,a=W/2,b=H/2){const q=Math.max(.35,Math.min(4.5,z*d));x=a-(a-x)*q/z;y=b-(b-y)*q/z;z=q;update()}
 svg.onpointerdown=e=>{if(e.button!==0)return;const p=xy(e);drag={p,node:getNode(e),x,y,moved:false};svg.setPointerCapture(e.pointerId)}
 svg.onpointermove=e=>{
 if(!drag){const h=getNode(e);if(hover!==h){hover=h;update()}return}
 const p=xy(e),a=p.x-drag.p.x,b=p.y-drag.p.y
 if(!drag.moved&&Math.hypot(a,b)<4)return
 drag.moved=true
 if(drag.node){drag.node.x=(p.x-x)/z;drag.node.y=(p.y-y)/z;if(!reduced&&!frame)frame=requestAnimationFrame(settle)}
 else{x=drag.x+a;y=drag.y+b}
 update()
 }
 svg.onpointerup=e=>{if(!drag)return;const {node,moved}=drag;drag=null;hover=null
 if(!moved&&node)return open(node.id)
 if(moved&&node){rest[node.index]={x:node.x,y:node.y};if(!frame)settle()}
 update()}
 svg.onpointerleave=()=>{if(!drag){hover=null;update()}}
 svg.onpointercancel=()=>{drag=null}
 svg.onkeydown=e=>{if(e.key==='Enter'&&getNode(e)){e.preventDefault();open(getNode(e).id)}}
 if(!local){
 svg.onwheel=e=>{e.preventDefault();const p=xy(e);zoom(Math.exp(-e.deltaY*.0014),p.x,p.y)}
 host.querySelector('.vzoom').onclick=e=>{const a=e.target.closest('button')?.dataset.v;if(a==='fit'){x=y=0;z=1;nodes.forEach((n,i)=>{Object.assign(n,initial[i],{vx:0,vy:0});rest[i]={...initial[i]}});update()}else if(a)zoom(a==='plus'?1.25:.8)}
 }
 update()
 return q=>{query=q;update()}
}
