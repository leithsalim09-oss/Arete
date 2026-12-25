/* Space itself, drawn on the graphics chip. You stand inside a panorama of the Milky Way (panorama.js, rendered once), with
   thousands of sharp stars at their own depths. A second picture (dream.js) holds a cloud in each subject's colour, unseen until it is woken.
   sky.js owns the camera and calls draw() each frame, then puts the subjects on top. Cosmos(canvas) gives back null without WebGL. */
(function () {
  const TAU = Math.PI * 2, mix = (a, b, t) => a + (b - a) * t, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), soft = (v, l) => l * Math.tanh(v / l);
  let seed = 77; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, bell = () => (rnd() + rnd() + rnd() - 1.5) / 1.5;
  const WIDE = 95 * Math.PI / 180, TALL = 50 * Math.PI / 180; // how far the panorama reaches each way
  const QUAD = 'attribute vec2 p;varying vec2 v;void main(){v=p;gl_Position=vec4(p,0.,1.);}';
  /* where a direction lands in the panorama. The gas creeps very slightly, so it is never a still picture */
  const LOOK = `uniform sampler2D X;uniform vec4 R;uniform float T,G;
vec3 face(vec3 d){float y=d.y*R.z+d.z*R.w,z=d.z*R.z-d.y*R.w;return vec3(d.x*R.x+z*R.y,y,z*R.x-d.x*R.y);}
vec3 look(vec3 d){d=normalize(d);vec2 a=vec2(atan(d.x,d.z)/${(2 * WIDE).toFixed(5)},asin(clamp(d.y,-1.,1.))/${(2 * TALL).toFixed(5)});
 a+=vec2(sin(a.y*23.+T*.05)+sin(a.x*31.-T*.037),cos(a.x*27.+T*.043))*.0005;a=abs(fract((a+.5)*.5)*2.-1.);a=1.-a;return texture2D(X,a).rgb*G;}`;
  const SKY = `precision highp float;varying vec2 v;uniform vec2 F;uniform vec3 B;uniform sampler2D N;${LOOK}
float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){vec3 d=normalize(face(vec3(v*F,1.)));vec3 c=look(d);
 vec3 near=vec3(exp(-7.*(1.-dot(d,vec3(0.,.32,.947)))*2.),exp(-7.*(1.-dot(d,vec3(-.46,-.29,.839)))*2.),exp(-7.*(1.-dot(d,vec3(.46,-.29,.839)))*2.));float wake=dot(near,B);vec2 n=vec2(atan(d.x,d.z)/${(2 * WIDE).toFixed(5)},asin(clamp(d.y,-1.,1.))/${(2 * TALL).toFixed(5)});c=c*(1.-.45*min(1.,wake))+texture2D(N,clamp(n+.5,0.,1.)).rgb*wake*G;c*=1.-.22*dot(v,v)*.5;gl_FragColor=vec4(c+(h(gl_FragCoord.xy)-.5)/255.,1.);}`;
  const PIC = 'precision highp float;varying vec2 v;uniform sampler2D X;uniform float G,Lo;void main(){vec4 c=texture2D(X,v*.5+.5);c.rgb=max(c.rgb-Lo,0.)/(1.-Lo);gl_FragColor=c*G;}';
  const PLACE = 'attribute vec2 p;varying vec2 v;uniform vec2 C,H;void main(){v=p;gl_Position=vec4(C+p*H,0.,1.);}';
  const BLUR = 'precision mediump float;varying vec2 v;uniform sampler2D X;uniform vec2 D;void main(){vec2 u=v*.5+.5;vec3 c=texture2D(X,u).rgb*.2;c+=(texture2D(X,u+D*1.4).rgb+texture2D(X,u-D*1.4).rgb)*.21;c+=(texture2D(X,u+D*3.3).rgb+texture2D(X,u-D*3.3).rgb)*.13;c+=(texture2D(X,u+D*5.3).rgb+texture2D(X,u-D*5.3).rgb)*.06;gl_FragColor=vec4(c,1.);}';
  /* stars. Far ones sit on the sky; near ones fill a box you drift through (m.w is 1), so they slide past the rest */
  const SV = `attribute vec3 p;attribute vec3 c;attribute vec4 m;uniform vec2 F;uniform vec4 R;uniform vec3 Go;uniform float T,Px,Al,Mn;varying vec4 k;varying float big;
void main(){vec3 d=p;float a=1.,s=m.x;if(m.w>.5){d=(fract(p-Go)-.5)*2.;}
 float x=d.x*R.x-d.z*R.y,z=d.z*R.x+d.x*R.y,y=d.y*R.z-z*R.w;z=z*R.z+d.y*R.w;
 if(m.w>.5){float l=length(d);a=smoothstep(.05,.22,z)*(1.-smoothstep(.62,1.,l));s=m.x*min(3.2,.42/max(z,.05));}
 if(z<.02){gl_Position=vec4(9.,9.,0.,1.);gl_PointSize=1.;k=vec4(0.);big=0.;return;}
 gl_Position=vec4(x/z/F.x,y/z/F.y,0.,1.);float tw=1.-Mn*m.z*(.5+.5*sin(T*(1.1+m.y*3.)+m.y*90.))*(.6+.4*sin(T*.7+m.y*40.));
 float z1=s*Px;gl_PointSize=max(1.6,z1);big=step(9.,m.x);k=vec4(c*tw,Al*a*min(1.,z1*z1/2.56));}`;
  const SF = `precision highp float;varying vec4 k;varying float big;void main(){vec2 d=(gl_PointCoord-.5)*2.;float r=length(d);if(r>1.)discard;vec3 c;
 if(big<.5){float a=exp(-r*r*3.6)*(1.-r*r);c=k.rgb*a;}
 else{float a=exp(-r*r*900.)*1.6+.020/(r*r*46.+.045)*(1.-r)*(1.-r);float s=0.;for(int i=0;i<3;i++){float t=float(i)*1.0472+.5236;vec2 q=vec2(d.x*cos(t)+d.y*sin(t),d.y*cos(t)-d.x*sin(t));s+=exp(-abs(q.y)*150.)*pow(max(0.,1.-abs(q.x)),3.5);}
  c=k.rgb*(a+s*.5)+vec3(1.)*(exp(-r*r*1500.)+s*s*.12);}
 gl_FragColor=vec4(c*k.a,1.);}`;
  const tint = () => { const w = rnd(); return w < 0.13 ? [1, 0.72, 0.52] : w < 0.3 ? [1, 0.88, 0.74] : w < 0.62 ? [0.70, 0.81, 1] : [0.96, 0.97, 1]; };
  const SHARE = matchMedia('(pointer:coarse)').matches && Math.min(screen.width, screen.height) < 600 ? 0.6 : 1;
  function field() {
    const o = [], add = (d, c, l, size, tw, near = 0) => o.push(d[0], d[1], d[2], c[0] * l, c[1] * l, c[2] * l, size, rnd(), tw, near);
    const at = (yaw, pit) => [Math.sin(yaw) * Math.cos(pit), Math.sin(pit), Math.cos(yaw) * Math.cos(pit)];
    for (let i = 0; i < 3600 * SHARE; i++) { const e = rnd() ** 7; add(at((rnd() - 0.5) * 2 * WIDE, (rnd() - 0.5) * 2 * TALL), tint(), 0.34 + rnd() * 0.4 + e * 0.8, 1.5 + rnd() * 0.7 + e * 3.6, 0.15 + rnd() * 0.45); }
    for (let i = 0; i < 40; i++) add(at((i + rnd()) / 40 * 2 * WIDE - WIDE, bell() * TALL * 0.95), tint(), 0.55 + rnd() * 0.5, 34 + rnd() ** 3 * 120, 0.12); // a few are bright enough to flare in the lens
    for (let i = 0; i < 1500 * SHARE; i++) add([rnd(), rnd(), rnd()], tint(), 0.5 + rnd() * 0.5, 1.5 + rnd() ** 4 * 2.2, 0.1, 1);
    return new Float32Array(o);
  }

  window.Cosmos = function (canvas) {
    const gl = canvas.getContext('webgl', { alpha: false, antialias: false, powerPreference: 'high-performance' }); if (!gl) return null;
    const make = (vs, fs) => { const p = gl.createProgram(); [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(([t, src]) => { const s = gl.createShader(t); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); gl.attachShader(p, s); }); ['p', 'c', 'm'].forEach((n, i) => gl.bindAttribLocation(p, i, n)); gl.linkProgram(p); const u = {}; for (let i = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i--;) { const n = gl.getActiveUniform(p, i).name; u[n] = gl.getUniformLocation(p, n); } return { p, u }; };
    let quality = 1, slow = 0, frames = 0, P, stars, quad, pano = null, dream = null, seen = 0, blur = null, w = 0, h = 0, dpr = 1, lost = false, drift = 0, pic = null, pic2 = null; const far = field();
    const texture = () => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([a, b]) => gl.texParameteri(gl.TEXTURE_2D, a, b)); return t; };
    const target = (W, H) => { const t = texture(), f = gl.createFramebuffer(); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, W, H, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); return { t, f, W, H }; };
    const drop = (t) => { if (t) { gl.deleteTexture(t.t); gl.deleteFramebuffer(t.f); } };
    const upload = (im) => { let t = texture(); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); try { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, im); } catch (e) { t = null; console.warn('The sky picture could not be used', e); } gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); return t; };
    const hang = () => { if (lost) return; if (pic) pano = upload(pic); if (pic2) dream = upload(pic2); };
    const boot = () => { P = { sky: make(QUAD, SKY), pic: make(PLACE, PIC), blur: make(QUAD, BLUR), star: make(SV, SF) }; quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); stars = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, stars); gl.bufferData(gl.ARRAY_BUFFER, far, gl.STATIC_DRAW); blur = null; hang(); };
    try { boot(); } catch (e) { console.warn('Space falls back to plain drawing', e); return null; }
    canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); lost = true; }); canvas.addEventListener('webglcontextrestored', () => { lost = false; pano = dream = null; boot(); size(w, h, dpr); });
    // the picture is a script, not a file of its own, so a sandboxed page may still hand it to the graphics chip
    const fetchPic = (src, key, then) => { const load = document.createElement('script'); load.src = src; load.onload = () => { const im = new Image(), go = () => { const cap = gl.getParameter(gl.MAX_TEXTURE_SIZE); let p = im; if (im.width > cap) { p = document.createElement('canvas'); p.width = cap; p.height = cap / 2; p.getContext('2d').drawImage(im, 0, 0, cap, cap / 2); } then(p); }; im.src = window[key]; window[key] = null; (im.decode ? im.decode() : new Promise((ok) => { im.onload = ok; })).then(go, () => { im.onload = go; if (im.complete && im.width) go(); }); }; document.head.append(load); };
    fetchPic('panorama.js', 'PANORAMA', (p) => { pic = p; hang(); fetchPic('dream.js', 'DREAM', (q) => { pic2 = q; if (!lost) dream = upload(q); }); }); // the colours come second: nothing waits for them

    const onto = (to) => { gl.bindFramebuffer(gl.FRAMEBUFFER, to ? to.f : null); gl.viewport(0, 0, to ? to.W : canvas.width, to ? to.H : canvas.height); };
    const full = (prog, to) => { onto(to); gl.useProgram(prog.p); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.enableVertexAttribArray(0); gl.disableVertexAttribArray(1); gl.disableVertexAttribArray(2); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); };
    const go = () => gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    const size = (W, H, D) => { w = W; h = H; dpr = D; canvas.width = W * D; canvas.height = H * D; if (blur) blur.forEach(drop); const bw = Math.max(2, Math.ceil(W * D / 4)), bh = Math.max(2, Math.ceil(H * D / 4)); blur = [target(bw, bh), target(bw, bh)]; };
    return {
      size, count: far.length / 10,
      // how the sky is being looked at: angles, and the length in pixels that one unit of slope covers
      aim(o) {
        const f = Math.max(o.wide * 244, h * 0.64, w * 0.5) * Math.exp(clamp(o.zoom, -0.3, 2.5) * 0.1), rx = Math.atan(w / 2 / f), ry = Math.atan(h / 2 / f), per = o.rate / f; // wide: how the whole view is framed, so each cloud sits behind its own subject on any screen. rate: how many pixels the sky moves for one unit of travel, always less than the symbols do
        const yaw = soft(Math.atan((w / 2 - o.mid[0]) / f) + o.eye.x * per + o.sway[0] * 0.02, Math.max(0.1, WIDE - rx - 0.03)), pitch = soft(Math.atan((o.mid[1] - h / 2) / f) * 0.8 - (o.eye.y - 3) * per - o.sway[1] * 0.015, Math.max(0.05, TALL - ry - 0.02)); return { yaw, pitch, f };
      },
      draw(o) { // o: { dt, cam, zoom, time, calm, aim, sky, boost }
        if (lost || !blur) return; slow = slow * 0.95 + o.dt * 0.05; if (++frames > 90 && slow > (quality > 0.6 ? 26 : 40) && quality > 0.3) { quality *= 0.7; frames = 0; if (dpr > 1.3) size(w, h, 1.3); } // a slower device gets a coarser sky, not a slower pen
        const { yaw, pitch, f } = o.aim, F = [w / 2 / f, h / 2 / f], R = [Math.cos(yaw), Math.sin(yaw), Math.cos(pitch), Math.sin(pitch)], time = o.calm ? 8 : o.time; if (pano) seen = Math.min(1, seen + o.dt / 900); drift += o.calm ? 0 : o.dt * 0.000006; const G = o.sky * seen * seen * (3 - 2 * seen);
        const see = (u) => { gl.bindTexture(gl.TEXTURE_2D, pano); gl.uniform2f(u.F, ...F); gl.uniform4f(u.R, ...R); gl.uniform1f(u.T, time); gl.uniform1f(u.G, G); };
        gl.disable(gl.BLEND);
        onto(null); gl.clearColor(0.004, 0.005, 0.012, 1); gl.clear(gl.COLOR_BUFFER_BIT); if (pano) { full(P.sky, null); see(P.sky.u); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, dream || pano); gl.activeTexture(gl.TEXTURE0); gl.uniform1i(P.sky.u.N, 1); gl.uniform3f(P.sky.u.B, ...(dream ? o.boost : [0, 0, 0])); go(); }
        gl.enable(gl.BLEND); const dots = (to, al) => { onto(to); gl.blendFunc(gl.ONE, gl.ONE); const u = P.star.u; gl.useProgram(P.star.p); gl.bindBuffer(gl.ARRAY_BUFFER, stars); [[3, 0], [3, 12], [4, 24]].forEach(([n, at], i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, gl.FLOAT, false, 40, at); }); gl.uniform2f(u.F, ...F); gl.uniform4f(u.R, ...R); gl.uniform3f(u.Go, o.cam.x * 0.0006, -o.cam.y * 0.0006, drift % 1 + o.zoom * 0.2); gl.uniform1f(u.T, time); gl.uniform1f(u.Px, to ? dpr / 4 * 1.6 : dpr); gl.uniform1f(u.Al, al); gl.uniform1f(u.Mn, o.calm ? 0 : 1); gl.drawArrays(gl.POINTS, 0, far.length / 10); };
        dots(null, o.sky);
        const [a, b] = blur; onto(a); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); dots(a, o.sky * 0.5); gl.disable(gl.BLEND);
        for (const r of [1, 2.4]) { full(P.blur, b); gl.bindTexture(gl.TEXTURE_2D, a.t); gl.uniform2f(P.blur.u.D, r / a.W, 0); go(); full(P.blur, a); gl.bindTexture(gl.TEXTURE_2D, b.t); gl.uniform2f(P.blur.u.D, 0, r / a.H); go(); }
        gl.enable(gl.BLEND); full(P.pic, null); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_COLOR); gl.bindTexture(gl.TEXTURE_2D, a.t); gl.uniform2f(P.pic.u.C, 0, 0); gl.uniform2f(P.pic.u.H, 1, 1); gl.uniform1f(P.pic.u.G, 0.6); gl.uniform1f(P.pic.u.Lo, 0); go();
      }
    };
  };
})();
