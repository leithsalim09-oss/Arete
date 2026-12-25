/* The sky behind the books, and where the books stand in it. cosmos.js draws it on the graphics chip; without WebGL it is a still picture.
   Sky(canvas, room): room() gives the free part of the window as { l, t, r, b }. */
window.Sky = function (canvas, room) {
  const HOME = { maths: [0, -55], cs: [-84, 55], econ: [84, 55] }, clamp = (v, a, b) => Math.max(a, Math.min(b, v)); // the three places, on a sky 272 by 214
  const deep = window.Cosmos && Cosmos(canvas), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let live = false, raf = 0, last = 0, born = 0, mouse = [0, 0], ease = [0, 0];
  if (!deep) { const s = document.createElement('script'); s.src = 'panorama.js'; s.onload = () => { canvas.style.background = `url(${window.PANORAMA}) center/cover`; window.PANORAMA = null; }; document.head.append(s); }
  const frame = () => { const r = room(); return { x: (r.l + r.r) / 2, y: (r.t + r.b) / 2, k: Math.min((r.r - r.l) / 272, (r.b - r.t) / 214) }; };
  const draw = (time) => {
    raf = 0; if (!live || !deep) return; raf = requestAnimationFrame(draw); if (!canvas.clientWidth) return;
    const dt = Math.min(50, time - last || 16), f = frame(), eye = { x: 0, y: 3 }; last = time; ease = ease.map((v, i) => v + (mouse[i] - v) * Math.min(1, dt / 400)); // it leans a little with the mouse
    deep.draw({ dt, cam: eye, time, calm, zoom: 0, aim: deep.aim({ eye, zoom: 0, rate: f.k * 0.6, wide: f.k, mid: [f.x, f.y], sway: ease }), sky: 0.92 * clamp((time - born) / 700, 0.25, 1) });
  };
  const size = () => { if (deep && canvas.clientWidth) deep.size(canvas.clientWidth, canvas.clientHeight, Math.min(2, devicePixelRatio || 1)); };
  addEventListener('resize', () => { if (live) size(); });
  addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse' && !calm) mouse = [e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1]; });
  return {
    run(on) { if (on === live) return; live = on; cancelAnimationFrame(raf); if (on) { size(); born = performance.now(); raf = requestAnimationFrame(draw); } },
    spots() { const f = frame(); return { k: f.k, at: Object.fromEntries(Object.entries(HOME).map(([id, [x, y]]) => [id, [f.x + x * f.k, f.y + y * f.k]])) }; }
  };
};
