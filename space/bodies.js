/* Suns, planets and eclipses, drawn on the graphics chip. Bodies.frame(list) draws them all on one hidden sheet and gives back where each
   one landed, so any canvas can copy them out. Without WebGL it gives back nothing and callers use a plain glow. */
(function () {
  const VS = 'attribute vec2 p;varying vec2 v;void main(){v=p;gl_Position=vec4(p,0.,1.);}';
  const FS = `precision highp float;varying vec2 v;uniform float T,K,X,S;uniform vec3 A,B,C,L;uniform vec4 Q;
float h(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+vec3(7.1,3.7,5.3);a*=.5;}return s;}
vec3 spin(vec3 q,float a){float c=cos(a),s=sin(a);q=vec3(c*q.x+s*q.z,q.y,c*q.z-s*q.x);return q;}
void main(){
 vec2 p=v*X;float r=length(p);vec3 col=vec3(0.);float al=0.;float px=X/S*2.;
 if(K<.5||K>1.5){ // sun, or a sun behind a moon
  vec2 d=p/max(r,1e-4);float t=T*.05;
  float ry=fb(vec3(d*2.6,t*1.6))*.62+fb(vec3(d*8.,r*.8-t*2.))*.38;
  float o=max(r-1.,0.);
  float cor=exp(-o*(5.2-ry*4.2))*(.32+ry*.95)+.05/(o*9.+.25)*smoothstep(X,1.,r);
  cor*=smoothstep(X,X*.72,r);
  vec3 cc=mix(A,B,clamp(o*1.6,0.,1.));cc=mix(cc,vec3(1.),exp(-o*13.)*.75);
  if(K<.5){
   if(r<1.){float z=sqrt(1.-r*r);vec3 q=spin(vec3(p,z),t*.7);vec3 w=q*2.1;float a=fb(w+vec3(0.,t,0.));float f=fb(w*1.5+a*2.2+vec3(t*1.4));float g=fb(q*13.+a*3.+t);float s=smoothstep(.34,.2,fb(q*2.7+9.));
    float e=.18+f*.95+(g-.5)*.55-s*.45;e*=.55+.55*z;
    vec3 k=mix(B*.35,A,smoothstep(.12,.55,e));k=mix(k,mix(A,vec3(1.),.72),smoothstep(.45,.95,e));k+=A*pow(1.-z,3.)*.75;
    float ed=smoothstep(1.,1.-px*1.6,r);col=k*1.12*ed+cc*cor*(1.-ed);al=max(ed,cor*(1.-ed));}
   else{col=cc*cor;al=max(col.r,max(col.g,col.b));}
  }else{ // Q.x: how far the moon has moved off, 0 is total
   vec2 m=vec2(-.78,.62)*Q.x*2.05;float mr=length(p-m);
   float e=smoothstep(1.,1.-px*2.,r);vec3 sun=mix(A,vec3(1.),.55+.35*sqrt(max(0.,1.-r*r)));
   float pr=pow(max(0.,fb(vec3(d*3.,t*2.+4.))-.42),1.5)*3.*exp(-o*16.);
   vec3 k=cc*cor*1.5+A*pr+vec3(1.)*exp(-o*34.)*.7;k=mix(k,sun*1.1,e);
   float cut=smoothstep(1.015-px*2.,1.015,mr);vec3 q=vec3((p-m),sqrt(max(0.,1.-mr*mr)));
   vec3 moon=vec3(.018,.02,.026)*(.6+fb(q*4.)*1.4)+A*.05*pow(mr,8.);col=mix(moon,k,cut);al=max(1.-cut,max(col.r,max(col.g,col.b)));
  }
 }else{ // a planet. Q: scale, bands, veins of light, shine
  float ed=smoothstep(1.,1.-px*3.,r);vec3 l=normalize(L);
  if(r<1.){float z=sqrt(1.-r*r);vec3 N=vec3(p,z),q=N;float tc=.36;q=vec3(q.x*cos(tc)-q.y*sin(tc),q.x*sin(tc)+q.y*cos(tc),q.z);q=spin(q,T*.03+Q.x);
   float w=fb(q*Q.x),f=fb(q*Q.x*1.7+w*1.9+3.);float bd=.5+.5*sin((q.y+(f-.5)*.16)*Q.y*7.+w*2.);float m=mix(f,bd*.42+f*.58,clamp(Q.y*.6,0.,1.));
   vec3 k=mix(A,B,smoothstep(.3,.62,m));k=mix(k,C,smoothstep(.6,.8,mix(f,m,.4)));
   float g=(fb(q*Q.x*1.7+w*1.9+3.+l*.045)-f)*5.5*(1.-clamp(Q.y*.6,0.,1.));
   float dl=dot(N,l),li=smoothstep(-.12,.85,dl+g*.3);
   float ve=pow(clamp(1.-abs(fb(q*Q.x*2.2+w)*2.-1.),0.,1.),11.)*Q.z;
   col=k*(li*1.25+.022)+C*ve*(1.-li)*1.7;col+=vec3(1.)*pow(max(0.,dot(reflect(-l,N),vec3(0,0,1))),22.)*Q.w*(1.-smoothstep(.45,.6,m));
   col+=mix(B,vec3(1.),.35)*pow(1.-z,2.6)*smoothstep(-.35,.8,dl)*1.15;col*=ed;al=ed;}
  float o=max(r-1.,0.),hz=exp(-o*15.)*smoothstep(-.5,.9,dot(vec3(p/max(r,1e-4),0.),l))*.75*smoothstep(X,1.,r);col+=mix(B,vec3(1.),.25)*hz*(1.-ed);al=ed+hz*(1.-ed);
 }
 gl_FragColor=vec4(min(col,1.),clamp(al,0.,1.));}`;
  const hex = (h) => [1, 3, 5].map((i) => (parseInt(h.slice(i, i + 2), 16) / 255) ** 1.15);
  let scale = 1, gl = null, U = {}, c = null, W = 0, H = 0, dead = false;
  const boot = () => {
    if (gl || dead) return; try {
      c = document.createElement('canvas'); c.width = c.height = 1024; W = H = 1024; gl = c.getContext('webgl', { premultipliedAlpha: true, alpha: true, antialias: false, preserveDrawingBuffer: true }); if (!gl) throw 0;
      const P = gl.createProgram(); [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]].forEach(([t, s]) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); gl.attachShader(P, o); }); gl.linkProgram(P); gl.useProgram(P);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const a = gl.getAttribLocation(P, 'p'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
      'TKXSABCLQ'.split('').forEach((n) => { U[n] = gl.getUniformLocation(P, n); }); gl.enable(gl.SCISSOR_TEST); c.addEventListener('webglcontextlost', (e) => { e.preventDefault(); dead = true; gl = null; });
    } catch (e) { if (e && e.message) console.warn(e.message); dead = true; gl = null; }
  };
  const KIND = { sun: 0, planet: 1, eclipse: 2 }, EXT = { sun: 2.1, planet: 1.2, eclipse: 2.3 };
  window.Bodies = {
    ext: EXT, get ok() { boot(); return !!gl; }, get canvas() { return c; },
    pace(dt) { if (dt > 23) scale = Math.max(0.4, scale * 0.985); else if (dt < 18) scale = Math.min(1, scale * 1.002); }, // a slower machine gets softer planets, not a slower sky
    // list: { kind, px (size of the square, in device pixels), a, b, c (colours), l (light), q, t }
    frame(list) {
      boot(); if (!gl) return null; let x = 0, y = 0, row = 0, need = 0; const put = (w) => { x = y = row = need = 0; return list.map((b) => { const s = Math.max(8, Math.min(1000, Math.round(b.px * scale))); if (x + s > w) { x = 0; y += row; row = 0; } const r = [x, y, s]; x += s; row = Math.max(row, s); need = y + row; return r; }); };
      const w = Math.max(1024, W); let at = put(w); const h = Math.min(4096, Math.max(H, Math.ceil(need / 256) * 256)); if (h !== H) { c.height = H = h; }
      gl.clearColor(0, 0, 0, 0); at.forEach(([X, Y, s], i) => { const b = list[i]; gl.viewport(X, H - Y - s, s, s); gl.scissor(X, H - Y - s, s, s); gl.clear(gl.COLOR_BUFFER_BIT); gl.uniform1f(U.T, b.t || 0); gl.uniform1f(U.K, KIND[b.kind]); gl.uniform1f(U.X, EXT[b.kind]); gl.uniform1f(U.S, s); gl.uniform3fv(U.A, hex(b.a)); gl.uniform3fv(U.B, hex(b.b)); gl.uniform3fv(U.C, hex(b.c || b.b)); gl.uniform3fv(U.L, b.l || [-0.7, 0.5, 0.6]); gl.uniform4fv(U.Q, b.q || [2, 0, 0, 0]); gl.drawArrays(gl.TRIANGLES, 0, 3); });
      return at;
    }
  };
  /* A star as a telescope shows it: a burnt-out centre, a soft halo, and twelve fine spikes of light, like the Areté star.
     The colours spread a little along each spike. sharp 0 is a plain point of light. */
  const memo = new Map();
  window.starlight = (color, sharp = 1, heat = 0.5) => {
    const key = color + sharp + heat; if (memo.has(key)) return memo.get(key); const N = 256, k = document.createElement('canvas'); k.width = k.height = N; const x = k.getContext('2d'), d = x.createImageData(N, N), o = d.data, C = [1, 3, 5].map((i) => parseInt(color.slice(i, i + 2), 16) / 255), T = C.map((v) => 0.04 + v * v * 1.25 + heat * 0.2), dirs = Array.from({ length: 6 }, (_, i) => { const a = Math.PI / 2 + i * Math.PI / 6; return [Math.cos(a), Math.sin(a), i % 2 ? 0.5 : i ? 0.82 : 1]; });
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const u = (i + 0.5) / N * 2 - 1, v = (j + 0.5) / N * 2 - 1, r = Math.hypot(u, v), edge = Math.max(0, 1 - r) ** 0.8, I = [0, 0, 0], q = (j * N + i) * 4; if (r >= 1) continue;
      for (let c = 0; c < 3; c++) {
        const w = 1 + (1 - c) * 0.09; let e = Math.exp(-((r / (0.05 + heat * 0.022)) ** 2)) * 7 + 0.0085 / (r * r + 0.004) * T[c] + 0.3 * Math.exp(-r * 4.6) * T[c];
        if (sharp) for (const [dx, dy, l] of dirs) { const al = Math.abs(u * dx + v * dy) / (l * w), pe = Math.abs(u * dy - v * dx); if (al < 1) { const wd = 0.0085 + 0.012 * (1 - al) ** 3; e += Math.exp(-((pe / wd) ** 2)) * (1 - al) ** 2.4 * (0.82 + 0.18 * Math.cos(al * 46 / w)) * 1.5 * sharp * l * (0.16 + T[c] * 1.05); } }
        I[c] = (1 - Math.exp(-e * 1.25)) * edge;
      }
      const a = Math.max(...I); if (a <= 0) continue; for (let c = 0; c < 3; c++) o[q + c] = I[c] / a * 255; o[q + 3] = a * 255;
    }
    x.putImageData(d, 0, 0); memo.set(key, k); return k;
  };
})();
