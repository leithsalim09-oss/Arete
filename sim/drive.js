/* The live drive: the circuit at night from the driver's seat, drawn on the graphics card.
   One canvas is moved between the room (on the wraparound screen), the cockpit (the whole page) and the small view beside the paper.
   Metres. The track runs along its centre line: s is the distance round the lap, o is how far left of the centre. */
import * as T from './vendor/three.module.min.js';
import W from './world.js';
import CAR from './car.js';

const N = W.q.length / 2, X = (i) => W.q[(((i % N) + N) % N) * 2], Y = (i) => W.q[(((i % N) + N) % N) * 2 + 1], ST = Math.hypot(X(1) - X(0), Y(1) - Y(0)), LEN = N * ST, HALF = W.W;
const mod = (a, b) => ((a % b) + b) % b, mix = (a, b, k) => a + (b - a) * k, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), smooth = (t) => t * t * (3 - 2 * t);
const NX = [], NY = [], K = []; for (let i = 0; i < N; i++) { const dx = X(i + 1) - X(i - 1), dy = Y(i + 1) - Y(i - 1), l = Math.hypot(dx, dy); NX[i] = -dy / l; NY[i] = dx / l; }
for (let i = 0; i < N; i++) { let a = 0; for (let j = -4; j <= 4; j++) { const p = mod(i + j, N), q = mod(i + j + 1, N); a += (NX[p] * NY[q] - NY[p] * NX[q]) / ST / 9; } K[i] = a; }
const at = (A, s) => { const x = mod(s / ST, N), i = Math.floor(x); return mix(A[i], A[(i + 1) % N], x - i); };
// where a point of the track is, in the scene's axes: x, height, minus y
const place = (s, o, h, v) => { const x = mod(s / ST, N), i = Math.floor(x), k = x - i; return v.set(mix(X(i), X(i + 1), k) + at(NX, s) * o, h, -(mix(Y(i), Y(i + 1), k) + at(NY, s) * o)); };

/* a lap at racing speed: as fast as the corners, the brakes and the engine allow */
const SPEED = K.map((k) => Math.min(89, Math.sqrt(33 / Math.max(0.0012, Math.abs(k)))));
for (let r = 0; r < 2; r++) { for (let i = 0; i < N; i++) { const p = SPEED[mod(i - 1, N)]; SPEED[i] = Math.min(SPEED[i], Math.sqrt(p * p + 2 * ST * 15 * (1 - (p / 96) ** 2))); } for (let i = N - 1; i >= 0; i--) { const p = SPEED[(i + 1) % N]; SPEED[i] = Math.min(SPEED[i], Math.sqrt(p * p + 2 * ST * 42)); } }
const CLOCK = [0]; for (let i = 0; i < N; i++) CLOCK.push(CLOCK[i] + ST * 2 / (SPEED[i] + SPEED[(i + 1) % N])); const LAP = CLOCK[N];
/* laps, counted in time, to metres along the track, and back */
export const metres = (laps) => { const n = Math.floor(laps), t = (laps - n) * LAP; let a = 0, b = N; while (b - a > 1) { const m = (a + b) >> 1; if (CLOCK[m] <= t) a = m; else b = m; } return (n * N + a + (t - CLOCK[a]) / (CLOCK[a + 1] - CLOCK[a])) * ST; };
export const laps = (m) => { const n = Math.floor(m / LEN), x = (m / LEN - n) * N, i = Math.min(N - 1, Math.floor(x)); return n + mix(CLOCK[i], CLOCK[i + 1], x - i) / LAP; };
export const lapTime = LAP, lapLength = LEN, share = (m) => mod(m / LEN, 1);

const NOISE = `float hs(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
  float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+1.),f.x),f.y);}
  vec3 film(vec3 c){c*=1.25;c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);return pow(clamp(c,0.,1.),vec3(1./2.2));}
  vec3 none(vec3 c){return c;}
  vec3 haze(vec3 c,float d){float f=1.-exp(-d*d*1.1e-6);return mix(c,vec3(.0055,.0085,.0135),f*.9);}`;

export function make() {
  const canvas = document.createElement('canvas'); let R; canvas.className = 'live';
  try { R = new T.WebGLRenderer({ canvas, antialias: false, alpha: true, powerPreference: 'high-performance' }); } catch (_) { return null; }
  R.outputColorSpace = T.LinearSRGBColorSpace; R.autoClear = false; R.setClearColor(0, 0);
  const hdr = R.extensions.has('EXT_color_buffer_float') || R.extensions.has('EXT_color_buffer_half_float') ? T.HalfFloatType : T.UnsignedByteType, all = new T.LoadingManager(), load = new T.TextureLoader(all), tex = (n, rep = true) => { const t = load.load('img/' + n + '.webp', () => { dirty = true; }); if (rep) t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = Math.min(8, R.capabilities.getMaxAnisotropy()); return t; };
  let dirty = true;
  const scene = new T.Scene(), eye = new T.PerspectiveCamera(56, 1.6, 0.3, 4200), ML = 10;
  const U = { L: { value: Array.from({ length: ML }, () => new T.Vector3(0, -999, 0)) }, C: { value: Array.from({ length: ML }, () => new T.Vector3()) }, red: { value: 0 }, px: { value: 1 }, time: { value: 0 }, sp: { value: 0 } };

  // boards along the walls: the app's own name, nothing else
  const boards = () => { const c = document.createElement('canvas'); c.width = 2048; c.height = 114; const x = c.getContext('2d'), t = new T.CanvasTexture(c); const paint = () => { ['#0b1836', '#0b0d10', '#350a10', '#0b0d10'].forEach((b, i) => { x.fillStyle = b; x.fillRect(i * 512, 0, 512, 114); x.fillStyle = '#d8dce2'; x.textBaseline = 'middle'; x.textAlign = 'center'; x.font = `${i % 2 ? 600 : 560} 84px Bricolage, sans-serif`; x.fillText(i % 2 ? 'Race sim' : 'Areté', i * 512 + 256, 62); }); t.needsUpdate = true; dirty = true; }; paint(); if (document.fonts) document.fonts.load('560 84px Bricolage').then(paint, () => {}); t.wrapS = T.RepeatWrapping; t.anisotropy = 16; return t; };
  /* ---------- light from the lamps, worked out once for every point of the ground */
  const lamps = []; for (let i = 0; i < W.lamps.length; i += 4) lamps.push({ x: W.lamps[i], y: W.lamps[i + 1], i: W.lamps[i + 2], side: W.lamps[i + 3], s: W.lamps[i + 2] * ST });
  const near = Array.from({ length: Math.ceil(N / 20) }, (_, b) => lamps.filter((l) => { const d = Math.abs(l.i - b * 20 - 10); return Math.min(d, N - d) < 75; })), H = 13;
  const lightAt = (i, x, y, h) => near[Math.floor(mod(i, N) / 20)].reduce((a, l) => { const d2 = (l.x - x) ** 2 + (l.y - y) ** 2 + (H - h) ** 2; return a + 1050 * (H - h * 0.4) / (d2 * Math.sqrt(d2)); }, 0.07);

  /* ---------- the ground: ribbons along the track. A ribbon is a list of [offset, height, colour] across it */
  const P = [], COL = [], LI = [], SO = [], IX = [];
  const ribbon = (i0, i1, across, kind = 0) => { const m = across(i0).length, base = P.length / 3; for (let i = i0; i <= i1; i++) { const j = mod(i, N), row = across(i); for (const [o, h, c] of row) { const x = X(j) + NX[j] * o, y = Y(j) + NY[j] * o; P.push(x, h, -y); COL.push(...c); LI.push(lightAt(j, x, y, Math.max(0, h))); SO.push(i * ST, o, kind); } } for (let r = 0; r < i1 - i0; r++) for (let k = 0; k < m - 1; k++) { const a = base + r * m + k; IX.push(a, a + 1, a + m, a + 1, a + m + 1, a + m); } };
  const row = (a, b, n, h, c) => Array.from({ length: n }, (_, k) => [a + (b - a) * k / (n - 1), h, c]);
  const TAR = [0.05, 0.052, 0.058], GRASS = [0.022, 0.036, 0.017], DARKG = [0.016, 0.03, 0.013], WHITE = [0.72, 0.72, 0.72], RED = [0.55, 0.018, 0.02], GRAV = [0.27, 0.225, 0.155], RUN = [0.075, 0.078, 0.085], CONC = [0.1, 0.1, 0.11];
  const wide = (i, side) => W.grav[mod(i, N) * 2 + (side > 0 ? 1 : 0)], wall = (i, side) => { const x = mod(i, N) * ST; if (side < 0 && (x < 590 || x > LEN - 590)) return 12.2; return side > 0 && (x < 420 || x > LEN - 460) ? 19 : Math.max(HALF + 13, wide(i, side) + 7); };
  // the wall eases between its distances so that it never steps
  const ease = [-1, 1].map((side) => { const raw = Array.from({ length: N }, (_, i) => wall(i, side)), out = []; for (let i = 0; i < N; i++) { let a = 0; for (let j = -12; j <= 12; j++) a += raw[mod(i + j, N)]; out.push(a / 25); } return out; }), WALL = (i, side) => ease[side > 0 ? 1 : 0][mod(i, N)];
  ribbon(0, N, () => row(-HALF, HALF, 13, 0, TAR), 1);
  for (const side of [-1, 1]) {
    ribbon(0, N, (i) => { const w = WALL(i, side); return side > 0 ? [...row(HALF, w, 7, -0.03, GRASS)] : row(-w, -HALF, 7, -0.03, GRASS); }, 2);
    ribbon(0, N, (i) => { const w = WALL(i, side) * side, c = Math.floor(i / 2) % 6 < 3 ? [0.2, 0.2, 0.215] : [0.17, 0.17, 0.185]; return side > 0 ? [[w, -0.1, c], [w, 1.05, c]] : [[w, 1.05, c], [w, -0.1, c]]; }, 3);
    ribbon(0, N, (i) => { const a = WALL(i, side), b = a + 60; return side > 0 ? [[a, -0.05, DARKG], [mix(a, b, 0.3), -0.05, DARKG], [b, -0.1, DARKG]] : [[-b, -0.1, DARKG], [-mix(a, b, 0.3), -0.05, DARKG], [-a, -0.05, DARKG]]; }, 2);
  }
  W.turns.forEach(([a, b, s]) => {
    const o = -s, lift = (i, x, y) => Math.max(0, Math.sin(Math.PI * clamp((i - (a - x)) / (b + y - a + x), 0, 1))) ** 0.55, span = (f, g, n, h, c) => (i) => { const p = f(i), q = g(i); return row(Math.min(p, q), Math.max(p, q), n, h, c); }, KC = (i) => (Math.floor(i / 2) % 2 ? RED : WHITE);
    ribbon(a - 18, b + 34, span(() => o * HALF, (i) => o * (HALF + 1 + 11 * lift(i, 18, 34)), 3, 0.0, RUN), 4);
    ribbon(a - 15, b + 31, span((i) => o * (HALF + 1 + 9 * lift(i, 18, 34)), (i) => o * Math.max(HALF + 1.2 + 9 * lift(i, 18, 34), Math.min(WALL(i, o) - 1.5, HALF + 2 + 30 * lift(i, 18, 34))), 4, -0.01, GRAV), 5);
    const kerb = (i0, i1, k, w) => { for (let i = i0; i < i1; i += 1) ribbon(i, i + 1, () => { const c = KC(i), p = k * (HALF - 0.1), q = k * (HALF + w); return k > 0 ? [[p, 0.02, c], [q, 0.1, c]] : [[q, 0.1, c], [p, 0.02, c]]; }, 6); };
    kerb(a + 2, b - 1, s, 1.7); kerb(b - 6, b + 20, o, 1.9); kerb(a - 14, a + 3, o, 1.5);
  });
  { // the catch fence: posts and wire, thinned to a faint veil far away
    const p = [], so = [], ix = []; for (const side of [-1, 1]) for (let i = 0; i <= N; i++) { const j = mod(i, N), b = p.length / 3; for (const [o, h] of [[0, 1.02], [0, 3.3], [-0.55, 4.0]]) { const w = (WALL(j, side) + o) * side; p.push(X(j) + NX[j] * w, h, -(Y(j) + NY[j] * w)); so.push(i * ST, h); } if (i) for (const k of [0, 1]) ix.push(b - 3 + k, b - 2 + k, b + k, b - 2 + k, b + 1 + k, b + k); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('so', new T.Float32BufferAttribute(so, 2)); g.setIndex(ix);
    const f = new T.Mesh(g, new T.ShaderMaterial({ side: T.DoubleSide, transparent: true, depthWrite: false, vertexShader: 'attribute vec2 so;varying vec2 v;varying float vd;void main(){v=so;vec4 m=modelViewMatrix*vec4(position,1.);vd=-m.z;gl_Position=projectionMatrix*m;}',
      fragmentShader: `precision highp float;varying vec2 v;varying float vd;${NOISE}float ln(float x,float w){float f=fwidth(x),d=abs(fract(x-.5)-.5);return clamp((w-d)/max(f,1e-5)+.5,0.,1.)*clamp(w*2./max(f,1e-5),0.,1.)*1.;}void main(){float a=max(ln(v.x*7.+v.y*7.,.05),ln(v.x*7.-v.y*7.,.05))*.75;a=mix(a,.10,smoothstep(.15,.5,fwidth(v.y*7.)));a=max(a,ln(v.x/4.,.011));a=max(a,ln((v.y-1.02)/1.14,.014)*.9);gl_FragColor=vec4(haze(vec3(.085,.09,.1),vd),a);}` })); f.frustumCulled = false; f.renderOrder = 2; scene.add(f);
  }
  const quad = (s0, s1, o0, o1, h, c, kind = 6) => { const base = P.length / 3; for (const [s, o] of [[s0, o0], [s0, o1], [s1, o0], [s1, o1]]) { const v = place(s, o, h, new T.Vector3()); P.push(v.x, v.y, v.z); COL.push(...c); LI.push(lightAt(Math.floor(mod(s, LEN) / ST), v.x, -v.z, 0)); SO.push(s, o, kind); } IX.push(base, base + 1, base + 2, base + 1, base + 3, base + 2); };
  for (let i = 0; i < 22; i++) { const s = -9 - i * 8, o = i % 2 ? 3.3 : -2.9; quad(s - 0.22, s, o - 1.5, o + 1.5, 0.012, WHITE); for (const e of [-1.5, 1.35]) quad(s - 2.2, s, o + e, o + e + 0.15, 0.012, WHITE); }
  const G = new T.BufferGeometry(); G.setAttribute('position', new T.Float32BufferAttribute(P, 3)); G.setAttribute('col', new T.Float32BufferAttribute(COL, 3)); G.setAttribute('li', new T.Float32BufferAttribute(LI, 1)); G.setAttribute('so', new T.Float32BufferAttribute(SO, 3)); G.setIndex(IX);
  const lineTex = new T.DataTexture(new Float32Array(W.line), N, 1, T.RedFormat, T.FloatType); lineTex.needsUpdate = true;
  const ground = new T.Mesh(G, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { ...U, rl: { value: lineTex }, tar: { value: tex('tarmac') }, tarN: { value: tex('tarmac_n') }, gra: { value: tex('grass') }, graN: { value: tex('grass_n') }, gvl: { value: tex('gravel') }, gvlN: { value: tex('gravel_n') }, ads: { value: boards() } },
    vertexShader: 'attribute vec3 col,so;attribute float li;varying vec3 vc,vs,vp;varying float vl,vd;void main(){vc=col;vs=so;vl=li;vp=position;vec4 m=modelViewMatrix*vec4(position,1.);vd=-m.z;gl_Position=projectionMatrix*m;}',
    fragmentShader: `precision highp float;uniform vec3 L[${ML}],C[${ML}];uniform sampler2D rl,tar,tarN,gra,graN,gvl,gvlN,ads;uniform float sp;varying vec3 vc,vs,vp;varying float vl,vd;${NOISE}
      // a surface seen while moving: the sample is stretched along the track by the distance covered in one frame
      vec4 streak(sampler2D t,vec2 u,float size,float k){vec2 dx=dFdx(u),dy=dFdy(u);dx.x+=sign(dx.x+1e-9)*sp*.0045*k;return textureGrad(t,u/size,dx/size,dy/size);}
      void main(){vec3 c=vc,V=normalize(cameraPosition-vp);float k=floor(vs.z+.5),far=clamp(1.-vd/140.,0.,1.),wet=0.,gloss=420.,ao=1.;vec2 w=vp.xz,u=vs.xy;float big=ns(w*.09)*.6+ns(w*.31)*.4;vec2 nn=vec2(0.);
      if(k==1.||k==4.||k==6.){vec4 t=streak(tar,u,2.6,1.),t2=streak(tar,u.yx*.37+3.1,2.6,.0),n=streak(tarN,u,2.6,1.);float a=t.r*.7+t2.r*.3;nn=(n.rg-.5);
        if(k==1.){float s=mod(vs.x,${LEN.toFixed(2)}),i=floor(s/${ST.toFixed(5)}),q=texelFetch(rl,ivec2(int(min(i,${N - 1}.)),0),0).r,e=abs(vs.y-q);c*=.35+a*1.95;c*=1.12-.62*exp(-e*e/5.)*(.75+.5*ns(vec2(vs.x*.05,vs.y*3.)));c*=.72+.5*big;
          float seam=smoothstep(.05,.0,abs(vs.y+.4))*.5;c*=1.-seam*(.6+.4*ns(vec2(vs.x*.4,1.)));
          float f=max(fwidth(vs.y),.02),ln=smoothstep(8.02-f,8.02,abs(vs.y))*(1.-smoothstep(8.38,8.38+f,abs(vs.y)));c=mix(c,vec3(.6)*(.62+.6*a)*(.8+.25*big),ln*.94);
          float st=vs.x>20.?vs.x-${LEN.toFixed(2)}:vs.x;if(st>-.01&&st<2.25){vec2 g=floor(vec2(st,vs.y+9.)/.75);c=vec3(mod(g.x+g.y,2.)<.5?.02:.6)*(.6+.7*a);}
          wet=mix(.42,1.,smoothstep(.38,.6,big));nn*=mix(1.,.35,smoothstep(.5,.64,big));}
        else if(k==4.){c*=.4+a*1.7;wet=.6;}else{c*=.5+.95*a;c*=1.-.35*smoothstep(.2,.0,abs(fract(vs.x/${(ST * 2).toFixed(4)})-.5)*0.+.3);wet=.55;gloss=160.;}}
      else if(k==2.){vec4 t=streak(gra,u,2.2,1.),t2=streak(gra,u.yx*.23+7.,2.2,.0),n=streak(graN,u,2.2,1.);vec3 g=t.rgb*.65+t2.rgb*.35;nn=(n.rg-.5)*1.6;ao=mix(1.,.45+.85*n.b,far);g=g*g;c=mix(vec3(dot(g,vec3(.3,.6,.1))),g,.55)*vec3(1.02,1.,.9)*(vc.g>.031?.85:.36);c*=.6+.75*big;c*=1.+.13*sign(sin(vs.x*.35));}
      else if(k==5.){vec4 t=streak(gvl,u,2.8,1.),n=streak(gvlN,u,2.8,1.);nn=(n.rg-.5)*2.;ao=mix(1.,.5+.8*n.b,far);c=t.rgb*t.rgb*1.15*(.7+.5*big);}
      else if(k==3.){float y=(vp.y+.02)/1.07,sd=sign(vs.y);vec2 q=vec2(sd*vs.x/19.2,y);vec3 b=textureGrad(ads,q,dFdx(q)+vec2(sp*.00022,0.),dFdy(q)).rgb;c=mix(b*b*.34,vec3(.09),smoothstep(.93,.95,y)+smoothstep(.1,.08,y));c*=.85+.25*ns(vec2(vs.x*.6,vp.y*3.));c*=1.-.6*smoothstep(.012,.0,abs(fract(vs.x/4.8)-.5)*4.8*.2);}
      vec3 col=c*vl*ao*vec3(.94,.97,1.05),n=normalize(vec3(nn.x*.55*(.25+.75*far),1.,nn.y*.55*(.25+.75*far)));float fr=.035+.65*pow(1.-max(0.,dot(n,V)),5.);
      if(wet>0.){vec3 r=reflect(-V,n);col+=vec3(.010,.015,.023)*fr*wet*(1.+2.*ns(vec2(atan(r.z,r.x)*9.,r.y*6.)));}
      for(int i=0;i<${ML};i++){vec3 D=L[i]-vp;float d2=dot(D,D);D*=inversesqrt(d2);col+=c*C[i]*max(0.,dot(n,D)*.85+.15)*9./(d2+14.);if(wet>0.){vec3 h=normalize(D+V);float q=max(0.,dot(n,h));col+=C[i]*wet*(pow(q,gloss)*1.5+pow(q,60.)*.09)*fr;}}
      gl_FragColor=vec4(haze(col,vd),1.);}` })); ground.frustumCulled = false; scene.add(ground);

  /* ---------- everything that stands up: boxes and tubes in one mesh, dark, lit from above */
  const Q = [], QN = [], QC = [], QL = [], m4 = new T.Matrix4(), v3 = new T.Vector3(), add = (geo, mat, c, l) => { const g = geo.index ? geo.toNonIndexed() : geo, p = g.attributes.position, n = g.attributes.normal, nm = new T.Matrix3().getNormalMatrix(mat); for (let i = 0; i < p.count; i++) { v3.fromBufferAttribute(p, i).applyMatrix4(mat); Q.push(v3.x, v3.y, v3.z); v3.fromBufferAttribute(n, i).applyMatrix3(nm).normalize(); QN.push(v3.x, v3.y, v3.z); QC.push(...c); QL.push(l); } };
  const turnAt = (s) => Math.atan2(at(NY, s), at(NX, s)), unit = new T.BoxGeometry(1, 1, 1), quat = new T.Quaternion(), UP = new T.Vector3(0, 1, 0), box = (s, o, h, along, across, high, c, l = 1) => { place(s, o, h, v3); quat.setFromAxisAngle(UP, turnAt(s)); add(unit, m4.compose(v3.clone(), quat, new T.Vector3(across, high, along)), c, l); };
  const GLOW = -1; // a light level below zero means the thing shines by itself
  lamps.forEach((l) => { const o = l.side * Math.hypot(l.x - X(l.i), l.y - Y(l.i)); box(l.s, o, 6.5, 0.22, 0.22, 13, [0.16, 0.165, 0.17]); box(l.s, o - l.side * 0.7, 13.1, 3.2, 0.5, 0.42, [0.1, 0.1, 0.11]); box(l.s, o - l.side * 0.98, 13.0, 2.9, 0.1, 0.34, [6, 6.6, 7.4], GLOW); });
  for (let x = -520; x < 400; x += 27) { box(x, -44, 5, 25.8, 16, 9.5, [0.07, 0.072, 0.08], 0.6); box(x, -35.7, 6.8, 25, 0.3, 1.8, [0.07, 0.055, 0.035], GLOW); box(x, -14.2, 1.6, 7, 1.6, 2.9, [0.05, 0.055, 0.065], 0.8); box(x, -13.35, 2.05, 5.4, 0.06, 0.8, [0.26, 0.3, 0.36], GLOW); }
  box(-60, -36, 10.2, 940, 0.3, 0.16, [0.9, 1.0, 1.1], GLOW);
  const stand = (s, side, len) => { for (let r = 0; r < 9; r++) box(s, side * (24 + r * 1.5), 1.2 + r * 0.95, len, 1.5, 1.9 + r * 0.02, r % 2 ? [0.05, 0.055, 0.075] : [0.06, 0.062, 0.07], 0.75); box(s, side * 38.5, 9, len, 0.5, 18, [0.05, 0.05, 0.055], 0.4); box(s, side * 31, 18, len, 16, 0.4, [0.06, 0.06, 0.066], 0.4); box(s, side * 23.6, 17.6, len, 0.15, 0.22, [1.1, 1.25, 1.4], GLOW); };
  for (let s = -430; s < 400; s += 92) stand(s, 1, 86); 
  // the gantry with the five lights
  const GS = 6; box(GS, 11.2, 4.2, 0.7, 0.7, 8.4, [0.09, 0.09, 0.1]); box(GS, -11.2, 4.2, 0.7, 0.7, 8.4, [0.09, 0.09, 0.1]); box(GS, 0, 8.1, 0.9, 23, 1.5, [0.035, 0.037, 0.042], 0.5); for (let i = 0; i < 5; i++) box(GS - 0.6, (2 - i) * 1.9, 6.75, 0.35, 1.25, 1.9, [0.012, 0.012, 0.014], 0.3);
  const solid = (pos, nor, col, li, u) => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); g.setAttribute('col', new T.Float32BufferAttribute(col, 3)); g.setAttribute('li', new T.Float32BufferAttribute(li, 1)); return new T.Mesh(g, u); };
  const STAND = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { crowd: { value: tex('crowd') } }, vertexShader: 'attribute vec3 col;attribute float li;varying vec3 vc,vn,vp;varying float vl,vd;void main(){vc=col;vl=li;vec4 w=modelMatrix*vec4(position,1.);vn=normalize(mat3(modelMatrix)*normal);vp=w.xyz;vec4 m=viewMatrix*w;vd=-m.z;gl_Position=projectionMatrix*m;}',
    fragmentShader: `precision highp float;uniform sampler2D crowd;varying vec3 vc,vn,vp;varying float vl,vd;${NOISE}void main(){vec3 c=vc;if(vl>.74&&vl<.76){float y=(vp.y-1.2)/.95,rw=floor(y);if(abs(vn.z)>.5&&y>0.&&y<9.){vec2 q=vec2(vp.x/17.6+hs(vec2(rw,3.)),0.);float v=clamp(fract(y),.01,.99);vec2 g=vec2(dFdx(vp.x),dFdy(vp.x))/17.6,h=vec2(dFdx(vp.y),dFdy(vp.y))/3.8;q.y=1.-(mod(rw*3.,4.)+1.-v)/4.;vec3 t=textureGrad(crowd,q,vec2(g.x,h.x),vec2(g.y,h.y)).rgb;c=t*t*.62*(.5+.7*hs(vec2(floor(vp.x/2.2),rw)));}else c=vec3(.03);}if(vl<0.&&vc.g>.05&&vc.g<.06){float z=vp.x/1.55;c=mix(vec3(.5,.42,.3),vec3(.10,.13,.17),step(.55,hs(vec2(floor(z),2.))))*(.35+.9*hs(vec2(floor(z),5.)))*step(.05,fract(z))*(.5+.5*smoothstep(5.9,7.6,vp.y));}if(vl>=0.){vec3 V=normalize(cameraPosition-vp);float up=max(0.,vn.y),rim=pow(1.-abs(dot(vn,V)),4.);vec3 R=reflect(-V,vn);c=c*vl*(.2+.8*up+.35*abs(vn.x))+vl*vec3(.5,.62,.8)*(rim*.08+pow(max(0.,R.y),7.)*.12);}gl_FragColor=vec4(none(haze(c,vl<0.?vd*.6:vd)),1.);}` });
  const built = solid(Q, QN, QC, QL, STAND); built.frustumCulled = false; scene.add(built);

  { // the pit garages: one modelled bay, repeated
    const p = [], uv = [], ix = [], v = new T.Vector3(); for (let x = -520; x < 400; x += 27) for (const o of [-6.4, 6.4]) { const b = p.length / 3; for (const [a, h] of [[-5.6, 0.02], [5.6, 0.02], [-5.6, 3.75], [5.6, 3.75]]) { place(x + o + a, -35.7, h, v); p.push(v.x, v.y, v.z); uv.push(a > 0 ? 1 : 0, h > 1 ? 1 : 0); } ix.push(b, b + 1, b + 2, b + 1, b + 3, b + 2); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(ix);
    const m = new T.Mesh(g, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { map: { value: tex('garage', false) } }, vertexShader: 'varying vec2 u;varying float vd;void main(){u=uv;vec4 m=modelViewMatrix*vec4(position,1.);vd=-m.z;gl_Position=projectionMatrix*m;}', fragmentShader: `precision highp float;uniform sampler2D map;varying vec2 u;varying float vd;${NOISE}void main(){vec3 c=texture2D(map,u).rgb;gl_FragColor=vec4(haze(c*c*1.5,vd*.6),1.);}` })); m.frustumCulled = false; scene.add(m);
  }
  /* ---------- glows, all as points: lamps, the start lights, tail lights */
  const MAXP = 420, gp = new Float32Array(MAXP * 3), gc = new Float32Array(MAXP * 3), gs = new Float32Array(MAXP), glowG = new T.BufferGeometry(); glowG.setAttribute('position', new T.BufferAttribute(gp, 3)); glowG.setAttribute('col', new T.BufferAttribute(gc, 3)); glowG.setAttribute('size', new T.BufferAttribute(gs, 1)); let gn = 0;
  const glow = (v, r, g, b, size) => { if (gn >= MAXP) return; gp[gn * 3] = v.x; gp[gn * 3 + 1] = v.y; gp[gn * 3 + 2] = v.z; gc[gn * 3] = r; gc[gn * 3 + 1] = g; gc[gn * 3 + 2] = b; gs[gn++] = size; };
  const glows = new T.Points(glowG, new T.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor,
    vertexShader: 'attribute vec3 col;attribute float size;uniform float px;varying vec3 vc;void main(){vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;float s=size*px/max(1.,-m.z);gl_PointSize=clamp(s,2.,px*.55);vc=col*min(1.,s/2.)*exp(m.z*.0011)*smoothstep(1.5,7.,-m.z);}',
    fragmentShader: 'precision highp float;varying vec3 vc;void main(){float r=length(gl_PointCoord-.5)*2.;if(r>1.)discard;float a=vc.r<.05&&vc.b>vc.r?exp(-r*r*4.)*(1.-r):exp(-r*r*26.)*1.6+.05*exp(-r*r*5.)*(1.-r);gl_FragColor=vec4(vc*a,1.);}' })); glows.frustumCulled = false; scene.add(glows);
  const heads = lamps.map((l) => { const o = l.side * (Math.hypot(l.x - X(l.i), l.y - Y(l.i)) - 1); return place(l.s, o, 13, new T.Vector3()); });

  /* ---------- the sky: near black, a little lighter over the circuit, with a dark line of trees */
  const sky = new T.Mesh(new T.CylinderGeometry(1500, 1500, 5200, 48, 1, true), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, vertexShader: 'varying vec3 v;void main(){v=position;gl_Position=(projectionMatrix*viewMatrix*vec4(position+cameraPosition*vec3(1.,0.,1.),1.)).xyww;gl_Position.z*=.99999;}',
    fragmentShader: `precision highp float;varying vec3 v;${NOISE}void main(){float a=atan(v.z,v.x)*60.,h=v.y/1500.;float t=.030+.012*ns(vec2(a*.7,1.))+.010*ns(vec2(a*4.,2.))+.004*ns(vec2(a*19.,3.));vec3 c=mix(vec3(.013,.019,.029),vec3(.0016,.0022,.0036),smoothstep(0.,.42,h));c*=.85+.3*ns(vec2(a*.3,h*9.));c=mix(vec3(.0028,.0042,.0036),c,smoothstep(t-.0012,t+.0012,h));gl_FragColor=vec4(c,1.);}` })); sky.frustumCulled = false; sky.renderOrder = 1; /* drawn last, behind everything, so nothing under the road is worked out twice */ scene.add(sky);

  /* ---------- the other cars: one modelled car (car.js), each painted its own colour, with lamps and sky reflected in the paint */
  const raw = (t, K) => { const b = atob(t), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new K(u.buffer); }, cg = new T.BufferGeometry(), cp = raw(CAR.p, Int16Array), PAINT = [[0.008, 0.03, 0.13], [0.20, 0.006, 0.010], [0.22, 0.23, 0.25], [0.24, 0.055, 0.006], [0.005, 0.06, 0.052], [0.22, 0.145, 0.012], [0.075, 0.010, 0.10], [0.012, 0.10, 0.18], [0.03, 0.033, 0.04]];
  cg.setAttribute('position', new T.BufferAttribute(Float32Array.from(cp, (v) => v / 1000), 3)); cg.setAttribute('normal', new T.BufferAttribute(raw(CAR.n, Int8Array), 3, true)); cg.setAttribute('col', new T.BufferAttribute(raw(CAR.c, Uint8Array), 4, true)); cg.setIndex(new T.BufferAttribute(raw(CAR.i, cp.length / 3 < 65536 ? Uint16Array : Uint32Array), 1));
  const carShader = { vertexShader: 'attribute vec4 col;varying vec4 vc;varying vec3 vn,vp,vo;varying float vd;void main(){vc=col;vo=position;vec4 w=modelMatrix*vec4(position,1.);vn=mat3(modelMatrix)*normal;vp=w.xyz;vec4 m=viewMatrix*w;vd=-m.z;gl_Position=projectionMatrix*m;}',
    fragmentShader: `precision highp float;uniform vec3 L[${ML}],C[${ML}],paint;uniform float lift,brake;varying vec4 vc;varying vec3 vn,vp,vo;varying float vd;${NOISE}
      // what the paint sees: dark sky, a row of floodlights along each side, the bright pit wall low down, wet tarmac below
      vec3 env(vec3 r,float s){float a=atan(r.z,r.x)*3.,e=r.y;vec3 c=mix(vec3(.02,.027,.04),vec3(.003,.005,.01),smoothstep(0.,.5,e));float row=exp(-pow((e-.30)/(.03+s*.16),2.))*smoothstep(.55-s*.5,.95,abs(fract(a*1.3)-.5)*2.);c+=vec3(1.5,1.65,1.9)*row/(1.+s*5.);c+=vec3(.10,.105,.12)*exp(-pow((e-.04)/(.05+s*.2),2.));return mix(c,vec3(.022,.024,.028)*lift,smoothstep(.02+s*.2,-.06-s*.2,e));}
      void main(){vec3 n=normalize(vn),V=normalize(cameraPosition-vp),c=vc.rgb*vc.rgb;if(dot(n,V)<0.)n=-n;float s=vc.a;bool own=vc.r>.9&&vc.g<.1&&vc.b>.9,red=vc.r>.9&&vc.g<.1&&vc.b<.1;
      if(red){gl_FragColor=vec4(haze(vec3(3.,.06,.045)*(.5+brake),vd*.5),1.);return;}
      float ax=abs(vo.x),body=step(ax,.82)*smoothstep(.23,.25,vo.y)*step(vo.y,.90)*step(-3.1,vo.z)*step(vo.z,1.7)*step(s,.3);if(own)c=paint;else if(body>.5){float cut=vo.y-.46-.16*sin(vo.z*.9+.9);c=mix(paint,vec3(.012,.013,.016),smoothstep(-.004,.004,cut));c=mix(c,vec3(.55,.57,.6),smoothstep(.016,.012,abs(cut-.015)));}else if(s<.3&&vo.z>1.72&&vo.y>.62&&ax>.78)c=paint;
      if(s>.26&&s<.29){vec2 q=fract(vo.zy*70.);c*=.75+.5*step(.5,fract((step(.5,q.x)+step(.5,q.y))*.5));}
      float ao=smoothstep(.02,.55,vo.y)*.7+.3;vec3 col=c*lift*(.16+.95*max(0.,n.y)+.32*abs(n.x))*ao;float f=mix(.045,.02,s)+(1.-s)*.75*pow(1.-max(0.,dot(n,V)),5.);col+=env(reflect(-V,n),s*s)*f*4.*(1.-s*.8)*min(1.2,.4+lift*.2);
      for(int i=0;i<${ML};i++){if(C[i].r>C[i].b*20.)continue;vec3 D=L[i]-vp;float d2=dot(D,D);D*=inversesqrt(d2);col+=c*C[i]*max(0.,dot(n,D))*16./(d2+90.);vec3 h=normalize(D+V);col+=C[i]*pow(max(0.,dot(n,h)),mix(900.,14.,sqrt(s)))*mix(.9,.012,sqrt(s))*step(0.,dot(n,D));}
      gl_FragColor=vec4(haze(col,vd),1.);}` };
  const cars = PAINT.map((c) => { const m = new T.Mesh(cg, new T.ShaderMaterial({ ...carShader, side: T.DoubleSide, uniforms: { L: U.L, C: U.C, paint: { value: new T.Vector3(...c) }, lift: { value: 3 }, brake: { value: 0 } } })); m.visible = false; m.frustumCulled = false; scene.add(m); return m; });
  const shadow = new T.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, vertexShader: 'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 u;void main(){vec2 q=abs(u);float a=(1.-smoothstep(.55,1.,q.x))*(1.-smoothstep(.7,1.,q.y));gl_FragColor=vec4(0.,0.,0.,a*.8);}' });
  cars.forEach((c) => { const s = new T.Mesh(new T.PlaneGeometry(2.9, 7.4), shadow); s.rotation.x = -Math.PI / 2; s.position.y = 0.03; c.add(s); });

  /* ---------- the wraparound screen: three views side by side, as three projectors would do it */
  const PW = 760, PH = 486, pano = new T.WebGLRenderTarget(PW * 3, PH, { samples: 4, type: hdr }), SL = 28 * Math.PI / 180, slice = new T.PerspectiveCamera(), lo = -0.235, hi = 0.44, TX = Math.tan(SL);
  slice.near = 0.3; slice.far = 4200; const pj = new T.Matrix4().makePerspective(-0.3 * TX, 0.3 * TX, 0.3 * hi, 0.3 * lo, 0.3, 4200);
  const room = new T.Scene(), rcam = new T.PerspectiveCamera(2 * Math.atan(36 / 1.6 / 2 / 23) * 180 / Math.PI, 1.6, 0.1, 60); rcam.position.set(0, 2.02, 4.55); rcam.lookAt(0, 1.62, -1.5);
  const aerial = load.load('img/wide.webp', () => { dirty = true; }); aerial.generateMipmaps = true; aerial.minFilter = T.LinearMipmapLinearFilter; aerial.anisotropy = 8;
  const sg = new T.CylinderGeometry(5.2, 5.2, 2.96, 120, 1, true, Math.PI - 84 * Math.PI / 180, 168 * Math.PI / 180), MARK = 10; let big = 0;
  const sm = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { pano: { value: pano.texture }, glow: { value: null }, map: { value: aerial }, k: { value: 0 }, dots: { value: Array.from({ length: MARK }, () => new T.Vector3(-9, -9, 0)) } }, vertexShader: 'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `precision highp float;uniform sampler2D pano,map,glow;uniform float k;uniform vec3 dots[${MARK}];varying vec3 v;${NOISE}void main(){float a=atan(v.x,-v.z),S=${SL.toFixed(6)},n=clamp(floor((a+3.*S)/(2.*S)),0.,2.),f=a-(n-1.)*2.*S;float h=(v.y+1.82-1.3)/5.2;
      vec2 q=vec2(tan(f)/${TX.toFixed(6)}*.5+.5,(h/cos(f)-(${lo}))/(${hi}-(${lo})));q.x=clamp(q.x,.001,.999);vec2 pu=vec2((n+q.x)/3.,q.y);vec3 c=film(texture2D(pano,pu).rgb+texture2D(glow,pu).rgb*.55);
      vec2 u=vec2(a/(6.*S)+.5,v.y/2.96+.5);if(k>0.){vec3 m=texture2D(map,u).rgb*1.12;for(int i=0;i<${MARK};i++){vec2 d=(u-dots[i].xy)*vec2(4.,1.);float r=length(d);vec3 t=dots[i].z>.5?vec3(1.):vec3(1.,.16,.12);m+=t*(smoothstep(.0085,.0055,r)*1.1+.55*exp(-r*r*2600.));}c=mix(c,m,k);}
      vec2 e=smoothstep(vec2(0.),vec2(.012,.03),u)*smoothstep(vec2(0.),vec2(.012,.03),1.-u);gl_FragColor=vec4(c*(.72+.28*e.x*e.y),1.);}` });
  const screen = new T.Mesh(sg, sm); screen.position.y = 1.82; room.add(screen);

  /* ---------- the lens: bright things bloom, the edges stream at speed, then one curve turns light into colour */
  const flat = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), tri = new T.BufferGeometry(); tri.setAttribute('position', new T.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3));
  const pass = (u, f) => { const m = new T.Mesh(tri, new T.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: u, vertexShader: 'varying vec2 u;void main(){u=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'precision highp float;varying vec2 u;' + f })), s = new T.Scene(); m.frustumCulled = false; s.add(m); return { u, go(to) { R.setRenderTarget(to); R.render(s, flat); } }; };
  const rt = (w, h, o = {}) => new T.WebGLRenderTarget(w, h, { type: hdr, depthBuffer: false, ...o }), film = rt(8, 8, { samples: 4, depthBuffer: true }), G1 = [rt(8, 8), rt(8, 8)], G2 = [rt(8, 8), rt(8, 8)], sum = rt(8, 8);
  const cut = pass({ t: { value: null }, p: { value: new T.Vector2() } }, 'uniform sampler2D t;uniform vec2 p;void main(){vec3 c=vec3(0.);for(int i=-1;i<=2;i++)for(int j=-1;j<=2;j++){vec3 s=min(texture2D(t,u+(vec2(i,j)-.5)*p).rgb,vec3(9.));float l=max(s.r,max(s.g,s.b));c+=s*smoothstep(.75,2.2,l);}gl_FragColor=vec4(c/16.,1.);}');
  const blur = pass({ t: { value: null }, d: { value: new T.Vector2() } }, 'uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture2D(t,u).rgb*.227;c+=(texture2D(t,u+d*1.385).rgb+texture2D(t,u-d*1.385).rgb)*.316;c+=(texture2D(t,u+d*3.231).rgb+texture2D(t,u-d*3.231).rgb)*.0703;gl_FragColor=vec4(c,1.);}');
  const both = pass({ a: { value: null }, b: { value: null } }, 'uniform sampler2D a,b;void main(){gl_FragColor=vec4(texture2D(a,u).rgb*.55+texture2D(b,u).rgb*1.1,1.);}');
  const lens = pass({ t: { value: film.texture }, g: { value: sum.texture }, sp: U.sp, time: U.time, asp: { value: 1.6 } }, `uniform sampler2D t,g;uniform float sp,time,asp;${NOISE}void main(){vec2 o=u-vec2(.5,.535),q=o*vec2(asp,1.);float r=dot(q,q),k=clamp(sp/89.,0.,1.);vec3 c=vec3(0.);float j=hs(gl_FragCoord.xy+fract(time)*61.);if(k>.05&&r>.03){float a=k*k*.055*smoothstep(.03,.7,r);for(int i=0;i<8;i++)c+=texture2D(t,u-o*a*(float(i)+j)/8.).rgb;c/=8.;}else c=texture2D(t,u).rgb;c+=texture2D(g,u).rgb*.6;c=film(c*(1.-.34*smoothstep(.12,.95,r)));gl_FragColor=vec4(c+(j-.5)*.012,1.);}`);
  const bloom = (src, w, h) => { const a = [Math.max(2, w >> 2), Math.max(2, h >> 2)], b = [Math.max(2, w >> 4), Math.max(2, h >> 4)]; G1.forEach((z) => z.setSize(...a)); sum.setSize(...a); G2.forEach((z) => z.setSize(...b)); cut.u.t.value = src; cut.u.p.value.set(1 / w, 1 / h); cut.go(G1[0]); const run = (z, x, y) => { blur.u.t.value = z[0].texture; blur.u.d.value.set(1 / x, 0); blur.go(z[1]); blur.u.t.value = z[1].texture; blur.u.d.value.set(0, 1 / y); blur.go(z[0]); }; run(G1, ...a); blur.u.t.value = G1[0].texture; blur.u.d.value.set(1 / a[0], 0); blur.go(G2[0]); run(G2, ...b); run(G2, ...b); both.u.a.value = G1[0].texture; both.u.b.value = G2[0].texture; both.go(sum); };

  /* ---------- the mirrors: a second look at the road, behind you, drawn where the cockpit picture has holes for them */
  const back = new T.PerspectiveCamera(17, 3.1, 0.5, 1200), rear = rt(620, 200, { samples: 4, depthBuffer: true }), mg = new T.BufferGeometry(), mirror = new T.Mesh(mg, new T.ShaderMaterial({ side: T.DoubleSide, depthTest: false, uniforms: { t: { value: rear.texture }, on: { value: 1 } }, vertexShader: 'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: `precision highp float;uniform sampler2D t;uniform float on;varying vec2 u;${NOISE}void main(){gl_FragColor=vec4(film(texture2D(t,u).rgb*on*vec3(.8,.9,1.05)*1.15+vec3(.002,.004,.007)),1.);}` })), ms = new T.Scene(); mirror.frustumCulled = false; ms.add(mirror); let mirrors = false;
  const glass = (q) => { mg.setAttribute('position', new T.Float32BufferAttribute(q.flatMap((m) => m.flatMap(([x, y]) => [x * 2 - 1, 1 - y * 2, 0])), 3)); mg.setAttribute('uv', new T.Float32BufferAttribute([0, 1].flatMap((i) => { const a = i ? 0.02 : 0.30, b = a + 0.68; return [b, 1, a, 1, a, 0, b, 0]; }), 2)); mg.setIndex([0, 1, 2, 0, 2, 3, 4, 5, 6, 4, 6, 7]); mirrors = true; };

  /* ---------- a frame */
  const S = { me: 0, off: 0, speed: 0, others: [] }, tmp = new T.Vector3(), look = new T.Vector3(); let mode = '', host = null, last = 0, shown = 0, wideLine = null, steer = 0, roll = 0;
  const lane = (s) => at(W.line, s), carAt = (m, s, o) => { place(s, o, 0, m.position); place(s + 3, mix(o, lane(s + 3), 0.05), 0, look); m.rotation.y = Math.atan2(m.position.x - look.x, m.position.z - look.z); };
  const setLights = () => {
    const l = [], s = mod(S.me, LEN); lamps.forEach((z, i) => { let d = mod(z.s - s, LEN); if (d > LEN - 40) d -= LEN; if (d < 330) l.push([d, i]); }); l.sort((a, b) => a[0] - b[0]); let n = 0;
    S.others.slice().sort((a, b) => a.d - b.d).filter((c) => c.d > 1 && c.d < 150).slice(0, 4).forEach((c) => { place(S.me + c.d - 2.6, c.o, 0.5, U.L.value[n]); U.C.value[n++].set(0.7, 0.008, 0.007); });
    for (const [, i] of l) { if (n >= ML) break; U.L.value[n].copy(heads[i]); U.C.value[n++].set(2.0, 2.2, 2.5); } for (; n < ML; n++) { U.L.value[n].set(0, -999, 0); U.C.value[n].set(0, 0, 0); }
    gn = 0; heads.forEach((h) => glow(h, 4.2, 4.5, 5, 4));
    const blink = Math.floor(U.time.value * 4) % 2; S.others.forEach((c) => { if (c.d > -10 && c.d < 900) { glow(place(S.me + c.d - 2.55, c.o, 0.33, tmp), blink || c.brake ? 1.1 : 0.4, 0.02, 0.015, 1.1); for (const e of [-0.48, 0.48]) glow(place(S.me + c.d - 2.1, c.o + e, 0.70, tmp), 0.3, 0.008, 0.007, 0.5); if (c.d < 260 && S.speed > 12) for (let i = 0; i < 12; i++) { const f = (i / 12 + U.time.value * 2.6) % 1, j = Math.sin(i * 91.7 + c.side * 40), b = 0.016 * (1 - f) * Math.min(1, f * 6) * Math.min(1, S.speed / 60) * (1 + (c.brake ? 0 : 0.3)); glow(place(S.me + c.d - 2.2 - f * 15, c.o + (i % 2 ? 0.8 : -0.8) * (1 + f * 0.5) + j * f * 1.1, 0.35 + f * (1.3 + j * 0.6), tmp), b, b * 1.06, b * 1.16, 5 + f * 13); } } });
    glowG.setDrawRange(0, gn); for (const a of ['position', 'col', 'size']) glowG.attributes[a].needsUpdate = true;
  };
  const pose = (dt) => {
    const o = lane(S.me) + S.off, a = S.me + 14, v = S.speed; S.o = o; const kn = at(K, S.me + v * 0.12); steer += (clamp(-kn * 26, -1, 1) - steer) * Math.min(1, dt * 7); roll += (clamp(kn * v * v / 33, -1, 1) - roll) * Math.min(1, dt * 5);
    const buzz = v / 89, t = U.time.value; place(S.me, o, 1.02 + Math.sin(t * 31) * 0.006 * buzz + Math.sin(t * 7.3) * 0.008 * buzz, eye.position); place(a, mix(o, lane(a) + S.off, 0.9), 1.02, look); eye.up.set(0, 1, 0); eye.lookAt(look);
    S.others.forEach((c, i) => { const m = cars[i], on = c.d > -160 && c.d < 700; m.visible = on; if (!on) return; m.material.uniforms.brake.value = c.brake ? 0.6 : 0.12; m.material.uniforms.lift.value = Math.min(2.4, lightAt(Math.floor(mod(S.me + c.d, LEN) / ST), m.position.x, -m.position.z, 0.5)); const beside = Math.abs(c.d) < 8 && Math.abs(c.side - S.off) < 2.5 ? S.off + (c.side >= S.off ? 2.5 : -2.5) - c.side : 0; c.push = (c.push || 0) + (beside - (c.push || 0)) * Math.min(1, dt * 4); c.o = lane(S.me + c.d) + c.side + c.push; /* cars go round you, not through you */ carAt(m, S.me + c.d, c.o); c.brake = at(SPEED, S.me + c.d + 12) < at(SPEED, S.me + c.d) - 1.5; }); for (let i = S.others.length; i < cars.length; i++) cars[i].visible = false;
  };
  // how much of the full sharpness is used: all of it until the machine can't keep up, then what suited it last time
  const KEEP = 'racesim-sharp', WIDEST = 1500; let sharp = 1, slowFor = 0; try { sharp = clamp((+localStorage.getItem(KEEP) || 1) * 1.1, 0.4, 1); } catch (_) { /* private window */ }
  const size = () => { if (!host) return; const w = host.clientWidth, h = host.clientHeight; if (!w) return; const dpr = Math.min(2, devicePixelRatio || 1, (mode === 'room' ? 2000 : WIDEST) / w) * (mode === 'room' ? 1 : mode === 'small' ? Math.max(0.75, sharp) : sharp); R.setPixelRatio(dpr); R.setSize(w, h, false); if (mode !== 'room') film.setSize(canvas.width, canvas.height); else pano.setSize(Math.round(PW * sharp) * 3, Math.round(PH * sharp)); eye.aspect = w / h; dirty = true; };
  const keepUp = (gap, due) => { slowFor = gap > due && gap < 3000 ? slowFor + Math.min(6, gap / due) : Math.max(0, slowFor - 0.34); if (slowFor > 16 && sharp > 0.4) { sharp = Math.max(0.4, sharp * (gap > due * 2 ? 0.65 : 0.82)); slowFor = 0; try { localStorage.setItem(KEEP, sharp); } catch (_) { /* private window */ } size(); } };
  const api = {
    canvas, S, glass, sharp: () => sharp, metres, laps, tick: null, steer: () => steer, roll: () => roll, speedAt: (m) => at(SPEED, m),
    put(m, h) { mode = m; host = h; if (h) { h.append(canvas); size(); ro.disconnect(); ro.observe(h); } }, paint(i, hex) { const v = [1, 3, 5].map((k) => (parseInt(hex.slice(k, k + 2), 16) / 255) ** 2.2), g = (v[0] + v[1] + v[2]) / 3; cars[i].material.uniforms.paint.value.set(...v.map((c) => Math.max(0.006, g + (c - g) * 1.7) * 0.34)); }, ready: false, whole(on) { big = on ? 1 : 0; dirty = true; }, map(l) { wideLine = l; }, hold: false,
    draw(dt) {
      U.time.value += dt; U.sp.value = S.speed; eye.fov = 2 * Math.atan(18 / 21 / eye.aspect) * 180 / Math.PI + 3 * (S.speed / 89) ** 2; eye.updateProjectionMatrix(); if (api.tick) api.tick(dt); pose(dt || 0.016); setLights(); R.setClearColor(0, 0);
      if (mode === 'room') {
        sm.uniforms.k.value += (big - sm.uniforms.k.value) * Math.min(1, dt * 5 || 1);
        if (sm.uniforms.k.value < 0.99) { const PW = pano.width / 3, PH = pano.height; U.px.value = PH / (hi - lo); pano.scissorTest = false; pano.viewport.set(0, 0, PW * 3, PH); R.setRenderTarget(pano); R.clear(); const base = eye.quaternion.clone(); for (let i = 0; i < 3; i++) { slice.position.copy(eye.position); slice.position.y += 0.35; slice.quaternion.setFromAxisAngle(UP, (1 - i) * 2 * SL).premultiply(base); slice.updateMatrixWorld(); slice.projectionMatrix.copy(pj); slice.projectionMatrixInverse.copy(pj).invert(); pano.viewport.set(i * PW, 0, PW, PH); pano.scissor.set(i * PW, 0, PW, PH); pano.scissorTest = true; R.setRenderTarget(pano); R.render(scene, slice); } pano.scissorTest = false; bloom(pano.texture, PW * 3, PH); sm.uniforms.glow.value = sum.texture; R.setRenderTarget(null); }
        if (wideLine) sm.uniforms.dots.value.forEach((d, i) => { const m = i ? (S.others[i - 1] ? S.me + S.others[i - 1].d : null) : S.me; if (m == null) { d.set(-9, -9, 0); return; } const x = share(m) * wideLine.length, j = Math.floor(x) % wideLine.length, a = wideLine[j], b = wideLine[(j + 1) % wideLine.length]; d.set(mix(a[0], b[0], x - j), 1 - mix(a[1], b[1], x - j), i ? 0 : 1); });
        R.clear(); R.render(room, rcam);
      } else {
        if (mode === 'full' && mirrors) { back.position.copy(eye.position); back.position.y += 0.05; place(S.me - 30, mix(S.o, lane(S.me - 30), 0.8), 0.95, look); back.up.set(0, 1, 0); back.lookAt(look); back.updateProjectionMatrix(); U.px.value = 200 / (2 * Math.tan(17 * Math.PI / 360)); R.setRenderTarget(rear); R.clear(); R.render(scene, back); }
        U.px.value = film.height / (2 * Math.tan(eye.fov * Math.PI / 360)); R.setRenderTarget(film); R.clear(); R.render(scene, eye); bloom(film.texture, film.width, film.height); lens.u.asp.value = eye.aspect; lens.go(null); if (mirrors) { mirror.material.uniforms.on.value = mode === 'full' ? 1 : 0; R.render(ms, flat); }
      }
      dirty = false;
    }
  };
  const ro = new ResizeObserver(size), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const loop = (n) => { requestAnimationFrame(loop); const gap = calm ? 1000 : mode === 'full' ? 15 : 30; if (!api.ready || !mode || document.hidden || !host || !host.isConnected || !host.clientWidth || api.stop) { last = n; return; } if (n - shown < gap || (api.hold && !dirty)) return; const dt = Math.min(0.25, (n - last) / 1000); if (!calm && !api.hold) keepUp(n - last, mode === 'full' ? 27 : 45); last = shown = n; api.draw(dt); };
  requestAnimationFrame(loop);
  // the first frame waits for the pictures and the shaders, so the track is never half drawn
  const start = () => R.compileAsync(scene, eye).catch(() => {}).then(() => { api.ready = true; last = shown = 0; canvas.classList.add('on'); });
  all.onLoad = () => { all.onLoad = null; start(); }; return api;
}
