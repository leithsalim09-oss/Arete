/* The sky behind the books, where the books stand in it, and moving about: drag or use the arrow keys to look around, pinch or scroll
   to go closer. cosmos.js draws the sky on the graphics chip; without WebGL it is a still picture.
   Sky(canvas, host, room, on): host takes the hands, room() gives the free part of the window as { l, t, r, b }, on.move() is called
   whenever the books have moved and on.busy() says when they can't be (a book is open). */
window.Sky = function (canvas, host, room, on) {
  const HOME = { maths: [0, -55], cs: [-84, 55], econ: [84, 55] }; // the three places, on a sky 272 by 214
  const FAR = [250, 165], NEAR = 2.6, OUT = 0.6; // how far you can wander from the middle, and how close or far off you can stand
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v)), beyond = (v, l) => v - clamp(v, -l, l);
  const deep = window.Cosmos && Cosmos(canvas), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let live = false, raf = 0, last = 0, born = 0, mouse = [0, 0], ease = [0, 0];
  let cam = { x: 0, y: 0, k: 1 }, vx = 0, vy = 0, glide = null, trip = null; // k: 1 is the whole view. glide: a scroll on its way to { k }. trip: on the way back to the middle
  if (!deep) { const s = document.createElement('script'); s.src = 'panorama.js'; s.onload = () => { canvas.style.background = `url(${window.PANORAMA}) center/cover`; window.PANORAMA = null; }; document.head.append(s); }
  const frame = () => { const r = room(); return { x: (r.l + r.r) / 2, y: (r.t + r.b) / 2, k: Math.min((r.r - r.l) / 272, (r.b - r.t) / 214) }; };
  const over = (c = cam) => [beyond(c.x, FAR[0]), beyond(c.y, FAR[1])];

  /* ---------- moving ---------- */
  // look at the sky so that the place (wx, wy) is under the point (X, Y) of the window
  const under = (X, Y) => { const f = frame(), k = f.k * cam.k; return { X, Y, wx: cam.x + (X - f.x) / k, wy: cam.y + (Y - f.y) / k }; };
  const hang = (g, k) => { const f = frame(); cam = { x: g.wx - (g.X - f.x) / f.k / k, y: g.wy - (g.Y - f.y) / f.k / k, k }; };
  const move = (dt) => { // gives true while anything is still moving
    if (trip) { trip.t += dt; const u = Math.min(1, trip.t / 620), e = 1 - (1 - u) ** 3, a = trip.from; cam = { x: a.x * (1 - e), y: a.y * (1 - e), k: a.k * (1 / a.k) ** e }; if (u === 1) trip = null; return true; }
    if (hands.size) return false; let any = false;
    if (glide) { const l = Math.log(glide.k / cam.k), near = Math.abs(l) < 0.0015; hang(glide, near ? glide.k : cam.k * Math.exp(l * (1 - Math.exp(-dt / 90)))); if (near) glide = null; any = true; }
    if (vx || vy) { const k = frame().k * cam.k, q = Math.exp(-dt / 300); cam.x -= vx * dt / k; cam.y -= vy * dt / k; vx *= q; vy *= q; if (Math.hypot(vx, vy) < 0.012) vx = vy = 0; any = true; }
    const [a, b] = over(); if (a || b) { const q = Math.hypot(a, b) < 0.1 || calm ? 1 : 1 - Math.exp(-dt / 120); cam.x -= a * q; cam.y -= b * q; if (glide) { glide.wx -= a * q; glide.wy -= b * q; } if (a) vx *= 0.8; if (b) vy *= 0.8; any = true; }
    return any;
  };
  const draw = (time) => {
    raf = 0; if (!live) return; raf = requestAnimationFrame(draw); if (!canvas.clientWidth) return;
    const dt = Math.min(50, time - last || 16), f = frame(), eye = { x: cam.x, y: cam.y + 3 }, zoom = Math.log(cam.k); last = time; ease = ease.map((v, i) => v + (mouse[i] - v) * Math.min(1, dt / 400)); // it leans a little with the mouse
    if (move(dt)) on.move(); if (!deep) return;
    deep.draw({ dt, cam: eye, time, calm, zoom, aim: deep.aim({ eye, zoom, rate: f.k * cam.k * 0.6, wide: f.k, mid: [f.x, f.y], sway: ease }), sky: 0.92 * clamp((time - born) / 700, 0.25, 1) });
  };
  const home = (now) => { vx = vy = 0; glide = null; if (now || calm) { trip = null; cam = { x: 0, y: 0, k: 1 }; on.move(); } else trip = { t: 0, from: { ...cam } }; };

  /* ---------- hands. A tap still opens a book, so a drag only starts once the finger has travelled ---------- */
  const hands = new Map(); let drag = null, dragged = false;
  const at = (e) => [e.clientX, e.clientY], pair = () => { const [a, b] = [...hands.values()]; return { X: (a[0] + b[0]) / 2, Y: (a[1] + b[1]) / 2, d: Math.hypot(a[0] - b[0], a[1] - b[1]) }; };
  const take = () => { if (!dragged) { dragged = true; host.classList.add('held'); } hands.forEach((_, id) => { try { host.setPointerCapture(id); } catch (_) { /* already lifted */ } }); };
  host.addEventListener('pointerdown', (e) => {
    if (!hands.size) dragged = false; if (on.busy() || e.button > 0 || hands.size > 1) return; // a third finger changes nothing
    hands.set(e.pointerId, at(e)); vx = vy = 0; glide = trip = null; drag = { from: at(e), t: e.timeStamp };
    if (hands.size === 2) { take(); const p = pair(); drag.pinch = { ...under(p.X, p.Y), d: Math.max(30, p.d), k: cam.k }; }
  });
  host.addEventListener('pointermove', (e) => {
    if (!hands.has(e.pointerId)) return; if (e.pointerType === 'mouse' && !e.buttons) { lift(e); return; } // let go outside the window
    const was = hands.get(e.pointerId), p = at(e);
    if (hands.size === 2) { hands.set(e.pointerId, p); const n = pair(), g = drag.pinch, k = g.k * n.d / g.d, to = clamp(k, OUT, NEAR); hang({ ...g, X: n.X, Y: n.Y }, to * (k / to) ** 0.25); on.move(); return; } // the two fingers hold on to the sky, with some give at each end
    if (!dragged) { if (Math.hypot(p[0] - drag.from[0], p[1] - drag.from[1]) < (e.pointerType === 'mouse' ? 5 : 9)) return; take(); hands.set(e.pointerId, p); drag.t = e.timeStamp; return; }
    const dt = Math.max(1, e.timeStamp - drag.t), dx = p[0] - was[0], dy = p[1] - was[1], g = Math.min(1, dt / 40), k = frame().k * cam.k, [a, b] = over(), give = (o, d) => (o * d < 0 ? 1 / (1 + Math.abs(o) * 0.05) : 1); // past the edge it gets heavier
    vx += (dx / dt - vx) * g; vy += (dy / dt - vy) * g; drag.t = e.timeStamp; hands.set(e.pointerId, p); cam.x -= dx / k * give(a, dx); cam.y -= dy / k * give(b, dy); on.move();
  });
  const lift = (e) => {
    if (!hands.delete(e.pointerId)) return; if (hands.size) { drag = { from: drag.from, t: e.timeStamp }; vx = vy = 0; return; }
    host.classList.remove('held'); if (e.timeStamp - drag.t > 60 || calm) vx = vy = 0;
    if (cam.k > NEAR || cam.k < OUT) glide = { ...under(...at(e)), k: clamp(cam.k, OUT, NEAR) };
  };
  ['pointerup', 'pointercancel'].forEach((n) => host.addEventListener(n, lift));
  host.addEventListener('click', (e) => { if (dragged && e.detail) { e.stopPropagation(); e.preventDefault(); dragged = false; } }, true);
  host.addEventListener('dragstart', (e) => e.preventDefault());
  const zoom = (by, X, Y) => { vx = vy = 0; trip = null; glide = { ...under(X, Y), k: clamp((glide ? glide.k : cam.k) * by, OUT, NEAR) }; };
  host.addEventListener('wheel', (e) => {
    if (on.busy()) return; e.preventDefault(); const unit = e.deltaMode === 1 ? 33 : e.deltaMode === 2 ? innerHeight : 1, dx = e.deltaX * unit, dy = e.deltaY * unit;
    if (!e.ctrlKey && Math.abs(dx) > Math.abs(dy) * 1.4) { trip = glide = null; const k = frame().k * cam.k, [a] = over(); cam.x += dx / k / (1 + Math.abs(a) * 0.05); on.move(); return; } // sideways on a trackpad slides along
    zoom(Math.exp(-clamp(dy * (e.ctrlKey ? 0.01 : 0.0019), -0.45, 0.45)), ...at(e));
  }, { passive: false });

  const size = () => { if (deep && canvas.clientWidth) deep.size(canvas.clientWidth, canvas.clientHeight, Math.min(2, devicePixelRatio || 1)); };
  addEventListener('resize', () => { if (live) size(); });
  addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse' && !calm) mouse = [e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1]; });
  return {
    run(v) { if (v === live) return; live = v; cancelAnimationFrame(raf); hands.clear(); host.classList.remove('held'); vx = vy = 0; if (v) { size(); born = performance.now(); raf = requestAnimationFrame(draw); } },
    // k: pixels to a unit in the whole view; z: how much closer than that you are; at: where each book stands
    spots() { const f = frame(), k = f.k * cam.k; return { k: f.k, z: cam.k, at: Object.fromEntries(Object.entries(HOME).map(([id, [x, y]]) => [id, [f.x + (x - cam.x) * k, f.y + (y - cam.y) * k]])) }; },
    home, key(k) { const f = frame(), go = { arrowleft: [1, 0], arrowright: [-1, 0], arrowup: [0, 1], arrowdown: [0, -1] }[k]; if (go) { trip = null; vx = go[0] * 0.9; vy = go[1] * 0.9; } else if (k === '+' || k === '=') zoom(1.25, f.x, f.y); else if (k === '-') zoom(0.8, f.x, f.y); else if (k === 'home' || k === '0') home(); else return false; return true; }
  };
};
