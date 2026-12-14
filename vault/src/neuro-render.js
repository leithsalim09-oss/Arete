import {anatomy} from './anatomy'
const vs=`
precision highp float;
attribute vec3 pos,normal;
attribute vec4 data;
attribute float type;
uniform vec2 viewport,origin;
uniform vec4 rot;
uniform vec3 palette[10];
uniform float time,scale,dpr,brightness,signal,filterId,body,layer,reveal;
varying vec3 color;
void main(){
 float x=pos.x*rot.x+pos.z*rot.y, z=pos.z*rot.x-pos.x*rot.y;
 float y=(pos.y-80.)*rot.z-z*rot.w+80.;
 z=(pos.y-80.)*rot.w+z*rot.z;
 float k=840./(840.-z);
 vec2 outpos=(origin+vec2(x,y)*scale*k)/viewport*2.-1.;
 gl_Position=vec4(outpos.x,-outpos.y,0.,1.);
 float g=data.x;
 vec3 rgb=palette[int(g)];
 float a=data.y;
 float phase=data.w;
 float f=clamp((z+75.)/150.,0.,1.);
 float depth=.13+.92*f*f;
 if(type==0.){
   float face=normal.y*rot.w+(normal.z*rot.x-normal.x*rot.y)*rot.z;
   a*=depth*(layer<.5?.67:.34+.76*smoothstep(-.32,.34,face)+.33*(1.-abs(face)));
 }else if(type==1.){
   a*=body*(.49+f*.77);
 }else{
   a*=.23+1.1*f;
   rgb=mix(rgb,vec3(1.),.22);
 }
 if(type>0. && pos.y>64.)a*=body;
 float wave=abs(mod(pos.y-time*73.+40.,228.)-114.);
 float impulse=signal*smoothstep(0.,.93,1.-min(1.,wave/25.));
 float flash=signal*pow(max(.0,sin(time*1.4+phase)),13.);
 if(type==1.||g==7.){
   a*=.82+impulse*2.3;
   rgb=mix(rgb,vec3(.88,1.,1.),.55*impulse);
 }else{
   a*=.91+flash*(type==2.?1.8:.78);
 }
 if(filterId>=0. && abs(filterId-g)>.1)a*=type==2.?.06:.12;
 else if(filterId>=0.)a*=1.7;
 if(type>0.)a*=1.-smoothstep(193.,281.,pos.y);
 float visible=smoothstep(0.,.15,reveal*1.2-.87*(pos.y+70.)/370.-phase*.024);
 a*=visible;
 float size=data.z*dpr*pow(scale*.49,.71)*k;
 gl_PointSize=max(1.,size);
 if(layer==1.)a*=min(size,1.);
 if(layer==2.)a*=brightness*1.46;
 else a*=.72+.36*brightness;
 color=rgb*a;
}`
const fs=`precision highp float;
varying vec3 color;
uniform float layer;
void main(){
 float op=1.;
 if(layer>.5){
   vec2 p=2.*gl_PointCoord-1.;
   float d=dot(p,p);
   if(layer==2.)op=exp(-5.5*d)*(1.-smoothstep(.55,1.,d));
   else op=1.-smoothstep(.08,1.,d);
 }
 gl_FragColor=vec4(color*op,1.);
}`
export function renderer(canvas,nodes){
 const scene=anatomy(nodes)
 const gl=canvas.getContext('webgl',{alpha:false,premultipliedAlpha:true,antialias:false,powerPreference:'low-power'})
 if(!gl)return cpu(canvas,scene)
 const program=gl.createProgram()
 function shader(type,s){
   const sh=gl.createShader(type);gl.shaderSource(sh,s);gl.compileShader(sh)
   if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh))
   gl.attachShader(program,sh);gl.deleteShader(sh)
 }
 shader(gl.VERTEX_SHADER,vs);shader(gl.FRAGMENT_SHADER,fs)
 gl.linkProgram(program)
 if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program))
 gl.useProgram(program)
 const attr=['pos','normal','data','type'].map(a=>gl.getAttribLocation(program,a))
 attr.forEach(i=>gl.enableVertexAttribArray(i))
 const U=Object.fromEntries('viewport origin rot palette time scale dpr brightness signal filterId body layer reveal'.split(' ').map(k=>[k,gl.getUniformLocation(program,k)]))
 const batches=['threads','points','stars','haze'].map((s,i)=>{
   const buf=gl.createBuffer()
   gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.bufferData(gl.ARRAY_BUFFER,scene[s],gl.STATIC_DRAW)
   return [buf,scene[s].length/11,[0,1,1,2][i]]
 })
 gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE)
 gl.colorMask(true,true,true,false)
 function draw(v){
   gl.viewport(0,0,canvas.width,canvas.height)
   gl.clear(gl.COLOR_BUFFER_BIT)
   gl.uniform2f(U.viewport,v.w,v.h);gl.uniform2f(U.origin,v.x,v.y)
   gl.uniform4fv(U.rot,v.rot);gl.uniform3fv(U.palette,v.rgb)
   for(const k of ['time','scale','dpr','brightness','signal','filterId','body','reveal'])gl.uniform1f(U[k],v[k])
   for(const [buf,n,layer] of batches){
     gl.bindBuffer(gl.ARRAY_BUFFER,buf)
     for(let i=0;i<4;i++)gl.vertexAttribPointer(attr[i],[3,3,4,1][i],gl.FLOAT,false,44,[0,12,24,40][i])
     gl.uniform1f(U.layer,layer)
     gl.drawArrays(layer?gl.POINTS:gl.LINES,0,n)
   }
 }
 return {draw,free(){batches.forEach(([b])=>gl.deleteBuffer(b));gl.deleteProgram(program)}}
}
// Software rendering fallback for graphics-restricted browsers
function cpu(canvas,scene){
 const ctx=canvas.getContext('2d',{alpha:false})
 let img,width,height,data
 const gauss=Array.from({length:256},(_,i)=>Math.exp(-5.5*i/255))
 function draw(v){
  if(canvas.width!==width||canvas.height!==height){
    width=canvas.width;height=canvas.height;img=ctx.createImageData(width,height)
    data=img.data
  }
  const [c,s,C,S]=v.rot,k=v.dpr*v.scale,factor=v.dpr*(v.scale*.49)**.71
  const originX=v.x*v.dpr,originY=v.y*v.dpr
  data.fill(0)
  for(const list of [scene.points,scene.stars,scene.haze]){
   const glow=list===scene.haze
   if(glow&&!v.brightness)continue
   for(let i=0;i<list.length;i+=11){
    const ox=list[i],oy=list[i+1],oz=list[i+2],g=list[i+6],kind=list[i+10]
    if((kind===1||kind===2&&g===7)&&!v.body||oy>v.reveal*405-70)continue
    const d=oz*c-ox*s,z=d*C+(oy-80)*S,f=840/(840-z)
    const x=originX+(ox*c+oz*s)*k*f,y=originY+((oy-80)*C-d*S+80)*k*f
    if(x<2||x>=width-2||y<2||y>=height-2)continue
    const iz=Math.min(1,Math.max(.0,(z+75)/150))
    const face=list[i+4]*S+(list[i+5]*c-list[i+3]*s)*C
    const lit=kind===1?.54+iz*.87:kind===2?.26+1.15*iz:(.16+iz*iz)*(.45+Math.max(0,Math.min(1,.55+face*1.72))*.8+.32*(1-Math.abs(face)))
    let a=list[i+7]*lit*(v.filterId>=0?g!==v.filterId?.12:1.65:1)
    if(kind===1||g===7)a*=v.body*(.82+v.signal*Math.max(0,1-Math.abs(((oy-v.time*73+2280040)%228)-114)/20)*2.3)
    else if(v.signal){let h=Math.max(0,Math.sin(v.time*1.4+list[i+9]));h*=h;h*=h;h*=h;a*=.91+h*(kind===2?1.8:.78)}
    if(oy>190)a*=Math.max(0,(272-oy)/82)
    if(a<.013)continue
    const size=list[i+8]*factor*f,base=g*3
    const energy=a*255*(glow?v.brightness*1.6:(.75+v.brightness*.36))
    const R=energy*v.rgb[base],G=energy*v.rgb[base+1],B=energy*v.rgb[base+2]
    if(!glow&&size<3.6){
     const px=x|0,py=y|0,l=(py*width+px)*4,ratio=Math.min(1.1,size*size*.119)
     const fx=.5+(x-px-.5)*Math.max(0,1.45-size*.43),fy=.5+(y-py-.5)*Math.max(0,1.45-size*.43)
     let t=ratio*(1-fx)*(1-fy)*4
     data[l]+=R*t;data[l+1]+=G*t;data[l+2]+=B*t
     t=ratio*fx*(1-fy)*4
     data[l+4]+=R*t;data[l+5]+=G*t;data[l+6]+=B*t
     let m=l+width*4
     t=ratio*fy*(1-fx)*4
     data[m]+=R*t;data[m+1]+=G*t;data[m+2]+=B*t
     t=ratio*fx*fy*4
     data[m+4]+=R*t;data[m+5]+=G*t;data[m+6]+=B*t
    }else{
     const rad=Math.min(42,size*.5),q=255/(rad*rad)
     const x0=Math.max(0,Math.ceil(x-rad)),x1=Math.min(width-1,x+rad),y1=Math.min(height-1,y+rad)
     for(let yy=Math.max(0,Math.ceil(y-rad));yy<=y1;yy++){
       const dy=(yy-y)*(yy-y)*q
       for(let xx=x0,l=(width*yy+x0)*4;xx<=x1;xx++,l+=4){
         const dd=dy+(xx-x)*(xx-x)*q
         if(dd>=255)continue
         const t=glow?gauss[dd|0]:1-dd/255
         data[l]+=R*t;data[l+1]+=G*t;data[l+2]+=B*t
       }
     }
    }
   }
  }
  ctx.putImageData(img,0,0)
 }
 return {draw,free(){}}
}
