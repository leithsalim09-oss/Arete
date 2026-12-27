/* The live drive: the circuit at night from the driver's seat, drawn on the graphics card.
   One canvas is moved between the room (on the wraparound screen), the cockpit (the whole page) and the small view beside the paper.
   Metres. The track runs along its centre line: s is the distance round the lap, o is how far left of the centre. */
import * as T from './vendor/three.module.min.js';
import W from './world.js';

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
  vec3 haze(vec3 c,float d){float f=1.-exp(-d*d*1.1e-6);return mix(c,vec3(.0055,.0085,.0135),f*.9);}`;

export function make() {
  const canvas = document.createElement('canvas'); let R; canvas.className = 'live';
  try { R = new T.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); } catch (_) { return null; }
  R.outputColorSpace = T.LinearSRGBColorSpace; R.autoClear = false; R.setClearColor(0, 0);
  const scene = new T.Scene(), eye = new T.PerspectiveCamera(56, 1.6, 0.3, 4200), ML = 16;
  const U = { L: { value: Array.from({ length: ML }, () => new T.Vector3(0, -999, 0)) }, C: { value: Array.from({ length: ML }, () => new T.Vector3()) }, red: { value: 0 }, px: { value: 1 }, time: { value: 0 }, sp: { value: 0 } };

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
    ribbon(0, N, (i) => { const w = WALL(i, side) * side, c = [0.03, 0.03, 0.033]; return side > 0 ? [[w, 1.05, c], [w - 0.5, 3.6, c]] : [[w + 0.5, 3.6, c], [w, 1.05, c]]; }, 7);
    ribbon(0, N, (i) => { const a = WALL(i, side), b = a + 60; return side > 0 ? [[a, -0.05, DARKG], [mix(a, b, 0.3), -0.05, DARKG], [b, -0.1, DARKG]] : [[-b, -0.1, DARKG], [-mix(a, b, 0.3), -0.05, DARKG], [-a, -0.05, DARKG]]; }, 2);
  }
  W.turns.forEach(([a, b, s]) => {
    const o = -s, lift = (i, x, y) => Math.max(0, Math.sin(Math.PI * clamp((i - (a - x)) / (b + y - a + x), 0, 1))) ** 0.55, span = (f, g, n, h, c) => (i) => { const p = f(i), q = g(i); return row(Math.min(p, q), Math.max(p, q), n, h, c); }, KC = (i) => (Math.floor(i / 2) % 2 ? RED : WHITE);
    ribbon(a - 18, b + 34, span(() => o * HALF, (i) => o * (HALF + 1 + 11 * lift(i, 18, 34)), 3, 0.0, RUN), 4);
    ribbon(a - 15, b + 31, span((i) => o * (HALF + 1 + 9 * lift(i, 18, 34)), (i) => o * Math.max(HALF + 1.2 + 9 * lift(i, 18, 34), Math.min(WALL(i, o) - 1.5, HALF + 2 + 30 * lift(i, 18, 34))), 4, -0.01, GRAV), 5);
    const kerb = (i0, i1, k, w) => { for (let i = i0; i < i1; i += 1) ribbon(i, i + 1, () => { const c = KC(i), p = k * (HALF - 0.1), q = k * (HALF + w); return k > 0 ? [[p, 0.02, c], [q, 0.1, c]] : [[q, 0.1, c], [p, 0.02, c]]; }, 6); };
    kerb(a + 2, b - 1, s, 1.7); kerb(b - 6, b + 20, o, 1.9); kerb(a - 14, a + 3, o, 1.5);
  });
  const quad = (s0, s1, o0, o1, h, c, kind = 6) => { const base = P.length / 3; for (const [s, o] of [[s0, o0], [s0, o1], [s1, o0], [s1, o1]]) { const v = place(s, o, h, new T.Vector3()); P.push(v.x, v.y, v.z); COL.push(...c); LI.push(lightAt(Math.floor(mod(s, LEN) / ST), v.x, -v.z, 0)); SO.push(s, o, kind); } IX.push(base, base + 1, base + 2, base + 1, base + 3, base + 2); };
  for (let i = 0; i < 22; i++) { const s = -9 - i * 8, o = i % 2 ? 3.3 : -2.9; quad(s - 0.22, s, o - 1.5, o + 1.5, 0.012, WHITE); for (const e of [-1.5, 1.35]) quad(s - 2.2, s, o + e, o + e + 0.15, 0.012, WHITE); }
  const G = new T.BufferGeometry(); G.setAttribute('position', new T.Float32BufferAttribute(P, 3)); G.setAttribute('col', new T.Float32BufferAttribute(COL, 3)); G.setAttribute('li', new T.Float32BufferAttribute(LI, 1)); G.setAttribute('so', new T.Float32BufferAttribute(SO, 3)); G.setIndex(IX);
  const lineTex = new T.DataTexture(new Float32Array(W.line), N, 1, T.RedFormat, T.FloatType); lineTex.needsUpdate = true;
  const ground = new T.Mesh(G, new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { ...U, rl: { value: lineTex } },
    vertexShader: 'attribute vec3 col,so;attribute float li;varying vec3 vc,vs,vp;varying float vl,vd;void main(){vc=col;vs=so;vl=li;vp=position;vec4 m=modelViewMatrix*vec4(position,1.);vd=-m.z;gl_Position=projectionMatrix*m;}',
    fragmentShader: `precision highp float;uniform vec3 L[${ML}],C[${ML}];uniform sampler2D rl;uniform float sp;varying vec3 vc,vs,vp;varying float vl,vd;${NOISE}
      void main(){vec3 c=vc;float k=floor(vs.z+.5),far=clamp(1.-vd/160.,0.,1.),wet=0.;vec2 w=vp.xz;float big=ns(w*.09)*.6+ns(w*.31)*.4,fine=ns(w*7.)*.5+ns(w*19.)*.5;if(k==1.||k==2.){vec2 z=vec2(vs.x/(1.+sp*.16),vs.y);fine=mix(fine,ns(z*vec2(5.,9.))*.5+ns(z*vec2(12.,24.))*.5,min(1.,sp*.03));}
      if(k==1.){float s=mod(vs.x,${LEN.toFixed(2)}),i=floor(s/${ST.toFixed(5)}),r=texelFetch(rl,ivec2(int(min(i,${N - 1}.)),0),0).r;float e=abs(vs.y-r);c*=1.25-.85*exp(-e*e/4.);c*=mix(.8,.62,min(1.,sp*.03))+mix(.4,.76,min(1.,sp*.03))*mix(.5,fine,far);c*=.6+.8*big;
        float f=max(fwidth(vs.y),.02),ln=smoothstep(8.02-f,8.02,abs(vs.y))*(1.-smoothstep(8.38,8.38+f,abs(vs.y)));c=mix(c,vec3(.62),ln);
        float st=vs.x>20.?vs.x-${LEN.toFixed(2)}:vs.x;if(st>-.01&&st<2.25){vec2 q=floor(vec2(st,vs.y+9.)/.75);c=vec3(mod(q.x+q.y,2.)<.5?.02:.62);}
        wet=mix(.35,1.,smoothstep(.42,.6,big));}
      else if(k==2.){c*=.55+.5*big+.5*mix(.5,fine,far);c*=1.+.16*sign(sin(vs.x*.35));}
      else if(k==3.){float y=vp.y;c*=.8+.4*ns(vec2(vs.x*.6,y*3.));c*=1.-.75*smoothstep(.03,.0,abs(fract(vs.x/4.)-.5)*.5);c=mix(c,vec3(.02,.03,.05),smoothstep(.62,.64,y)*(1.-smoothstep(.93,.95,y)));}
      else if(k==7.){vec2 g=abs(fract(vec2(vs.x*2.5,vp.y*2.5))-.5);float post=step(.47,abs(fract(vs.x/4.)-.5)),a=max(post,clamp(1.-vd/45.,0.,1.)*step(.44,max(g.x,g.y))*.9);if(a<.4+.5*hs(gl_FragCoord.xy)*(1.-post))discard;}
      else if(k==4.){c*=.8+.4*big;wet=.55;}else if(k==5.){c*=.6+.8*mix(.5,fine,far);}else{c*=.85+.2*fine;wet=.35;}
      vec3 col=c*vl*vec3(.93,.97,1.06),V=normalize(cameraPosition-vp);
      vec3 n=normalize(vec3((ns(w*2.3)-.5)*.05+(fine-.5)*.07*far,1.,(ns(w*2.3+9.)-.5)*.05+(fine-.5)*.05*far));float fr=.04+.6*pow(1.-max(0.,V.y),5.);
      for(int i=0;i<${ML};i++){vec3 D=L[i]-vp;float d2=dot(D,D);D*=inversesqrt(d2);col+=c*C[i]*max(0.,D.y+.15)*9./(d2+14.);if(wet>0.){vec3 h=normalize(D+V);float q=max(0.,dot(n,h));col+=C[i]*wet*(pow(q,520.)*2.2+pow(q,80.)*.10)*fr;}}
      gl_FragColor=vec4(film(haze(col,vd)),1.);}` })); ground.frustumCulled = false; scene.add(ground);

  /* ---------- everything that stands up: boxes and tubes in one mesh, dark, lit from above */
  const Q = [], QN = [], QC = [], QL = [], m4 = new T.Matrix4(), v3 = new T.Vector3(), add = (geo, mat, c, l) => { const g = geo.index ? geo.toNonIndexed() : geo, p = g.attributes.position, n = g.attributes.normal, nm = new T.Matrix3().getNormalMatrix(mat); for (let i = 0; i < p.count; i++) { v3.fromBufferAttribute(p, i).applyMatrix4(mat); Q.push(v3.x, v3.y, v3.z); v3.fromBufferAttribute(n, i).applyMatrix3(nm).normalize(); QN.push(v3.x, v3.y, v3.z); QC.push(...c); QL.push(l); } };
  const turnAt = (s) => Math.atan2(at(NY, s), at(NX, s)), unit = new T.BoxGeometry(1, 1, 1), quat = new T.Quaternion(), UP = new T.Vector3(0, 1, 0), box = (s, o, h, along, across, high, c, l = 1) => { place(s, o, h, v3); quat.setFromAxisAngle(UP, turnAt(s)); add(unit, m4.compose(v3.clone(), quat, new T.Vector3(across, high, along)), c, l); };
  const GLOW = -1; // a light level below zero means the thing shines by itself
  lamps.forEach((l) => { const o = l.side * Math.hypot(l.x - X(l.i), l.y - Y(l.i)); box(l.s, o, 6.5, 0.22, 0.22, 13, [0.16, 0.165, 0.17]); box(l.s, o - l.side * 0.7, 13.1, 3.2, 0.5, 0.42, [0.1, 0.1, 0.11]); box(l.s, o - l.side * 0.98, 13.0, 2.9, 0.1, 0.34, [6, 6.6, 7.4], GLOW); });
  for (let x = -520; x < 400; x += 27) { box(x, -44, 5, 25.8, 16, 9.5, [0.07, 0.072, 0.08], 0.6); box(x, -35.8, 2.3, 22, 0.3, 3.6, [0.85, 0.8, 0.7], GLOW); box(x, -35.7, 6.8, 25, 0.3, 1.8, [0.07, 0.055, 0.035], GLOW); box(x, -14.2, 1.6, 7, 1.6, 2.9, [0.05, 0.055, 0.065], 0.8); box(x, -13.35, 2.05, 5.4, 0.06, 0.8, [0.26, 0.3, 0.36], GLOW); }
  box(-60, -36, 10.2, 940, 0.3, 0.16, [0.9, 1.0, 1.1], GLOW);
  const stand = (s, side, len) => { for (let r = 0; r < 9; r++) box(s, side * (24 + r * 1.5), 1.2 + r * 0.95, len, 1.5, 1.9 + r * 0.02, r % 2 ? [0.05, 0.055, 0.075] : [0.06, 0.062, 0.07], 0.75); box(s, side * 38.5, 9, len, 0.5, 18, [0.05, 0.05, 0.055], 0.4); box(s, side * 31, 18, len, 16, 0.4, [0.06, 0.06, 0.066], 0.4); box(s, side * 23.6, 17.6, len, 0.15, 0.22, [1.1, 1.25, 1.4], GLOW); };
  for (let s = -430; s < 400; s += 92) stand(s, 1, 86); W.turns.forEach(([a, b, s], i) => { if (i % 3 === 1) stand((b + 26) * ST, -s < 0 ? -1 : 1, 0.001); });
  // the gantry with the five lights
  const GS = 6; box(GS, 11.2, 4.2, 0.7, 0.7, 8.4, [0.09, 0.09, 0.1]); box(GS, -11.2, 4.2, 0.7, 0.7, 8.4, [0.09, 0.09, 0.1]); box(GS, 0, 8.1, 0.9, 23, 1.5, [0.035, 0.037, 0.042], 0.5); for (let i = 0; i < 5; i++) box(GS - 0.6, (2 - i) * 1.9, 6.75, 0.35, 1.25, 1.9, [0.012, 0.012, 0.014], 0.3);
  const solid = (pos, nor, col, li, u) => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); g.setAttribute('col', new T.Float32BufferAttribute(col, 3)); g.setAttribute('li', new T.Float32BufferAttribute(li, 1)); return new T.Mesh(g, u); };
  const STAND = new T.ShaderMaterial({ side: T.DoubleSide, vertexShader: 'attribute vec3 col;attribute float li;varying vec3 vc,vn,vp;varying float vl,vd;void main(){vc=col;vl=li;vec4 w=modelMatrix*vec4(position,1.);vn=normalize(mat3(modelMatrix)*normal);vp=w.xyz;vec4 m=viewMatrix*w;vd=-m.z;gl_Position=projectionMatrix*m;}',
    fragmentShader: `precision highp float;varying vec3 vc,vn,vp;varying float vl,vd;${NOISE}void main(){vec3 c=vc;if(vl>.74&&vl<.76){vec2 a=vec2(vp.x,vp.z)*3.1;vec2 i=floor(vec2(abs(vn.x)>.5?a.y:a.x,vp.y*2.1));float z=hs(i+3.);c=mix(c*.6,.55*mix(vec3(.10,.10,.12),z>.8?vec3(.24,.03,.03):z>.62?vec3(.03,.07,.2):vec3(.17,.16,.15),step(.4,z)),clamp(1.4-vd/260.,.35,1.)*step(.25,hs(i+7.)));}if(vl<0.&&vc.g>.7&&vc.g<.9){c*=.35+.65*smoothstep(4.2,1.,vp.y)*(.55+.45*ns(vp.xz*.8));c*=.5;}if(vl>=0.){vec3 V=normalize(cameraPosition-vp);float up=max(0.,vn.y),rim=pow(1.-abs(dot(vn,V)),4.);vec3 R=reflect(-V,vn);c=c*vl*(.2+.8*up+.35*abs(vn.x))+vl*vec3(.5,.62,.8)*(rim*.08+pow(max(0.,R.y),7.)*.12);}gl_FragColor=vec4(film(haze(c,vl<0.?vd*.6:vd)),1.);}` });
  const built = solid(Q, QN, QC, QL, STAND); built.frustumCulled = false; scene.add(built);

  /* ---------- glows, all as points: lamps, the start lights, tail lights */
  const MAXP = 260, gp = new Float32Array(MAXP * 3), gc = new Float32Array(MAXP * 3), gs = new Float32Array(MAXP), glowG = new T.BufferGeometry(); glowG.setAttribute('position', new T.BufferAttribute(gp, 3)); glowG.setAttribute('col', new T.BufferAttribute(gc, 3)); glowG.setAttribute('size', new T.BufferAttribute(gs, 1)); let gn = 0;
  const glow = (v, r, g, b, size) => { if (gn >= MAXP) return; gp[gn * 3] = v.x; gp[gn * 3 + 1] = v.y; gp[gn * 3 + 2] = v.z; gc[gn * 3] = r; gc[gn * 3 + 1] = g; gc[gn * 3 + 2] = b; gs[gn++] = size; };
  const glows = new T.Points(glowG, new T.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneFactor, blendSrcAlpha: T.ZeroFactor, blendDstAlpha: T.OneFactor,
    vertexShader: 'attribute vec3 col;attribute float size;uniform float px;varying vec3 vc;void main(){vec4 m=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*m;float s=size*px/max(1.,-m.z);gl_PointSize=clamp(s,2.,px*.55);vc=col*min(1.,s/2.)*exp(m.z*.0011);}',
    fragmentShader: 'precision highp float;varying vec3 vc;void main(){float r=length(gl_PointCoord-.5)*2.;if(r>1.)discard;float a=exp(-r*r*26.)+.13*exp(-r*r*5.)*(1.-r);gl_FragColor=vec4(vc*a,1.);}' })); glows.frustumCulled = false; scene.add(glows);
  const heads = lamps.map((l) => { const o = l.side * (Math.hypot(l.x - X(l.i), l.y - Y(l.i)) - 1); return place(l.s, o, 13, new T.Vector3()); });

  /* ---------- the sky: near black, a little lighter over the circuit, with a dark line of trees */
  const sky = new T.Mesh(new T.CylinderGeometry(1500, 1500, 5200, 48, 1, true), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, vertexShader: 'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition*vec3(1.,0.,1.),1.);}',
    fragmentShader: `precision highp float;varying vec3 v;${NOISE}void main(){float a=atan(v.z,v.x)*60.,h=v.y/1500.;float t=.030+.012*ns(vec2(a*.7,1.))+.010*ns(vec2(a*4.,2.))+.004*ns(vec2(a*19.,3.));vec3 c=mix(vec3(.013,.019,.029),vec3(.0016,.0022,.0036),smoothstep(0.,.42,h));c*=.85+.3*ns(vec2(a*.3,h*9.));c=mix(vec3(.0028,.0042,.0036),c,smoothstep(t-.0012,t+.0012,h));gl_FragColor=vec4(film(c),1.);}` })); sky.frustumCulled = false; sky.renderOrder = -1; scene.add(sky);

  /* ---------- the other cars: near-black shapes under the floodlights, known by their red lights */
  Q.length = QN.length = QC.length = QL.length = 0; const body = (g, x, y, z, sx, sy, sz, c, rx = 0, ry = 0, rz = 0) => add(g, m4.compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), new T.Vector3(sx, sy, sz)), c, 1);
  const BK = [0.018, 0.019, 0.022], TY = [0.022, 0.022, 0.023], cyl = new T.CylinderGeometry(1, 1, 1, 36, 1), ball = new T.SphereGeometry(1, 28, 16); // z is backwards, x to the right
  for (const s of [-1, 1]) { body(cyl, s * 0.8, 0.36, 1.75, 0.36, 0.4, 0.36, TY, 0, 0, Math.PI / 2); body(cyl, s * 0.8, 0.36, 1.75, 0.2, 0.42, 0.2, [0.07, 0.07, 0.075], 0, 0, Math.PI / 2); body(cyl, s * 0.82, 0.35, -1.85, 0.35, 0.3, 0.35, TY, 0, 0, Math.PI / 2); body(ball, s * 0.45, 0.42, 0.35, 0.36, 0.24, 1.35, BK); body(unit, s * 0.49, 0.72, 2.18, 0.03, 0.55, 0.62, BK); body(unit, s * 0.36, 0.38, 1.5, 0.5, 0.03, 0.05, BK, 0, 0, s * 0.2); body(unit, s * 0.5, 0.17, 2.0, 0.03, 0.24, 0.5, BK); body(unit, s * 0.62, 0.93, -0.55, 0.22, 0.11, 0.07, BK); }
  body(unit, 0, 0.94, 2.14, 0.98, 0.04, 0.34, BK, 0.22); body(unit, 0, 0.80, 2.24, 0.98, 0.03, 0.2, BK, 0.5); body(unit, 0, 0.47, 2.2, 0.9, 0.03, 0.14, BK); body(unit, 0, 0.6, 2.05, 0.05, 0.5, 0.16, BK); body(ball, 0, 0.46, -0.1, 0.4, 0.34, 2.1, BK); body(ball, 0, 0.66, 0.4, 0.17, 0.36, 1.25, BK); body(unit, 0, 0.12, 0.2, 1.4, 0.05, 3.4, BK); body(unit, 0, 0.2, 2.0, 0.9, 0.2, 0.3, [0.006, 0.006, 0.007], -0.4); body(ball, 0, 0.36, -2.2, 0.16, 0.13, 0.9, BK); body(unit, 0, 0.18, -2.75, 1.85, 0.04, 0.42, BK, 0.12); body(ball, 0, 0.88, -0.32, 0.15, 0.16, 0.17, [0.16, 0.17, 0.18]);
  body(new T.TorusGeometry(0.33, 0.035, 8, 24, Math.PI), 0, 0.94, -0.4, 1, 1, 1.5, BK, -Math.PI / 2);
  for (const [x, y, sx, sy] of [[0, 0.33, 0.1, 0.17], [-0.492, 0.72, 0.022, 0.4], [0.492, 0.72, 0.022, 0.4]]) add(unit, m4.compose(new T.Vector3(x, y, 2.5), quat.identity(), new T.Vector3(sx, sy, 0.02)), [5, 0.12, 0.1], GLOW);
  const carMesh = solid(Q, QN, QC, QL, STAND), cars = Array.from({ length: 9 }, () => { const m = carMesh.clone(); m.visible = false; m.frustumCulled = false; scene.add(m); return m; });
  const shadow = new T.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, vertexShader: 'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 u;void main(){vec2 q=abs(u);float a=(1.-smoothstep(.55,1.,q.x))*(1.-smoothstep(.7,1.,q.y));gl_FragColor=vec4(0.,0.,0.,a*.8);}' });
  cars.forEach((c) => { const s = new T.Mesh(new T.PlaneGeometry(2.7, 6.6), shadow); s.rotation.x = -Math.PI / 2; s.position.y = 0.03; c.add(s); });

  /* ---------- the wraparound screen: three views side by side, as three projectors would do it */
  const PW = 720, PH = 460, pano = new T.WebGLRenderTarget(PW * 3, PH, { samples: 4 }), SL = 28 * Math.PI / 180, slice = new T.PerspectiveCamera(), lo = -0.235, hi = 0.44, TX = Math.tan(SL);
  slice.near = 0.3; slice.far = 4200; const pj = new T.Matrix4().makePerspective(-0.3 * TX, 0.3 * TX, 0.3 * hi, 0.3 * lo, 0.3, 4200);
  const room = new T.Scene(), rcam = new T.PerspectiveCamera(2 * Math.atan(36 / 1.6 / 2 / 23) * 180 / Math.PI, 1.6, 0.1, 60); rcam.position.set(0, 2.02, 4.55); rcam.lookAt(0, 1.62, -1.5);
  const aerial = new T.TextureLoader().load('img/wide.webp', () => { dirty = true; }); aerial.generateMipmaps = true; aerial.minFilter = T.LinearMipmapLinearFilter; aerial.anisotropy = 8;
  const sg = new T.CylinderGeometry(5.2, 5.2, 2.96, 120, 1, true, Math.PI - 84 * Math.PI / 180, 168 * Math.PI / 180), MARK = 10; let dirty = true, big = 0;
  const sm = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { pano: { value: pano.texture }, map: { value: aerial }, k: { value: 0 }, dots: { value: Array.from({ length: MARK }, () => new T.Vector3(-9, -9, 0)) } }, vertexShader: 'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `precision highp float;uniform sampler2D pano,map;uniform float k;uniform vec3 dots[${MARK}];varying vec3 v;void main(){float a=atan(v.x,-v.z),S=${SL.toFixed(6)},n=clamp(floor((a+3.*S)/(2.*S)),0.,2.),f=a-(n-1.)*2.*S;float h=(v.y+1.82-1.3)/5.2;
      vec2 q=vec2(tan(f)/${TX.toFixed(6)}*.5+.5,(h/cos(f)-(${lo}))/(${hi}-(${lo})));q.x=clamp(q.x,.001,.999);vec3 c=texture2D(pano,vec2((n+q.x)/3.,q.y)).rgb;
      vec2 u=vec2(a/(6.*S)+.5,v.y/2.96+.5);if(k>0.){vec3 m=texture2D(map,u).rgb*1.12;for(int i=0;i<${MARK};i++){vec2 d=(u-dots[i].xy)*vec2(4.,1.);float r=length(d);vec3 t=dots[i].z>.5?vec3(1.):vec3(1.,.16,.12);m+=t*(smoothstep(.0085,.0055,r)*1.1+.55*exp(-r*r*2600.));}c=mix(c,m,k);}
      vec2 e=smoothstep(vec2(0.),vec2(.012,.03),u)*smoothstep(vec2(0.),vec2(.012,.03),1.-u);gl_FragColor=vec4(c*(.72+.28*e.x*e.y),1.);}` });
  const screen = new T.Mesh(sg, sm); screen.position.y = 1.82; room.add(screen);

  /* ---------- a frame */
  const S = { me: 0, off: 0, speed: 0, others: [], lit: 0, laps: 1 }, tmp = new T.Vector3(), look = new T.Vector3(); let mode = '', host = null, last = 0, shown = 0, wideLine = null, steer = 0, roll = 0;
  const lane = (s) => at(W.line, s), carAt = (m, s, o) => { place(s, o, 0, m.position); place(s + 3, mix(o, lane(s + 3), 0.05), 0, look); m.rotation.y = Math.atan2(m.position.x - look.x, m.position.z - look.z); };
  const setLights = () => {
    const l = [], s = mod(S.me, LEN); lamps.forEach((z, i) => { let d = mod(z.s - s, LEN); if (d > LEN - 40) d -= LEN; if (d < 330) l.push([d, i]); }); l.sort((a, b) => a[0] - b[0]); let n = 0;
    S.others.slice().sort((a, b) => a.d - b.d).filter((c) => c.d > 1 && c.d < 150).slice(0, 4).forEach((c) => { place(S.me + c.d - 2.6, c.o, 0.5, U.L.value[n]); U.C.value[n++].set(0.6, 0.008, 0.007); });
    if (S.lit && s > LEN - 300) for (let i = 0; i < S.lit; i++) { place(GS - 1, (2 - i) * 1.9, 6.75, U.L.value[n]); U.C.value[n++].set(2.6, 0.03, 0.02); }
    for (const [, i] of l) { if (n >= ML) break; U.L.value[n].copy(heads[i]); U.C.value[n++].set(2.0, 2.2, 2.5); } for (; n < ML; n++) { U.L.value[n].set(0, -999, 0); U.C.value[n].set(0, 0, 0); }
    gn = 0; heads.forEach((h) => glow(h, 1, 1.08, 1.2, 5.5)); for (let i = 0; i < S.lit; i++) for (const y of [6.35, 7.15]) glow(place(GS - 0.9, (2 - i) * 1.9, y, tmp), 2.6, 0.1, 0.07, 3.2);
    const blink = Math.floor(U.time.value * 4) % 2; S.others.forEach((c) => { if (c.d > -10 && c.d < 900) { glow(place(S.me + c.d - 2.55, c.o, 0.33, tmp), blink || c.brake ? 1.5 : 0.6, 0.03, 0.025, 1.7); for (const e of [-0.49, 0.49]) glow(place(S.me + c.d - 2.55, c.o + e, 0.72, tmp), 0.8, 0.02, 0.015, 0.8); } });
    glowG.setDrawRange(0, gn); for (const a of ['position', 'col', 'size']) glowG.attributes[a].needsUpdate = true;
  };
  const pose = (dt) => {
    const o = lane(S.me) + S.off, a = S.me + 14, v = S.speed; S.o = o; const kn = at(K, S.me + v * 0.12); steer += (clamp(-kn * 26, -1, 1) - steer) * Math.min(1, dt * 7); roll += (clamp(kn * v * v / 33, -1, 1) - roll) * Math.min(1, dt * 5);
    const buzz = v / 89, t = U.time.value; place(S.me, o, 1.02 + Math.sin(t * 31) * 0.006 * buzz + Math.sin(t * 7.3) * 0.008 * buzz, eye.position); place(a, mix(o, lane(a) + S.off, 0.9), 1.02, look); eye.up.set(0, 1, 0); eye.lookAt(look);
    S.others.forEach((c, i) => { const m = cars[i], on = c.d > -12 && c.d < 700; m.visible = on; if (!on) return; const beside = Math.abs(c.d) < 8 && Math.abs(c.side - S.off) < 2.5 ? S.off + (c.side >= S.off ? 2.5 : -2.5) - c.side : 0; c.push = (c.push || 0) + (beside - (c.push || 0)) * Math.min(1, dt * 4); c.o = lane(S.me + c.d) + c.side + c.push; /* cars go round you, not through you */ carAt(m, S.me + c.d, c.o); c.brake = at(SPEED, S.me + c.d + 12) < at(SPEED, S.me + c.d) - 1.5; }); for (let i = S.others.length; i < cars.length; i++) cars[i].visible = false;
  };
  const size = () => { if (!host) return; const w = host.clientWidth, h = host.clientHeight; if (!w) return; const dpr = Math.min(mode === 'small' ? 1.5 : 1.35, devicePixelRatio || 1) * (mode === 'small' ? 1 : Math.min(1, 1900 / w)); R.setPixelRatio(dpr); R.setSize(w, h, false); eye.aspect = w / h; eye.fov = 2 * Math.atan(18 / 21 / eye.aspect) * 180 / Math.PI; eye.updateProjectionMatrix(); dirty = true; };
  const api = {
    canvas, S, metres, laps, tick: null, steer: () => steer, roll: () => roll, speedAt: (m) => at(SPEED, m),
    put(m, h) { mode = m; host = h; if (h) { h.append(canvas); size(); ro.disconnect(); ro.observe(h); } }, whole(on) { big = on ? 1 : 0; dirty = true; }, map(l) { wideLine = l; }, hold: false,
    draw(dt) {
      U.time.value += dt; U.sp.value = S.speed; if (api.tick) api.tick(dt); pose(dt || 0.016); setLights(); R.setClearColor(0, 0);
      if (mode === 'room') {
        sm.uniforms.k.value += (big - sm.uniforms.k.value) * Math.min(1, dt * 5 || 1);
        if (sm.uniforms.k.value < 0.99) { U.px.value = PH / (hi - lo); pano.scissorTest = false; pano.viewport.set(0, 0, PW * 3, PH); R.setRenderTarget(pano); R.clear(); const base = eye.quaternion.clone(); for (let i = 0; i < 3; i++) { slice.position.copy(eye.position); slice.position.y += 0.35; slice.quaternion.setFromAxisAngle(UP, (1 - i) * 2 * SL).premultiply(base); slice.updateMatrixWorld(); slice.projectionMatrix.copy(pj); slice.projectionMatrixInverse.copy(pj).invert(); pano.viewport.set(i * PW, 0, PW, PH); pano.scissor.set(i * PW, 0, PW, PH); pano.scissorTest = true; R.setRenderTarget(pano); R.render(scene, slice); } R.setRenderTarget(null); }
        if (wideLine) sm.uniforms.dots.value.forEach((d, i) => { const m = i ? (S.others[i - 1] ? S.me + S.others[i - 1].d : null) : S.me; if (m == null) { d.set(-9, -9, 0); return; } const x = share(m) * wideLine.length, j = Math.floor(x) % wideLine.length, a = wideLine[j], b = wideLine[(j + 1) % wideLine.length]; d.set(mix(a[0], b[0], x - j), 1 - mix(a[1], b[1], x - j), i ? 0 : 1); });
        R.clear(); R.render(room, rcam);
      } else { U.px.value = canvas.height / (2 * Math.tan(eye.fov * Math.PI / 360)); R.clear(); R.render(scene, eye); }
      dirty = false;
    }
  };
  const ro = new ResizeObserver(size), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const loop = (n) => { requestAnimationFrame(loop); const gap = calm ? 1000 : mode === 'small' ? 32 : 15; if (!mode || document.hidden || !host || !host.isConnected || !host.clientWidth || api.stop) { last = n; return; } if (n - shown < gap || (api.hold && !dirty)) return; const dt = Math.min(0.25, (n - last) / 1000); last = shown = n; api.draw(dt); };
  requestAnimationFrame(loop); return api;
}
