/* The chequered flag: one sheet of cloth drawn on the graphics card, pulled once across the screen.
   half() runs when the screen is covered. With no WebGL or with reduced motion it is skipped. */
window.FLAG = (half) => {
  const c = document.getElementById('flag'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, g = !calm && c.getContext('webgl', { premultipliedAlpha: true, alpha: true });
  if (!g) { half(); return; }
  const V = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
  const F = `precision highp float;uniform vec2 r;uniform float t;
    float h(vec2 p){return sin(p.x*3.1-t*7.+p.y*1.1)*.5+sin(p.x*5.3-t*9.5-p.y*2.3)*.24+sin(p.y*4.1+p.x*1.7-t*4.)*.16;}
    void main(){vec2 u=gl_FragCoord.xy/r.y;float a=r.x/r.y,w=h(u);vec2 e=vec2(.004,0.);float dx=(h(u+e.xy)-w)/e.x,dy=(h(u+e.yx)-w)/e.x;
      float lead=-.35+t*(a+.7)*1.55,tail=-.5+(t-.62)*(a+.9)*2.6;float x=u.x+w*.07;
      float m=smoothstep(lead,lead-.012,x)*smoothstep(tail-.012,tail,x);
      vec2 q=vec2(u.x+w*.045,u.y+w*.03+.02*u.x);vec2 k=q*5.;vec2 fw=vec2(6./r.y*5.*.35);vec2 s=smoothstep(-fw,fw,sin(k*3.14159));float ch=s.x*(1.-s.y)+s.y*(1.-s.x);
      vec3 n=normalize(vec3(-dx*.24,-dy*.24,1.)),l=normalize(vec3(-.55,.6,.75));float d=max(0.,dot(n,l)),sp=pow(max(0.,dot(reflect(-l,n),vec3(0.,0.,1.))),18.);
      vec3 col=mix(vec3(.018,.019,.022),vec3(.86,.86,.84),ch)*(.10+1.12*d*d)+sp*.14;gl_FragColor=vec4(col*m,m);}`;
  const sh = (k, s) => { const o = g.createShader(k); g.shaderSource(o, s); g.compileShader(o); return o; }, P = g.createProgram();
  g.attachShader(P, sh(g.VERTEX_SHADER, V)); g.attachShader(P, sh(g.FRAGMENT_SHADER, F)); g.linkProgram(P); if (!g.getProgramParameter(P, g.LINK_STATUS)) { half(); return; }
  g.useProgram(P); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); g.enableVertexAttribArray(0); g.bindAttribLocation(P, 0, 'p'); g.vertexAttribPointer(g.getAttribLocation(P, 'p'), 2, g.FLOAT, false, 0, 0);
  const k = Math.min(1.5, devicePixelRatio || 1); c.width = innerWidth * k; c.height = innerHeight * k; c.hidden = false; g.viewport(0, 0, c.width, c.height); g.uniform2f(g.getUniformLocation(P, 'r'), c.width, c.height);
  const ut = g.getUniformLocation(P, 't'), t0 = performance.now(), D = 1900; let done = false;
  const go = (n) => { const t = Math.min(1, (n - t0) / D) * 1.25; g.uniform1f(ut, t); g.drawArrays(g.TRIANGLES, 0, 3); if (t > 0.8 && !done) { done = true; half(); } if (t < 1.25) requestAnimationFrame(go); else c.hidden = true; };
  requestAnimationFrame(go);
};
