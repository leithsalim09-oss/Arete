/* The star map. Every topic is a star in one sky, and each subject is a constellation (figures.js) made of light (cosmos.js). Drag looks
   round, scroll or pinch flies in. A camera flies over them. Choosing a topic flies into its star, where its pages are. */
(function () {
  const TAU = Math.PI * 2, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), mix = (a, b, t) => a + (b - a) * t, frac = (v) => v - Math.floor(v);
  const bez = (p, t) => { const u = 1 - t; return [0, 1].map((i) => u * u * u * p[i] + 3 * u * u * t * p[i + 2] + 3 * u * t * t * p[i + 4] + t * t * t * p[i + 6]); };
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const HOME = { maths: [0, -52], cs: [-84, 58], econ: [84, 58] }, TINT = { maths: ['#2f6bff', '#7a3cff', '#b9d3ff'], cs: ['#ff3d55', '#b026ff', '#ffc2b8'], econ: ['#ff9a1f', '#ff3f6e', '#ffe2a6'] }, STRETCH = 0.92;

  /* ---------- pictures made once ---------- */
  const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const blend = (h, t) => `rgb(${rgb(h).map((v) => Math.round(v + (250 - v) * t)).join()})`; // towards white
  function cloud(a, b) { // a drift of gas in two colours
    const N = 220, c = document.createElement('canvas'); c.width = c.height = N; const x = c.getContext('2d'), d = x.createImageData(N, N), g = Array.from({ length: 4096 }, rnd), A = rgb(a), B = rgb(b);
    const at = (i, j) => g[((i & 63) << 6) | (j & 63)], soft = (t) => t * t * (3 - 2 * t), noise = (u, v) => { const i = Math.floor(u), j = Math.floor(v), s = soft(u - i), t = soft(v - j); return mix(mix(at(i, j), at(i + 1, j), s), mix(at(i, j + 1), at(i + 1, j + 1), s), t); };
    const fbm = (u, v) => { let n = 0, k = 0.5; for (let o = 0; o < 5; o++) { n += noise(u, v) * k; u = u * 2.03 + 11; v = v * 2.03 + 7; k /= 2; } return n; };
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const u = i / N * 2 - 1, v = j / N * 2 - 1, w = fbm(u * 2 + 9, v * 2 + 3), n = fbm(u * 2.4 + w * 2.6 + 20, v * 2.4 + w * 2.2 + 31), r = Math.hypot(u, v), f = clamp(1 - r, 0, 1) ** 1.3, q = clamp((n - 0.34) * 2.6, 0, 1) ** 1.5, m = clamp((w - 0.3) * 2.4, 0, 1), o = (j * N + i) * 4;
      for (let k = 0; k < 3; k++) d.data[o + k] = mix(A[k], B[k], m) + q * 40; d.data[o + 3] = clamp(f * q * 205 + (rnd() - 0.5) * 5 * f, 0, 255);
    }
    x.putImageData(d, 0, 0); return c;
  }
  // el: the stars. gas: the clouds behind. on: { pick(id), subject(sid), count(id) -> { n, got, age }, room() -> free rectangle, tethers() -> points }
  window.Sky = function (el, gas, on) {
    const x = el.getContext('2d'), deepSky = window.Cosmos && Cosmos(gas), gx = deepSky ? null : gas.getContext('2d'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const dust = Array.from({ length: deepSky ? 90 : 460 }, () => ({ x: rnd(), y: rnd(), z: rnd(), s: 0.5 + rnd() ** 4 * 1.5, h: rnd(), f: rnd() * 9 })), art = {}, wide = new Map();
    SUBJECTS.forEach((s) => { const t = TINT[s.id] || TINT.maths; art[s.id] = { gas: deepSky ? null : cloud(...t), point: starlight(s.color, 0, 0.15), star: starlight(s.color, 1, 0.45), hot: starlight(s.color, 1, 1), white: starlight('#fff1ea', 1, 1) }; });
    const stars = [], links = [], groups = [], wires = [], arts = [], text = [];
    SUBJECTS.forEach((s) => {
      const fig = Figure(s), at = fig.at, letters = (fig.text || []).map((q) => ({ t: q.t, sid: s.id, color: s.color, x: HOME[s.id][0] + q.p[0] - 50, y: HOME[s.id][1] + (q.p[1] - 50) * STRETCH, z: q.p[2] })); text.push(...letters); const h = HOME[s.id] || [0, 0], mine = s.topics.map((t) => { const p = at.get(t.id); return { ...t, sid: s.id, color: s.color, x: h[0] + p[0] - 50, y: h[1] + (p[1] - 50) * STRETCH, z: p[2], side: fig.side && fig.side.has(t.id) ? [Math.sign(Math.abs(p[0] - 50) < 12 ? 0 : p[0] - 50) * fig.side.get(t.id), Math.sign(p[1] - 50) * fig.side.get(t.id)] : null, c: { n: 0, got: 0, age: 0 }, ph: rnd() * 9, near: 0 }; });
      stars.push(...mine); const by = (n) => mine.filter((m) => m.group === n);
      const id = new Map(mine.map((m) => [m.id, m])), put = (p) => ({ x: h[0] + p[0] - 50, y: h[1] + (p[1] - 50) * STRETCH, z: p[2], sid: s.id }); fig.links.forEach(([a, b], i) => links.push([id.get(a), id.get(b), i / fig.links.length]));
      wires.push(...[...fig.wires].map(([k, p]) => ({ s: id.get(k), p: p.map(put) }))); arts.push(...fig.art.map((l) => ({ sid: s.id, color: s.id === 'cs' ? '#e8414e' : s.color, a: l.a, p: l.p.map(put), w: l.w || 1, flat: l.flat, fill: l.fill && l.fill.map((o) => o.map(put)) })));
      [...new Set(mine.map((m) => m.group))].forEach((g) => { const m = by(g); groups.push({ name: g, sid: s.id, star: m[m.length >> 1] }); });
    });
    const star = (id) => stars.find((s) => s.id === id);

    let spot = null, w = 0, h = 0, dpr = 1, cam = { x: 0, y: 0, k: 1 }, fly = null, sid = null, focus = null, deep = 0, over = null, match = null, live = false, raf = 0, last = 0, born = 0, comet = null, nextComet = 5000, form = 1500, first = true, gasKey = '', vx = 0, vy = 0;
    const room = () => { const r = on.room(); return { cx: (r.l + r.r) / 2, cy: (r.t + r.b) / 2, w: r.r - r.l, h: r.b - r.t }; };
    // where the camera should be to see one subject, or all of them
    const view = (id) => { const r = room(), all = !id, bw = all ? 272 : 112, bh = all ? 214 : 100, k = Math.min(r.w / bw, r.h / bh), c = all ? [0, 3] : HOME[id]; return { x: c[0] + (w / 2 - r.cx) / k, y: c[1] + (h / 2 - r.cy) / k, k }; };
    const inside = (s, at) => { const k = view(s.sid).k * 7; return { x: s.x + (w / 2 - at[0]) / k, y: s.y + (h / 2 - at[1]) / k, k }; };
    const go = (to, ms) => { vx = vy = slack = 0; glide = null; if (calm || !ms || !live) { cam = { ...to }; fly = null; } else { const far = Math.hypot(to.x - cam.x, to.y - cam.y) * Math.min(to.k, cam.k) / Math.max(1, w); fly = { a: { ...cam }, b: to, t: performance.now(), ms, dip: clamp(far * 0.9, 0, spot ? 2 : 1.1) }; } ask(); };
    // each symbol leans a little with where you stand; tilt is how far, and it stills as you go inside a star
    let tilt = {}, pointer = null, mouse = [0, 0], ease = [0, 0]; const FAR = 330, glow = {}, boost = { maths: 0, cs: 0, econ: 0 }, ss1 = (t) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
    SUBJECTS.forEach((s) => { glow[s.id] = 1; });
    const P = (s) => { const t = s.sid && tilt[s.sid]; if (!t) return [w / 2 + (s.x - cam.x) * cam.k, h / 2 + (s.y - cam.y) * cam.k]; const c = HOME[s.sid], X = s.x - c[0], Y = s.y - c[1], Z = s.z || 0, a = X * t[0] + Z * t[1], b = Z * t[0] - X * t[1], y = Y * t[2] - b * t[3], z = Y * t[3] + b * t[2], f = 1 / Math.max(0.2, 1 - z / t[4]); return [w / 2 + (c[0] + a * f - cam.x) * cam.k, h / 2 + (c[1] + y * f - cam.y) * cam.k]; };

    const draw = (time) => {
      raf = 0; if (!w || !live) return; const dt = Math.min(50, time - last || 16); last = time; Bodies.pace(dt);
      // the page can start with no width (a panel still opening): never let a bad number stay in the view
      const sound = (l) => l.every(Number.isFinite); if (!sound([cam.x, cam.y, cam.k]) || cam.k <= 0) { fly = null; vx = vy = 0; cam = spot ? spot() : focus ? inside(star(focus), on.anchor()) : view(sid); } if (!sound(ease) || !sound(mouse)) ease = [0, 0], mouse = [0, 0]; if (!sound([vx, vy, slack])) vx = vy = slack = 0; if (glide && !sound([glide.k, glide.wx, glide.wy])) glide = null;
      // when the free space changes shape (the list sliding in or out), the view glides to fit it
      const now = room(), wk = view(null).k; if (space && (space.cx !== now.cx || space.cy !== now.cy || space.k !== wk)) { if (!fly && !focus && !spot) { const x1 = cam.x - (w / 2 - space.cx) / cam.k, y1 = cam.y - (h / 2 - space.cy) / cam.k; if (glide) glide = null; look(x1, y1, cam.k * wk / space.k); ask(); } } space = { ...now, k: wk };
      const k0 = cam.k;
      if (fly) {
        const t = clamp((time - fly.t) / fly.ms, 0, 1), e = t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2, { a, b } = fly, k = Math.exp(mix(Math.log(a.k), Math.log(b.k), e) - fly.dip * Math.sin(Math.PI * e));
        // travel faster while zoomed out, so the target stays put on screen as it grows
        const q = Math.abs(b.k / a.k - 1) < 0.01 ? e : (1 / a.k - 1 / Math.exp(mix(Math.log(a.k), Math.log(b.k), e))) / (1 / a.k - 1 / b.k); cam = { x: mix(a.x, b.x, q), y: mix(a.y, b.y, q), k }; if (t >= 1) { cam = { ...b }; fly = null; }
      } else if (!focus && !spot) move(dt);
      deep = focus ? Math.min(1, deep + dt / 700) : Math.max(0, deep - dt / 450); if (calm) deep = focus ? 1 : 0;
      const open = calm ? 1 : clamp((time - born - form * 0.45) / 1500, 0, 1), base = view(sid).k, rel = cam.k / view('maths').k, rush = Math.log(cam.k / k0);

      /* clouds, on their own small canvas, only when the camera has moved */
      const key = [cam.x.toFixed(2), cam.y.toFixed(2), cam.k.toFixed(3), w, h].join(); if (gx && key !== gasKey) {
        gasKey = key; const g = 1 / 3; gx.setTransform(1, 0, 0, 1, 0, 0); gx.clearRect(0, 0, gas.width, gas.height); gx.globalCompositeOperation = 'lighter'; gx.setTransform(g, 0, 0, g, 0, 0);
        SUBJECTS.forEach((s) => { const c = HOME[s.id], d = 0.82, X = w / 2 + (c[0] - cam.x) * cam.k * d, Y = h / 2 + (c[1] - cam.y) * cam.k * d, r = Math.min(95 * cam.k, 95 * view('maths').k * 2.6); gx.globalAlpha = 0.5; gx.drawImage(art[s.id].gas, X - r * 1.25, Y - r, r * 2.5, r * 2); });
        const deepIn = clamp(Math.log(cam.k / (view(null).k * 6)), 0, 1); if (deepIn) { const m = Math.max(w, h), u = (cam.x % 40) * 6, v = (cam.y % 40) * 6; gx.globalAlpha = 0.3 * deepIn; gx.drawImage(art.maths.gas, -m * 0.35 - u, -m * 0.5 - v, m * 1.3, m * 1.05); gx.globalAlpha = 0.24 * deepIn; gx.drawImage(art.cs.gas, w - m * 0.75 - u, h - m * 0.55 - v, m * 1.2, m * 0.95); } // far out by the planets there is a haze of its own
      }

      x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, w, h);
      /* loose stars at every depth: zooming in flies through them */
      const trip = Math.log(cam.k) * 0.42;
      dust.forEach((d) => {
        const z = frac(d.z - trip), near = 1 / (0.28 + z * 1.1), px = (frac(d.x - cam.x * 0.0011) - 0.5) * 1.25 * near, py = (frac(d.y - cam.y * 0.0011) - 0.5) * 1.25 * near, X = w / 2 + px * w * 0.62, Y = h / 2 + py * h * 0.62; if (X < -4 || Y < -4 || X > w + 4 || Y > h + 4) return;
        const a = Math.min(1, z * 6, (1 - z) * 6) * (0.2 + 0.5 * d.s / 2) * (calm ? 1 : 0.75 + 0.25 * Math.sin(time * 0.0012 + d.f)), r = d.s * (0.45 + near * 0.28); x.globalAlpha = a; x.fillStyle = x.strokeStyle = d.h > 0.86 ? '#f7d6cf' : d.h < 0.2 ? '#a9c2ff' : '#fff';
        if (fly && Math.abs(rush) > 0.012) { x.lineWidth = r; x.beginPath(); x.moveTo(X, Y); x.lineTo(X + (X - w / 2) * rush * 1.1, Y + (Y - h / 2) * rush * 1.1); x.stroke(); } else x.fillRect(X - r / 2, Y - r / 2, r, r);
      });
      if (comet) { const q = (time - comet.t) / 900; if (q > 1) comet = null; else { const X = comet.x + comet.dx * q, Y = comet.y + comet.dy * q, g = x.createLinearGradient(X, Y, X - comet.dx * 0.28, Y - comet.dy * 0.28); g.addColorStop(0, '#ffffff'); g.addColorStop(1, '#ffffff00'); x.globalAlpha = Math.sin(q * Math.PI); x.strokeStyle = g; x.lineWidth = 1.6; x.beginPath(); x.moveTo(X, Y); x.lineTo(X - comet.dx * 0.28, Y - comet.dy * 0.28); x.stroke(); } }
      else if (!calm && time > nextComet) { nextComet = time + 9000 + rnd() * 12000; const a = 0.35 + rnd() * 0.5; comet = { t: time, x: w * rnd() * 0.7, y: h * rnd() * 0.4, dx: Math.cos(a) * w * 0.45, dy: Math.sin(a) * w * 0.45 }; }

      ease = ease.map((v, i) => v + (mouse[i] - v) * Math.min(1, dt / 400)); const eye = middle(), whole = view(null);
      SUBJECTS.forEach((s, i) => { const f = calm ? 0 : 1 - deep, lean = (v) => 0.28 * Math.tanh(v * 0.02), A1 = (0.09 * Math.sin(time * 0.00034 + i * 2.1) + ease[0] * 0.07 + lean(HOME[s.id][0] - eye.x)) * f, B1 = (0.05 * Math.sin(time * 0.00027 + i) - ease[1] * 0.05 - lean(HOME[s.id][1] - eye.y) * 0.6) * f; tilt[s.id] = [Math.cos(A1), Math.sin(A1), Math.cos(B1), Math.sin(B1), FAR / Math.max(0.001, 1 - deep)]; glow[s.id] += ((sid && sid !== s.id ? 0.5 : 1) - glow[s.id]) * Math.min(1, dt / 220); });
      if (deepSky) { // one scene, as an eye would see it: the sky is far off, so it moves less than the symbols in front
        const r = room(), T = time / 1000;
        // hidden in the dark: point at a subject and its own colour slowly wakes behind it
        SUBJECTS.forEach((s) => { const c = P({ x: HOME[s.id][0], y: HOME[s.id][1] }), on1 = pointer && Math.hypot(pointer[0] - c[0], pointer[1] - c[1]) < 52 * cam.k; boost[s.id] += ((sid ? (sid === s.id ? 0.25 : 0) : on1 ? 0.7 : 0) - boost[s.id]) * (calm ? 1 : Math.min(1, dt / 900)); });
        deepSky.draw({ dt, cam: eye, time: T, calm, zoom: Math.log(cam.k / whole.k), aim: deepSky.aim({ eye, zoom: Math.log(cam.k / whole.k), rate: view('maths').k * mix(0.3, 0.44, ss1(Math.log(cam.k / whole.k) / 0.85)), wide: whole.k, mid: [r.cx, r.cy], sway: ease }), boost: [boost.maths, boost.cs, boost.econ], sky: 0.92 * (1 - deep * 0.45) * (match ? 0.7 : 1) * clamp((time - born) / 700, 0.25, 1) });
      }
      const fade = 1 - deep, dim = (s) => (match && !match.has(s.id) ? 0.13 : 1) * (focus === s.id ? 1 : 1 - deep * 0.86), other = (id) => glow[id];
      stars.forEach((s) => { s.at = P(s); s.see = s.at[0] > -90 && s.at[0] < w + 90 && s.at[1] > -90 && s.at[1] < h + 90; const t = over === s.id ? 1 : 0; s.near += (t - s.near) * Math.min(1, dt / 90); });
      /* the symbol itself, in fine lines of light, with a pulse running along it */
      x.globalCompositeOperation = 'lighter'; x.lineJoin = x.lineCap = 'round'; const wide1 = clamp(rel * 1.3, 0.8, 1.7), quiet = (1 - deep * 0.9) * (match ? 0.35 : 1), trace = (p, upto = 1) => { const n = Math.max(2, Math.ceil(p.length * upto)); x.beginPath(); for (let i = 0; i < n && i < p.length; i++) { const q = P(p[i]); if (i) x.lineTo(q[0], q[1]); else x.moveTo(q[0], q[1]); } x.stroke(); };
      const near1 = (id) => { const c = P({ x: HOME[id][0], y: HOME[id][1] }), r = 75 * cam.k; return c[0] > -r && c[0] < w + r && c[1] > -r && c[1] < h + r; }, seenFig = {}; SUBJECTS.forEach((s) => { seenFig[s.id] = near1(s.id); });
      const shade = (p, t, a, k, k0 = k) => { x.globalCompositeOperation = 'source-over'; x.strokeStyle = '#04060c'; for (const [z, q] of [[11, 0.10], [5.5, 0.20]]) { x.globalAlpha = a * q; x.lineWidth = k - k0 + k0 * z; trace(p, t); } x.globalCompositeOperation = 'lighter'; }; // a little dark round each line, so it still reads over a bright cloud
      const beam = (p, t, color, a, k, k0 = k) => { shade(p, t, a, k, k0); x.strokeStyle = color; for (const [z, q] of [[9, 0.07], [3.6, 0.2]]) { x.globalAlpha = a * q; x.lineWidth = k - k0 + k0 * z; trace(p, t); } x.globalAlpha = a * 0.95; x.lineWidth = k; trace(p, t); x.globalAlpha = a * 0.5; x.strokeStyle = '#fff'; x.lineWidth = k * 0.5; trace(p, t); };
      x.globalCompositeOperation = 'source-over'; SUBJECTS.forEach((s) => { if (!seenFig[s.id]) return; const c = P({ x: HOME[s.id][0], y: HOME[s.id][1] }), r = 66 * cam.k, g = x.createRadialGradient(c[0], c[1], 0, c[0], c[1], r); for (const [t, q] of [[0, 0.32], [0.55, 0.26], [0.8, 0.1], [1, 0]]) g.addColorStop(t, `rgba(3,5,10,${q})`); x.globalAlpha = open * fade; x.fillStyle = g; x.fillRect(c[0] - r, c[1] - r, r * 2, r * 2); }); x.globalCompositeOperation = 'lighter'; // the sky is quieter behind each symbol
      const solid = (l, a) => { // a filled shape: pale at the top, the subject's own colour at the foot, with a soft light round it
        let lo = 1e9, hi = -1e9; x.beginPath(); l.fill.forEach((o) => { o.forEach((v, i) => { const q = P(v); lo = Math.min(lo, q[1]); hi = Math.max(hi, q[1]); if (i) x.lineTo(q[0], q[1]); else x.moveTo(q[0], q[1]); }); x.closePath(); });
        x.globalCompositeOperation = 'source-over'; x.strokeStyle = '#04060c'; x.globalAlpha = a * 0.18; x.lineWidth = wide1 * 7; x.stroke(); x.globalCompositeOperation = 'lighter'; x.strokeStyle = l.color; x.globalAlpha = a * 0.12; x.lineWidth = wide1 * 9; x.stroke(); x.globalAlpha = a * 0.16; x.lineWidth = wide1 * 4; x.stroke();
        const g = x.createLinearGradient(0, lo, 0, hi); g.addColorStop(0, '#fdf6f0'); g.addColorStop(0.5, blend(l.color, 0.45)); g.addColorStop(1, l.color); x.globalCompositeOperation = 'source-over'; x.fillStyle = l.flat ? blend(l.color, 0.35) : g; x.globalAlpha = a * 0.96; x.fill('evenodd'); x.globalCompositeOperation = 'lighter';
      };
      arts.forEach((l, i) => { if (!seenFig[l.sid]) return; const t = clamp(open * 1.6 - (i % 9) * 0.05, 0, 1); if (!t) return; const a = l.a * quiet * other(l.sid); if (l.fill) { solid(l, a * t); return; } if (l.a < 0.8) { x.globalAlpha = a; x.strokeStyle = l.color; x.lineWidth = wide1 * l.w; trace(l.p, t); return; } beam(l.p, t, l.color, a, wide1 * l.w, wide1 * Math.min(1, l.w)); if (!calm && l.p.length > 20) { const u = frac(time / 8000 + i * 0.37), m = l.p.length, j = Math.floor(u * m), cut = l.p.slice(j, j + Math.max(2, Math.ceil(m * 0.06))); if (cut.length > 1) { x.globalAlpha = 0.9 * quiet * other(l.sid) * Math.sin(u * Math.PI); x.strokeStyle = '#fff'; x.lineWidth = wide1 * 1.7; trace(cut); } } });
      if (rel > 0.3) text.forEach((q) => { const [X, Y] = P(q); const z = clamp(5.2 * cam.k, 13, 34); x.font = `italic ${z}px Instrument,serif`; x.globalAlpha = 0.9 * open * quiet * other(q.sid); x.fillStyle = '#ffe2ae'; x.fillText(q.t, X - z * 0.3, Y + z * 0.32); });
      /* lines between topics, drawn in as the sky opens */
      links.forEach(([a, b, o]) => {
        if (!a.see && !b.see) return; const t = clamp(open * 1.8 - o * 0.8, 0, 1); if (!t) return; const p = a.at, q = b.at, l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, g = Math.min(l * 0.3, 6), ux = (q[0] - p[0]) / l, uy = (q[1] - p[1]) / l, ex = p[0] + (q[0] - p[0]) * t, ey = p[1] + (q[1] - p[1]) * t;
        x.globalAlpha = 0.22 * Math.min(dim(a), dim(b)) * other(a.sid); x.strokeStyle = a.color; x.lineWidth = 1; x.beginPath(); x.moveTo(p[0] + ux * g, p[1] + uy * g); x.lineTo(ex - ux * g, ey - uy * g); x.stroke();
      });
      /* stars */
      const grow = clamp(rel, 0.42, 1.9), zoomed = (0.32 + grow * 0.73) * clamp(w / 900, 0.66, 1); let sun = null;
      stars.forEach((s) => {
        if (!s.see) return; const [X, Y] = s.at, c = s.c, a = dim(s) * other(s.sid) * clamp(open * 2.2 - s.ph / 9, 0, 1), tw = calm ? 1 : 0.84 + 0.16 * Math.sin(time * 0.0017 + s.ph * 5) * Math.sin(time * 0.0011 + s.ph * 3), A = art[s.sid], me = focus === s.id ? deep : 0, put = (im, r, al) => { x.globalAlpha = al; x.drawImage(im, X - r, Y - r, r * 2, r * 2); };
        if (me < 1) { put(A.point, (9 + s.near * 9 + (match && match.has(s.id) ? 8 : 0)) * (0.62 + grow * 0.62), a * tw * 0.9 * (1 - me)); x.fillStyle = '#fff'; x.beginPath(); x.arc(X, Y, (1.5 + s.near) * clamp(grow, 0.6, 1.5), 0, TAU); x.fill(); }
        if (me) sun = { s, X, Y, r: mix(8, on.sun ? on.sun() : Math.min(room().w, h) * 0.1 + 14, me), me };
        if (s.near > 0.05 && !me) { x.globalAlpha = a * s.near; x.strokeStyle = '#f7d6cf'; x.lineWidth = 1.5; x.beginPath(); x.arc(X, Y, 12 * (0.5 + grow * 0.55), 0, TAU); x.stroke(); }
      });
      if (sun) { // up close, the star is a sun
        const { s, X, Y, r, me } = sun, T = TINT[s.sid] || TINT.maths, q = r * Bodies.ext.sun, at = Bodies.frame([{ kind: 'sun', px: Math.min(960, q * 2 * dpr), a: s.c.got >= 0.97 ? T[2] : s.color, b: T[1], t: calm ? 5 : time / 1000 + s.ph }]); x.globalAlpha = me;
        const u = q * 2.1; x.globalAlpha = me * 0.5; x.drawImage(art[s.sid].hot, X - u, Y - u, u * 2, u * 2); x.globalAlpha = me; if (at) { x.globalCompositeOperation = 'source-over'; x.drawImage(Bodies.canvas, at[0][0] + 1, at[0][1] + 1, at[0][2] - 2, at[0][2] - 2, X - q, Y - q, q * 2, q * 2); } x.globalCompositeOperation = 'lighter';
      }
      /* threads from the open star to its pages */
      if (focus && deep > 0.35) { const s = star(focus), [X, Y] = s.at, t = clamp((deep - 0.35) / 0.65, 0, 1); on.tethers().forEach(([a, b], i) => { const cx = mix(X, a, 0.5), p = [X, Y, cx, Y, cx, b, a, b]; x.globalAlpha = 0.5 * t; x.strokeStyle = s.color; x.lineWidth = 1.2; x.beginPath(); x.moveTo(X, Y); x.bezierCurveTo(cx, Y, cx, b, a, b); x.stroke(); if (!calm) { const m = bez(p, frac(time / 3200 + i * 0.27)); x.globalAlpha = 0.9 * t; x.fillStyle = '#fff'; x.beginPath(); x.arc(m[0], m[1], 1.9, 0, TAU); x.fill(); } }); }

      x.globalCompositeOperation = 'source-over'; if (on.paint) on.paint(x, { P, cam, w, h, time, dt, dpr, deep, open, calm, all: view(null).k });

      /* names: the one under the pointer, then families; zoom in and every topic has its name */
      if (fade > 0.05) {
        const seen = w > 820 ? [[0, 70, 285, 200]] : [], size = (t, f) => { const k = f + t; let v = wide.get(k); if (!v) { x.font = f; wide.set(k, v = x.measureText(t).width); } return v; }, R = room(), free = (b) => b[0] > 4 && b[2] < w - 4 && b[1] > 74 && b[3] < h - 2 && !(R.cx + R.w / 2 < w - 60 && b[2] > R.cx + R.w / 2) && !seen.some((q) => b[0] < q[2] && b[2] > q[0] && b[1] < q[3] && b[3] > q[1]);
        const name = (t, [X, Y], gap, col, px, must, wt = 450, side = null) => { const f = `${wt} ${px}px "DM Sans",sans-serif`, l = size(t, f); x.font = f; const spots = [[X + gap, Y + px * 0.34], [X - gap - l, Y + px * 0.34], [X - l / 2, Y - gap - 2], [X - l / 2, Y + gap + px * 0.9]]; if (side) { const first = side[0] ? spots.splice(side[0] > 0 ? 0 : 1, 1) : spots.splice(side[1] < 0 ? 2 : 3, 1); spots.unshift(...first); } for (const [a, b] of spots) { const r = [a - 4, b - px, a + l + 4, b + 5]; if (free(r) || (must && a > 4 && a + l < w - 4)) { seen.push(r); if (must) { const g = x.globalAlpha; x.globalAlpha = g * 0.85; x.fillStyle = '#0a0c0d'; x.beginPath(); x.roundRect(a - 8, b - px - 4, l + 16, px + 14, 9); x.fill(); x.globalAlpha = g; } if (!must) { x.strokeStyle = '#05070ccc'; x.lineWidth = 5; x.lineJoin = 'round'; x.strokeText(t, a, b); } x.fillStyle = col; x.fillText(t, a, b); return true; } } };
        const q = 0.5 + grow * 0.55, big = over && star(over); x.globalAlpha = fade * open;
        if (big) name(on.title ? on.title(big) : big.name + (big.c.n ? ` · ${big.c.n} page${big.c.n > 1 ? 's' : ''}` : ''), big.at, 24 * q, '#fff', 15.5, true, 560);
        const far = match || spot ? 0 : clamp((0.7 - rel) / 0.12, 0, 1), close = 1 - far; if (far) SUBJECTS.forEach((s) => { const c = HOME[s.id], p = P({ x: c[0], y: c[1] - 50 }), f = `460 ${w < 560 ? 19 : 25}px Bricolage,sans-serif`, l = size(s.name, f); x.font = f; x.globalAlpha = fade * open * far; x.fillStyle = '#f6f4ef'; const top = on.top ? on.top() : 96, Y = Math.max(top, p[1] - 26); x.globalAlpha *= clamp(3.8 - (top - p[1] + 26) / 20, 0, 1); x.strokeStyle = '#04060c55'; x.lineJoin = 'round'; x.lineWidth = 7; x.strokeText(s.name, p[0] - l / 2, Y); x.fillText(s.name, p[0] - l / 2, Y); const t = on.caption ? on.caption(s.id) : '', g = '450 14px "DM Sans",sans-serif', m = size(t, g); x.font = g; x.fillStyle = '#d5d2cb'; x.lineWidth = 5; x.strokeText(t, p[0] - m / 2, Y + 20); x.fillText(t, p[0] - m / 2, Y + 20); });
        if (close) {
          const mine = (s) => (!sid || s.sid === sid || rel < 0.7) && s.see && s !== big && dim(s) > 0.5; x.globalAlpha = fade * open * close;
          if (match) stars.filter(mine).slice(0, 14).forEach((s) => name(s.name, s.at, 12, '#f6f4ef', 14.5));
          else { x.globalAlpha = 0.8 * fade * open * close; if (w > 430 || rel > 1.3) groups.filter((g) => g.star.see && (!sid || g.sid === sid)).forEach((g) => name(g.name, g.star.at, (w < 560 ? 16 : 26) * q, '#e8e4dc', 13.5, false, 450, g.star.side)); const z = clamp((rel - 1.35) / 0.35, 0, 1); if (z) { x.globalAlpha = 0.85 * z * fade; stars.filter(mine).forEach((s) => name(s.name, s.at, 12, '#d8d5cf', 14, false, 450, s.side)); } }
        }
      }
      x.globalAlpha = 1; if (!calm || fly || glide || vx || vy || pts.size || astray(...Object.values(middle())).some((v) => Math.abs(v) > 0.05)) ask();
    };
    const ask = () => { if (!raf && live) raf = requestAnimationFrame(draw); };
    const size = () => { space = null; w = el.clientWidth; h = el.clientHeight; if (!w) return; dpr = Math.min(2, devicePixelRatio || 1); el.width = w * dpr; el.height = h * dpr; if (deepSky) deepSky.size(w, h, Math.min(dpr, 2)); else { gas.width = Math.ceil(w / 3); gas.height = Math.ceil(h / 3); } gasKey = ''; };
    const settle = () => { if (spot) go(spot(), 0); else if (focus) { const a = on.anchor(); go(inside(star(focus), a), 0); } else go(view(sid), 0); };
    new ResizeObserver(() => { if (el.clientWidth && (el.clientWidth !== w || el.clientHeight !== h)) { size(); settle(); if (raf) { cancelAnimationFrame(raf); raf = 0; } draw(performance.now()); } }).observe(el);

    /* ---------- moving about: drag, pinch, wheel; a tap on a star goes in ---------- */
    // the eye is what the middle of the free space looks at, whatever the zoom
    const middle = () => { const r = room(); return { x: cam.x - (w / 2 - r.cx) / cam.k, y: cam.y - (h / 2 - r.cy) / cam.k, k: cam.k }; };
    const look = (x, y, k) => { const r = room(); cam = { x: x + (w / 2 - r.cx) / k, y: y + (h / 2 - r.cy) / k, k }; };
    // how far you may wander: the closer in, the further. slack is a little extra that a drag is allowed
    const over1 = (v, l) => v - clamp(v, -l, l), astray = (x, y, k) => { const f = Math.max(0, 1 - view(null).k / k); return [over1(x, 178 * f + slack), over1(y - 3, 128 * f + slack * 0.7)]; };
    const reach = () => [view(null).k, view('maths').k * 2.6];
    let space = null, glide = null, slack = 0; // glide: a scroll on its way to { k }, keeping the place under the pointer (X, Y) where it is
    const move = (dt) => {
      if (pts.size) return; let e = middle(); const r = room();
      if (glide) {
        const k = Math.exp(mix(Math.log(glide.k), Math.log(e.k), Math.exp(-dt / 95))), near = Math.abs(Math.log(glide.k / k)) < 0.0015, k1 = near ? glide.k : k; if (glide.k < e.k) slack *= Math.exp(-dt / 120);
        let x = glide.wx - (glide.X - r.cx) / k1, y = glide.wy - (glide.Y - r.cy) / k1; const [a, b] = astray(x, y, k1), q = 1 - Math.exp(-dt / 70); glide.wx -= a * q; glide.wy -= b * q; x -= a * q; y -= b * q; look(x, y, k1);
        if (near && Math.hypot(a, b) * k1 < 0.4) { glide = null; place(); } return;
      }
      if (vx || vy) { e.x -= vx * dt / e.k; e.y -= vy * dt / e.k; const q = Math.exp(-dt / 260); vx *= q; vy *= q; if (Math.hypot(vx, vy) < 0.012) { vx = vy = 0; place(); } }
      const [a, b] = astray(e.x, e.y, e.k); if (a || b) { const q = Math.hypot(a, b) * e.k < 0.3 ? 1 : 1 - Math.exp(-dt / 130); if (a) vx *= 0.8; if (b) vy *= 0.8; e.x -= a * q; e.y -= b * q; } look(e.x, e.y, e.k);
    };
    // once you have stopped, say which subject you are at
    const place = () => { const e = middle(), [a, b] = [view(null).k, view('maths').k], t = Math.log(e.k / a) / Math.log(b / a); let id = sid; if (t < (sid ? 0.3 : 0.5)) id = null; else { const c = SUBJECTS.map((s) => [s.id, Math.hypot(HOME[s.id][0] - e.x, HOME[s.id][1] - e.y)]).sort((p, q) => p[1] - q[1])[0]; if (c[1] < 80) id = c[0]; } if (id !== sid) { sid = id; on.subject(sid); } };
    const under = (X, Y) => ({ X, Y, wx: cam.x + (X - w / 2) / cam.k, wy: cam.y + (Y - h / 2) / cam.k });
    const scroll = (d, X, Y) => { fly = null; vx = vy = 0; const [a, b] = reach(); glide = { ...under(X, Y), k: clamp((glide ? glide.k : cam.k) * Math.exp(-d), a, b) }; ask(); };
    const near = (X, Y, reach) => { let best = null, d = reach; stars.forEach((s) => { if (!s.at || !s.see) return; const q = Math.hypot(s.at[0] - X, s.at[1] - Y); if (q < d) { d = q; best = s; } }); return best; };
    const pts = new Map(); let drag = null;
    const where = (e) => { const r = el.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
    el.addEventListener('pointerdown', (e) => { if (focus || spot) return; pts.set(e.pointerId, where(e)); try { el.setPointerCapture(e.pointerId); } catch (_) { /* lifted */ } vx = vy = 0; glide = null; if (pts.size === 1) drag = { from: where(e), moved: false, t: e.timeStamp }; else if (drag) drag.moved = true; });
    el.addEventListener('pointermove', (e) => {
      const p = where(e); if (e.pointerType !== 'touch' && w && h) pointer = p, mouse = [clamp(p[0] / w * 2 - 1, -1, 1), clamp(p[1] / h * 2 - 1, -1, 1)]; if (!pts.has(e.pointerId)) { if (e.pointerType !== 'touch' && !focus && !spot) { const s = near(...p, 26), id = s ? s.id : null; el.style.cursor = s ? 'pointer' : 'grab'; if (id !== over) { over = id; ask(); } } return; }
      const was = pts.get(e.pointerId); if (!drag) return;
      if (pts.size > 1) { // pinch: the two fingers hold on to the sky
        const o = [...pts].find(([i]) => i !== e.pointerId)[1], a = Math.hypot(was[0] - o[0], was[1] - o[1]), b = Math.hypot(p[0] - o[0], p[1] - o[1]), q = under((was[0] + o[0]) / 2, (was[1] + o[1]) / 2), [lo, hi] = reach(), k = a > 10 ? clamp(cam.k * b / a, lo * 0.9, hi) : cam.k, X = (p[0] + o[0]) / 2, Y = (p[1] + o[1]) / 2; fly = null; slack = 58; cam = { x: q.wx - (X - w / 2) / k, y: q.wy - (Y - h / 2) / k, k }; pts.set(e.pointerId, p); ask(); return;
      }
      if (!drag.moved && Math.hypot(p[0] - drag.from[0], p[1] - drag.from[1]) < 7) return;
      if (!drag.moved) { drag.moved = true; over = null; pts.set(e.pointerId, p); drag.t = e.timeStamp; return; }
      fly = null; const dt = Math.max(1, e.timeStamp - drag.t), dx = p[0] - was[0], dy = p[1] - was[1], g = Math.min(1, dt / 40); vx = mix(vx, dx / dt, g); vy = mix(vy, dy / dt, g); drag.t = e.timeStamp; pts.set(e.pointerId, p); slack = 58;
      const c = middle(), [a, b] = astray(c.x, c.y, c.k), give = (v, d) => (v * d < 0 ? 1 / (1 + Math.abs(v) * 0.04) : 1); look(c.x - dx / c.k * give(a, dx), c.y - dy / c.k * give(b, dy), c.k); el.style.cursor = 'grabbing'; ask(); // it follows your hand, and gets heavier past the edge
    });
    const lift = (e) => {
      if (!pts.delete(e.pointerId)) return; if (pts.size) return; const d = drag; drag = null; el.style.cursor = ''; if (!d) return; if (d.moved) { if (e.timeStamp - d.t > 60 || calm) vx = vy = 0; const [lo] = reach(); if (cam.k < lo) { const m = room(); glide = { ...under(m.cx, m.cy), k: lo }; } if (!vx && !vy && !glide) place(); ask(); return; } if (e.type === 'pointercancel') return;
      const p = where(e); 
      if (!sid) { const c = SUBJECTS.map((s) => { const q = P({ x: HOME[s.id][0], y: HOME[s.id][1] }); return [s.id, Math.hypot(q[0] - p[0], q[1] - p[1])]; }).sort((a, b) => a[1] - b[1])[0]; if (c[1] < 62 * cam.k) { on.subject(c[0], true); return; } }
      const s = near(...p, e.pointerType === 'mouse' ? 28 : 40); if (s) { over = null; on.pick(s.id); }
    };
    el.addEventListener('pointerup', lift); el.addEventListener('pointercancel', lift);
    el.addEventListener('pointerleave', () => { pointer = null; if (over) { over = null; ask(); } });
    el.addEventListener('wheel', (e) => {
      e.preventDefault(); const unit = e.deltaMode === 1 ? 33 : e.deltaMode === 2 ? h : 1, dx = e.deltaX * unit, dy = e.deltaY * unit; if (spot) { if (on.wheel) on.wheel(e.deltaY); return; } if (focus) return;
      if (!e.ctrlKey && Math.abs(dx) > Math.abs(dy) * 1.4) { fly = glide = null; slack = 58; const c = middle(), [a] = astray(c.x, c.y, c.k); look(c.x + dx / c.k / (1 + Math.abs(a) * 0.04), c.y, c.k); vx = vy = 0; clearTimeout(rest); rest = setTimeout(place, 220); ask(); return; } // sideways on a trackpad slides along
      scroll(clamp(dy * (e.ctrlKey ? 0.01 : 0.0019), -0.45, 0.45), ...where(e));
    }, { passive: false }); let rest = 0;

    return {
      stars, count: deepSky ? deepSky.count : 0, refresh() { stars.forEach((s) => { s.c = on.count(s.id); }); ask(); },
      run(v) { live = v; if (v) { size(); born = performance.now(); form = calm ? 1 : first ? 3400 : 1500; first = false; nextComet = born + 3500; over = null; ask(); } else { cancelAnimationFrame(raf); raf = 0; } },
      show(id, ms = 1100, from) { sid = id; focus = spot = null; if (from) cam = view(null); go(view(id), ms); },
      into(id, ms = 1250) { const s = star(id); spot = null; sid = s.sid; focus = id; over = null; go(inside(s, on.anchor()), ms); },
      spot(fn, ms) { focus = null; over = null; el.style.cursor = 'default'; spot = fn; go(fn(), ms); }, all: () => view(null).k, poke: ask,
      // where each symbol sits in the full view, for the books to stand in the same places
      spots() { const c = view(null), W = innerWidth, H = innerHeight; return { k: c.k, at: Object.fromEntries(SUBJECTS.map((s) => [s.id, [W / 2 + (HOME[s.id][0] - c.x) * c.k, H / 2 + (HOME[s.id][1] - c.y) * c.k]])) }; }, get flying() { return !!fly; },
      find(ids) { match = ids; ask(); },
      get focus() { return focus; }, get subject() { return sid; }, get cam() { return cam; }
    };
  };
})();
