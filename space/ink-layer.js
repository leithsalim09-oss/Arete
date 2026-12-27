/* A see-through sheet to write on, over a video or a question, with whatever is picked in Space's bar.
   Sizes are kept as if the thing were 640 wide, so the writing stays in place when a window is made bigger or smaller.
   get() gives the strokes to show and set(strokes) keeps them. ready() is asked before each stroke and can say no. tap() is a finger or a click. */
window.InkLayer = function (host, { get, set, ready = () => true, tap = () => {} }) {
  const W = 640, dry = document.createElement('canvas'), wet = document.createElement('canvas'), x = dry.getContext('2d'), wx = wet.getContext('2d');
  dry.className = 'inklay'; wet.className = 'inklay wet'; host.append(dry, wet);
  let k = 1, live = null, down = null, kind = '', dpr = 1, raf = 0, penAt = -1e9;
  const tool = () => NB.ink.tool, show = (c, s, fresh) => { c.globalAlpha = s.k === 'h' ? Ink.HL : 1; Ink.paint(c, s, false, fresh); c.globalAlpha = 1; };
  const clear = (c) => { c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, c.canvas.width, c.canvas.height); c.setTransform(k * dpr, 0, 0, k * dpr, 0, 0); };
  const draw = () => { clear(x); const l = get(); l.filter((s) => s.k === 'h').forEach((s) => show(x, s)); l.filter((s) => s.k !== 'h').forEach((s) => show(x, s)); };
  const flow = () => { raf = 0; clear(wx); if (live) show(wx, live, true); }; // only the stroke being written, once a frame
  const size = () => {
    const w = host.clientWidth, h = host.clientHeight; if (!w || !h) return; k = w / W; dpr = Math.min(2, devicePixelRatio || 1); const seen = host.getBoundingClientRect().width / w; dpr = Math.min(3, dpr * Math.max(1, seen));
    if (h * dpr > 8000) dpr = 8000 / h; const a = Math.round(w * dpr), b = Math.round(h * dpr); // a canvas longer than this comes out blank on an iPad
    [dry, wet].forEach((c) => { if (c.width !== a || c.height !== b) { c.width = a; c.height = b; } }); draw(); flow();
  };
  const at = (e) => { const r = wet.getBoundingClientRect(), z = r.width / W; return [(e.clientX - r.left) / z, (e.clientY - r.top) / z, e.pointerType === 'pen' && e.pressure ? e.pressure : 0.45]; };
  const rub = (p) => { const l = get(), r = Math.max(10, tool().rub.r), n = l.filter((s) => !s.p.some((v, i) => i % 3 === 0 && Math.hypot(v - p[0], s.p[i + 1] - p[1]) < r)); if (n.length !== l.length) { set(n); draw(); } };
  const finish = (lost) => {
    const s = live, type = kind; down = null; live = null; if (!s) return; if (type === 'pen') penAt = performance.now(); flow();
    if (s.p.length < 6) { if (type === 'mouse' && !lost) tap(); if (type !== 'pen') return; }
    const m = Ink.make(s), gone = new Set(lost ? [] : Ink.scribble(m, get())); set(gone.size ? get().filter((o) => !gone.has(o)) : [...get(), m]); draw(); // scribbling over writing rubs it out
  };
  wet.addEventListener('pointerdown', (e) => {
    if (e.button) return;
    if (e.pointerType === 'touch' && !tool().finger) { // a finger scrolls or taps, and a resting hand does nothing
      if (down !== null || performance.now() - penAt < 1000 || Math.max(e.width || 0, e.height || 0) > 60) return; const t = performance.now(), x0 = e.clientX, y0 = e.clientY;
      const off = () => { wet.removeEventListener('pointerup', up); wet.removeEventListener('pointercancel', off); }, up = (v) => { off(); if (performance.now() - t < 400 && Math.hypot(v.clientX - x0, v.clientY - y0) < 10 && performance.now() - penAt > 1000 && down === null) tap(); };
      wet.addEventListener('pointerup', up); wet.addEventListener('pointercancel', off); return;
    }
    if (down !== null) finish(true); // the last lift never came
    if (!ready()) return; e.preventDefault(); down = e.pointerId; kind = e.pointerType; if (kind === 'pen') penAt = performance.now(); try { wet.setPointerCapture(down); } catch (_) { /* already gone */ }
    const p = at(e), n = tool().name; if (n === 'rub') { rub(p); return; } const h = n === 'hl', t = h ? tool().hl : tool().pen; live = { k: h ? 'h' : 'p', c: t.c, w: h ? t.w : Math.max(2.2, t.w), t: Date.now(), d: 0, p }; flow();
  });
  wet.addEventListener('pointermove', (e) => {
    if (e.pointerId !== down) return; if (!e.buttons) { finish(true); return; } if (kind === 'pen') penAt = performance.now(); const l = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
    (l.length ? l : [e]).forEach((v) => { const p = at(v); if (!live) { rub(p); return; } const n = live.p.length; if (Math.hypot(p[0] - live.p[n - 3], p[1] - live.p[n - 2]) > 0.8) live.p.push(...p); });
    if (live && !raf) raf = requestAnimationFrame(flow);
  });
  const end = (lost) => (e) => { if (e.pointerId === down) finish(lost); }; wet.addEventListener('pointerup', end(false)); wet.addEventListener('pointercancel', end(true));
  const ro = new ResizeObserver(size); ro.observe(host); size();
  return { draw, size, get writing() { return down !== null || performance.now() - penAt < 2500; }, end() { ro.disconnect(); cancelAnimationFrame(raf); } };
};
