import {unzlibSync} from 'fflate'
import surface from './cortex'
const {sin,cos,sqrt,PI,abs,min,max}=Math
const TAU=PI*2
export function anatomy(nodes){
 let seed=589
 const r=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),noise=()=>(r()+r()+r()-1.5)
 const raw=unzlibSync(Uint8Array.from(atob(surface),c=>c.charCodeAt(0)))
 const mesh=new Int16Array(raw.buffer,raw.byteOffset,raw.length/2)
 const points=[],threads=[],stars=[],haze=[],cloud=[],bins=Array.from({length:8},()=>[])
 // Position, local surface normal, palette index, energy, diameter, phase, component.
 const point=(p,g,b,size,kind=0,normal=[0,0,0],dest=points)=>dest.push(...p,...normal,g,b,size,r()*TAU,kind)
 const line=(a,b,g,e,k=0)=>{point(a,g,e,1,k,undefined,threads);point(b,g,e,1,k,undefined,threads)}
 const centres=[[42,-38,46],[50,-39,-8],[44,-11,-56],[40,7,-67],[57,21,7],[40,1,61],[32,51,-39]]
 function region(x,y,z){
   let d=Infinity,g=0
   x=abs(x)+noise()*4;y+=noise()*5+sin(x*.13+z*.1)*4;z+=noise()*5+cos(x*.12+y*.09)*4
   for(let i=0;i<6;i++){
    const [u,v,w]=centres[i],dist=(x-u)**2+(y-v)**2+(z-w)**2
    if(dist<d){d=dist;g=i}
   }
   return g
 }
 function cortical(p,n,ao,g){
   const e=.045+min(1,ao*4.6)**.8*.87
   point(p,g,e*(.35+r()),.85+r()*1.32,0,n)
   if(ao>.08){
    bins[g].push(p)
    if(r()<.025)point(p,g,.062+e*.06,12+r()*29,0,n,haze)
   }
 }
 const count=20484
 for(let i=0;i<count;i++){
  const j=i*7,p=[mesh[j]/4,-mesh[j+2]/4,mesh[j+1]/4],n=[mesh[j+3]/127,-mesh[j+5]/127,mesh[j+4]/127],ao=mesh[j+6]/255
  const g=region(...p)
  cortical(p,n,ao,g);cloud.push({p,n,ao,g})
 }
 for(let k=count*7;k<mesh.length;k+=3){
  const a=cloud[mesh[k]],b=cloud[mesh[k+1]],c=cloud[mesh[k+2]]
  const light=(a.ao+b.ao+c.ao)/3
  if(light<.016&&r()<.63)continue
  if(r()<.69)line(a.p,b.p,a.g,.034+light*.47)
  if(r()<.45)line(c.p,b.p,c.g,.04+light*.51)
  for(let j=0;j<(light>.07?2:1);j++){
   let u=r(),v=r()
   if(u+v>1){u=1-u;v=1-v}
   const w=1-u-v,p=a.p.map((x,i)=>u*x+v*b.p[i]+w*c.p[i]+noise()*.57)
   cortical(p,a.n,light,r()<.5?a.g:b.g)
  }
 }
 // A continuous fan of transverse folia. The folds wrap under the occipital
 // cortex and taper together towards the brainstem.
 for(let k=0;k<35;k++){
   let prev
   const t=(k+.5)/35,span=46*(1-.91*t**2.7),depth=56*(1-.95*t**2.25)
   for(let j=0;j<=194;j++){
    const a=TAU*j/194,x=sin(a),back=cos(a),fold=sin(t*PI*14+.6*sin(4*a))
    const p=[
     span*x*(1+.02*fold)+noise()*.74,
     29+39*t-(6+4*t)*x*x+1.3*sin(a*4+.5)+.65*fold+noise()*.68,
     -14-depth*(.52+.48*back)+fold*1.4+noise()*.84
    ]
    const n=[x,.15+.76*t,-back]
    point(p,6,(.19+r()*.39)*(.8+.19*back),1.12+r()*.66,0,n)
    if(prev)line(prev,p,6,.17)
    prev=p
    if(r()<.24&&t>.2&&t<.93)bins[6].push(p)
    if(r()<.016)point(p,6,.09,15,0,n,haze)
   }
 }
 function spine(y){return -18+14*Math.exp(-((y-84)**2)/1800)-18*Math.exp(-((y-179)**2)/2900)+12*sin((y-190)/36)}
 // Interpolated nerves with bead-like axons, sheaths and smaller branches
 function nerve(keys,e,w,g=8,forks=0){
  let prev=keys[0],distance=0
  for(let i=0;i<keys.length-1;i++){
   const a=keys[max(0,i-1)],b=keys[i],c=keys[i+1],d=keys[min(keys.length-1,i+2)]
   const num=Math.ceil(Math.hypot(...b.map((v,h)=>v-c[h]))*.91)+1
   for(let j=1;j<=num;j++){
    const t=j/num,pt=b.map((v,h)=>.5*(2*v+(c[h]-a[h])*t+(2*a[h]-5*v+4*c[h]-d[h])*t*t+(3*(v-c[h])+d[h]-a[h])*t*t*t))
    const f=(i+t)/(keys.length-1),power=e*(1-.6*f)
    distance+=1
    line(prev,pt,g,power*.36,1)
    let p=pt.map(v=>v+noise()*w)
    point(p,g,power*(.24+r()**3*1.9),.86+1.2*r(),1)
    if(r()<.028)point(pt,g,power*.16,r()*16+4,1,undefined,haze)
    if(forks&&r()<.031&&f<.86){
      const v=(pt[0]<0?-1:1)*(r()-.28)*45,h=r()*36+6,u=noise()*25
      nerve([pt,[pt[0]+v*.64,pt[1]+h*.35,pt[2]+u*.36],[pt[0]+v,pt[1]+h,pt[2]+u]],e*.55,.7,g)
    }
    prev=pt
   }
  }
 }
 for(let i=0;i<31;i++){
   const a=TAU*i/31,off=r()**.5,keys=[]
   for(let j=0;j<=32;j++){
    const y=30+j*8,f=j/32,rad=(j<5?13-j*1.6:4.8+1.3*sin(10*f)-f*2)*off,theta=a+f*3
    keys.push([cos(theta)*rad+noise()*.5,y,spine(y)+sin(theta)*rad+noise()*.5])
   }
   nerve(keys,.46+.28*r(),.96,8)
 }
 for(const s of [-1,1]){
   for(let k=0;k<11;k++){
    const y=60+k*6
    nerve([[0,y,spine(y)],[s*13,y+3,spine(y)+5],[s*(22+k),y+28,-11+k],[s*(27+4*k),y+65,-35+k*7]],.48,1.7,8,1)
   }
   // Cervical plexus, bundles of the brachial plexus and arm
   for(let i=0;i<23;i++){
    const k=r(),y=84+27*k,z=spine(y)
    const arc=[[0,y,z],[s*17,y+5,z+1],[s*36,117+k*15,-7+k*15],[s*78,132+k*13,-19+k*28],
      [s*(103+k*18),144+14*k,noise()*24],[s*(122+k*16),185+k*24,-1+noise()*26],[s*(133+k*22),237,14+noise()*31],[s*(144+k*24),309,30+noise()*43]]
    nerve(arc,i<7?.88:.38,1.4,i%5?8:9,1)
   }
   for(let i=0;i<15;i++){
    const u=i/15,y=114+122*u,rad=80+19*sin(u*PI)-8*u,z=spine(y)
    for(let j=0;j<4;j++){
     const d=2*noise(),yy=y+j
     nerve([[0,yy,z],[s*14,yy+4,z-2],[s*(rad*.54),yy+5+d,-38+d*2],[s*(rad*.92),yy+18,-19+d*3],
      [s*rad,yy+31+d,17+d*3],[s*(rad*.76),yy+41,43+d],[s*(rad*.32),yy+43+u*7,57+d],[s*(6+u*18),yy+44+u*19,60+d]],
      j===0?.83:.33,1.25,j===0?9:8,j===0?1:0)
    }
   }
   for(let j=0;j<17;j++){
    const x=s*(8+r()*72),y=118+r()*30
    nerve([[0,100,spine(100)],[x*.67,y,4],[x,155,39+noise()*15],[x*.82,216,48+noise()*23],[x*.73,297,37+noise()*31]],.31,1.12,8,1)
   }
 }
 const revision=nodes.filter(n=>n.g===7).sort((a,b)=>(b.n.updated||0)-(a.n.updated||0))
 for(const n of nodes){
   let p
   if(n.g===7){
    const t=revision.indexOf(n)/Math.max(1,revision.length-1),y=58+t*189
    p=[sin(t*39)*4.5,y,spine(y)+cos(t*39)*4.5]
   }else{
    const pool=bins[n.g%7]
    p=pool[Math.floor(r()*pool.length)]
   }
   n.pos=p
   const power=n.t===0?2:n.t===1?1.42:n.t===4?.66:.51+r()*.45
   point(p,n.g%8,power,1.8+min(4,n.deg*.14)+r()*.9,2,undefined,stars)
   if(n.t<2||r()<.2)point(p,n.g%8,power*.38,7+min(28,n.deg),2,undefined,haze)
 }
 return {points:new Float32Array(points),threads:new Float32Array(threads),haze:new Float32Array(haze),stars:new Float32Array(stars)}
}
