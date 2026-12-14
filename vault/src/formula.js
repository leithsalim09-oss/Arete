// Coordinates in plan view, nose at y=0. Each side is sampled from the
// same contours. The paths are layout guides, independent of note links.
const contours=[
 [
 'M0 6 Q45 5 94 19 T178 36 L183 98 Q172 102 159 100 C128 95 130 62 95 66 Q55 70 23 85',
 'M18 21 C82 23 100 36 172 46',
 'M19 34 C69 31 110 44 170 57',
 'M20 48 C73 43 128 46 171 71',
 'M21 64 C80 55 101 43 171 84',
 'M168 38 L172 96',
 'M140 34 L145 77'
 ],
 [
 'M0 1 Q15 2 16 20 L23 89 Q31 151 32 222 L39 307 Q42 343 58 365',
 'M8 74 Q22 214 22 250 L30 323',
 'M33 272 L55 315 L59 348',
 'M42 321 L99 332 L110 325 L128 327 L127 340 L104 339',
 'M50 347 L102 335',
 'M0 294 L15 308 L0 330',
 'M0 234 L12 206 L0 179',
 'M17 115 L0 96'
 ],
 [
 'M28 121 L120 160 L31 145',
 'M33 173 L119 178 L33 219',
 'M36 258 L119 201 L116 146',
 'M107 152 L106 213'
 ],
 [
 'M114 152 L114 215 M127 128 Q152 119 173 128 L173 233 Q152 241 127 233 Z',
 'M106 718 L106 795 M118 702 Q146 694 173 702 L173 810 Q146 818 118 810 Z',
 'M114 741 L37 687 L114 768 L32 786 L111 799'
 ],
 [
 'M0 346 Q51 346 54 418 Q54 453 38 477 L23 484',
 'M0 366 C17 366 42 379 43 417 L34 460',
 'M0 355 L0 393',
 'M0 396 C40 395 40 457 0 458',
 'M0 410 Q16 409 26 420',
 'M0 470 L20 485 L0 514',
 'M58 358 L108 352 Q131 361 128 415 L117 507',
 'M65 382 Q96 371 117 384 L116 428 L68 401 Z',
 'M65 424 C90 466 69 513 47 577'
 ],
 [
 'M130 401 L149 446 L142 656 L115 679 L41 665',
 'M117 442 C122 513 51 544 45 663',
 'M107 467 Q66 563 31 622 L18 734',
 'M29 477 C42 519 25 592 8 667 L7 785',
 'M132 531 L128 641 L98 659',
 'M86 576 L65 642 L115 625'
 ],
 [
 'M0 816 Q48 818 93 808 L101 888 L91 898 L0 898',
 'M0 835 L83 828 L88 892',
 'M0 849 L87 845',
 'M0 868 L86 866',
 'M0 883 L82 882',
 'M30 699 L26 809',
 'M41 758 L41 810',
 'M0 795 L14 810'
 ],
 [
 'M120 143 Q120 116 132 115 L171 115 Q184 115 184 130 L184 231 Q184 245 171 245 L132 245 Q120 245 120 231 Z',
 'M110 709 Q110 689 125 688 L170 688 Q185 688 185 703 L185 810 Q185 824 170 824 L125 824 Q110 824 110 809 Z'
 ]
]
const svgNS='http://www.w3.org/2000/svg'
function samplePaths(list,count){
 const paths=list.map(d=>{
   const path=document.createElementNS(svgNS,'path')
   path.setAttribute('d',d)
   return {path,len:path.getTotalLength()}
 })
 let remain=count,total=paths.reduce((s,p)=>s+p.len,0),out=[]
 paths.forEach(({path,len},i)=>{
   const k=i===paths.length-1?remain:Math.round(remain*len/total)
   total-=len;remain-=k
   for(let j=0;j<k;j++){const pt=path.getPointAtLength((j+.5)*len/k);out.push([pt.x,pt.y-449])}
 })
 return out
}

export function carView(canvas,nodes,edges){
 const ctx=canvas.getContext('2d')
 const guides=contours.map(parts=>parts.map(line=>new Path2D(line)))
 const buckets=contours.map(()=>[])
 nodes.forEach(p=>buckets[p.g<8?p.g:p.i%8].push(p))
 for(const group of buckets){
  const count=Math.ceil(group.length/2)
  const samples=samplePaths(contours[buckets.indexOf(group)],count)
  group.forEach((p,i)=>{
   const [x,y]=samples[Math.floor(i/2)]
   p.carX=x*(i%2?1:-1);p.carY=y
  })
 }
 let W,H,ratio,originX,originY,fitScale,scale,angle,s,c,ox,oy,visible=[],carLinks=[],moved=false
 function reset(){
   scale=fitScale;ox=originX;oy=originY
   nodes.forEach(p=>{p.ax=p.carX;p.ay=p.carY})
 }
 function size(w,h,dpr,above,below){
   W=w;H=h;ratio=dpr
   canvas.width=Math.round(W*ratio);canvas.height=Math.round(H*ratio)
   ctx.setTransform(ratio,0,0,ratio,0,0)
   const space=Math.max(80,H-above-below)
   angle=W/space<.57?0:-Math.min(.79,.68*(W/space-.38)+.19)
   c=Math.cos(angle);s=Math.sin(angle)
   let minx=Infinity,miny=Infinity,maxx=-Infinity,maxy=-Infinity
   for(const p of nodes){
    const x=p.carX*c-p.carY*s,y=p.carY*c+p.carX*s
    minx=Math.min(x,minx);maxx=Math.max(x,maxx);miny=Math.min(y,miny);maxy=Math.max(y,maxy)
   }
   fitScale=Math.min((W-Math.min(68,W*.11))/Math.max(1,maxx-minx),space/Math.max(1,maxy-miny))
   originX=W/2-(minx+maxx)*fitScale/2;originY=above+space/2-(miny+maxy)*fitScale/2
   reset()
 }
 function zoom(f,x=W/2,y=H/2){
  const target=Math.max(fitScale*.55,Math.min(12,scale*f))
  ox=x-(x-ox)*target/scale;oy=y-(y-oy)*target/scale;scale=target
 }
 function center(p){
   scale=fitScale*2.3
   ox=W/2-scale*(p.ax*c-p.ay*s);oy=H/2-scale*(p.ax*s+p.ay*c)
 }
 function paint({visible:shown,links,settings,active,query,progress,filter,scheme}){
  if(!W||!H)return
  visible=shown
  ctx.clearRect(0,0,W,H)
  const unit=Math.pow(scale,.64)*settings.size
  const isHot=p=>active?active===p||active.adj.has(p):!query||p.match
  for(const p of visible){
   p.cx=(p.ax*c-p.ay*s)*scale+ox;p.cy=(p.ay*c+p.ax*s)*scale+oy
   p.cr=unit*(1.25+Math.min(1.9,p.base*.31))*(p===active?1.7:1)*(progress===null?1:p.appears)
  }
  ctx.save()
  ctx.translate(ox,oy);ctx.scale(scale,scale);ctx.rotate(angle);ctx.translate(0,-449)
  ctx.lineJoin='round';ctx.lineCap='round'
  ctx.globalAlpha=(progress===null?1:Math.min(1,progress*3))*(active||query?.24:1)*(filter===-1?1:.4)
  for(let j=0;j<guides.length;j++){
   const tone=scheme===0?buckets[j][0]?.c:'#acc5dd'
   ctx.strokeStyle=(tone||'#a8b4ce')+'72'
   ctx.lineWidth=.9/Math.pow(scale,.38)
   for(const path of guides[j]){
    ctx.stroke(path);ctx.save();ctx.scale(-1,1);ctx.stroke(path);ctx.restore()
   }
  }
  ctx.restore()
  if(settings.lines)for(const {a,b} of links){
    if(!a.cr||!b.cr)continue
    const hot=a===active||b===active,dist=Math.hypot(a.ax-b.ax,a.ay-b.ay)
    const opacity=hot?.92:(a.g===b.g?.23:.068)*Math.min(1,75/(dist+2))
    ctx.strokeStyle=hot?active.c:a.g===b.g?a.c:'#abb6d6'
    ctx.globalAlpha=Math.min(1,opacity*(active&&!hot?.27:1)*settings.lines*(progress===null?1:Math.min(a.appears,b.appears)))
    ctx.lineWidth=hot?1.3:.65
    ctx.beginPath();ctx.moveTo(a.cx,a.cy);ctx.lineTo(b.cx,b.cy);ctx.stroke()
  }
  for(let i=visible.length-1;i>=0;i--){
   const p=visible[i],a=p.cx,b=p.cy,r=p.cr
   if(!r||a<-22||a>W+22||b<-22||b>H+22)continue
   const hot=isHot(p),tone=p.c
   if(settings.glow&&hot&&(p.base>4||p===active||query)){
    const R=r*5,grad=ctx.createRadialGradient(a,b,0,a,b,R)
    grad.addColorStop(0,tone+'7a');grad.addColorStop(.4,tone+'26');grad.addColorStop(1,tone+'00')
    ctx.fillStyle=grad;ctx.globalAlpha=1;ctx.fillRect(a-R,b-R,2*R,2*R)
   }
   ctx.globalAlpha=hot?.84+.16*p.jitter:.23;ctx.fillStyle=tone
   ctx.beginPath()
   if(settings.shapes&&p.t===1){ctx.moveTo(a,b-r*1.23);ctx.lineTo(a+r*1.23,b);ctx.lineTo(a,b+r*1.23);ctx.lineTo(a-r*1.23,b);ctx.closePath()}
   else if(settings.shapes&&p.t===4)ctx.roundRect(a-r,b-r,r*2,r*2,r*.36)
   else ctx.arc(a,b,r,0,2*Math.PI)
   ctx.fill()
   if(p===active||query&&p.match){
    ctx.globalAlpha=1;ctx.strokeStyle=tone;ctx.lineWidth=1.5;ctx.beginPath();ctx.arc(a,b,r+5,0,2*Math.PI);ctx.stroke()
    ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(a,b,r*.7,0,2*Math.PI);ctx.fill()
   }
  }
  ctx.globalAlpha=1
 }
 function hit(x,y){
  let nearest=null,best=W<380?8:4
  for(const n of visible){
   if(!n.cr)continue
   const d=Math.hypot(n.cx-x,n.cy-y)-n.cr
   if(d<best){nearest=n;best=d}
  }
  return nearest
 }
 function move(p,dx,dy){
   if(!p){ox+=dx;oy+=dy;return}
   p.ax+=(c*dx+s*dy)/scale;p.ay+=(-s*dx+c*dy)/scale
 }
 return {size,zoom,center,paint,hit,reset,move}
}
