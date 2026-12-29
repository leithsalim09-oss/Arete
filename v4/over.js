/* Writing on the question itself: a see-through sheet over it, for the pen, a mouse, or a finger where a finger may write.
   The app and the Race sim (pen.js, sim/windows.js), the cards (play/card.js) and the stretch set (stretch.html) all use it.
   A question is set wider or narrower from one page to the next, so a line is kept beside the word or picture it was written on, not at a place on the page:
   { a: [the word, the one before, the one after, how far through the question], o: [x, y, size] of that word on a page 1000 wide, p: [[x, y, how hard], ...] }
   where p is measured from the corner of the word in sizes of its text. How it works: docs/write-on-questions.md */
(function () {
  const PIC = '\u25a2', SKIP = '.pad, .more, .tools, .sheetact, .noink, .katex-mathml, textarea, input, select, canvas, script, style', PRESS = 'button, a, label, summary, [data-act]', NOT = '.pad, .tools, .noink, input, textarea, select';
  const near = (v, d) => Math.round(v * d) / d;

  // every word and picture in a question, and where it is: { t, x, y, w, h, em }, in the question's own pixels
  const words = (host) => {
    const o = host.getBoundingClientRect(), z = o.width / host.offsetWidth || 1, X = o.left + host.clientLeft * z, Y = o.top + host.clientTop * z, out = [], range = document.createRange();
    const add = (t, r, em) => { if (r && r.width) out.push({ t, x: (r.left - X) / z, y: (r.top - Y) / z, w: r.width / z, h: r.height / z, em }); }, size = (n) => parseFloat(getComputedStyle(n).fontSize) || 16;
    const walk = (n) => {
      if (n.nodeType === 3) { if (n.data.trim()) { const em = size(n.parentNode); for (const m of n.data.matchAll(/\S+/g)) { range.setStart(n, m.index); range.setEnd(n, m.index + m[0].length); add(m[0], range.getClientRects()[0], em); } } return; }
      if (n.nodeType !== 1 || n.matches(SKIP)) return;
      if (n.matches('.katex')) { add((n.querySelector('.katex-html') || n).textContent, n.getBoundingClientRect(), size(n)); return; }
      if (/^(svg|img)$/i.test(n.tagName)) { const r = n.getBoundingClientRect(); if (r.width / z >= 90) add(PIC, r, r.width / z); return; }
      n.childNodes.forEach(walk);
    };
    walk(host); return out;
  };
  const name = (l, i) => [l[i].t, i ? l[i - 1].t : '', i < l.length - 1 ? l[i + 1].t : '', near(i / l.length, 1000)];
  // the same word on the page as it is now: the words either side settle which one, then how far through it is
  const find = (l, a) => { let best = null, top = -1; l.forEach((u, i) => { if (u.t !== a[0]) return; const n = name(l, i), s = (n[1] === a[1] ? 2 : 0) + (n[2] === a[2] ? 2 : 0) + 1 - Math.abs(n[3] - a[3]); if (s > top) { top = s; best = u; } }); return best; };
  // the strokes as points on this page
  const place = (host, S, l) => { if (!S || !S.length) return []; l = l || words(host); const k = host.clientWidth / 1000, seen = new Map(); return S.map((s) => { const id = s.a ? s.a.join('\n') : ''; if (id && !seen.has(id)) seen.set(id, find(l, s.a)); const u = seen.get(id) || { x: s.o[0] * k, y: s.o[1] * k, em: s.o[2] * k }; return s.p.map(([x, y, z]) => [u.x + x * u.em, u.y + y * u.em, z]); }); };
  // the word a stroke belongs to: a picture it is drawn on, or the nearest word, looking along the line before the lines above and below. A flat line is an underline,
  // so it goes with the words over it when it falls between two lines
  const owner = (l, b) => {
    const flat = b[3] - b[1] < 8 && b[2] - b[0] > 12, x = (b[0] + b[2]) / 2, y = (b[1] + b[3]) / 2 - (flat ? 4 : 0), off = (v, a, w) => Math.max(a - v, 0, v - a - w); let best = -1, least = 1e9;
    l.forEach((u, i) => { const d = off(x, u.x, u.w) + off(y, u.y, u.h) * 3; if (u.t === PIC ? !d : d < least) { best = i; least = u.t === PIC ? -1 : d; } }); return best;
  };

  /* S: the strokes, changed in place. o: read (show it only), rub() and finger() say what is picked, started() and undone() keep a list for Undo,
     changed() saves it, pen() is told when a pencil is used, busy(on) while a line is being written. jot: only the pencil writes. not: what on the page is left alone. Gives { undo, clear, draw } */
  window.INKOVER = (host, S, o = {}) => {
    if (!host || host.dataset.over) return null; host.dataset.over = 1; host.classList.add('inkover'); if (!o.read) host.classList.add('inkable');
    let cur = null, list = null, last = null, block = false;
    const dark = (getComputedStyle(host).color.match(/[\d.]+/g) || [0, 0, 0]).slice(0, 3).reduce((a, v) => a + +v, 0) > 420, ink = dark ? '#a9d2ff' : '#14307c'; // light words mean a blackboard
    const I = window.INK(host, () => strokes(), () => !S.length && !(cur && cur.on)), { x } = I; I.c.classList.add('overink');
    const pen = () => { x.strokeStyle = x.fillStyle = ink; x.lineCap = x.lineJoin = 'round'; };
    const seg = (s, i) => { const a = s[i - 1], b = s[i], z = s[i - 2] || a; x.lineWidth = (0.9 + b[2] * 2.6) / I.line(); x.beginPath(); x.moveTo((z[0] + a[0]) / 2, (z[1] + a[1]) / 2); x.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); x.stroke(); };
    const line = (s) => { if (s.length < 3) { x.beginPath(); x.arc(s[0][0], s[0][1], 1.4 / I.line(), 0, 7); x.fill(); } for (let i = 1; i < s.length; i++) seg(s, i); };
    const now = () => { const k = I.line(); return place(host, S, S.length ? (list = list || words(host)) : []).map((s) => s.map((q) => [q[0] / k, q[1] / k, q[2]])); }; // on a page 1000 wide, as INK draws
    const strokes = () => { pen(); now().forEach(line); if (cur && cur.on && !cur.rub) line(cur.p); };
    const draw = () => I.fit(true), moved = () => { list = null; if (S.length) draw(); };
    new ResizeObserver(moved).observe(host);
    new MutationObserver((m) => { if (m.some((r) => !(r.target.nodeType === 1 ? r.target : r.target.parentNode || host).closest(SKIP) && [...r.addedNodes, ...r.removedNodes].some((n) => n.nodeName !== 'CANVAS'))) moved(); }).observe(host, { childList: true, subtree: true });
    if (document.fonts) document.fonts.ready.then(() => { if (host.isConnected) moved(); });
    if (S.length) draw(); if (o.read) return { draw };

    const at = (e) => { const q = I.at(e); return [q[0], q[1], e.pointerType === 'pen' ? e.pressure || 0.2 : 0.42]; };
    const rub = (q) => { const r2 = (13 * I.px()) ** 2, l = now(); let hit = false; for (let i = l.length - 1; i >= 0; i--) if (l[i].some((v) => (v[0] - q[0]) ** 2 + (v[1] - q[1]) ** 2 < r2)) { S.splice(i, 1); hit = true; } if (hit) { cur.hit = true; draw(); } };
    const keep = (p) => {
      const k = I.line(), px = p.map((q) => [q[0] * k, q[1] * k, q[2]]), b = [Math.min(...px.map((q) => q[0])), Math.min(...px.map((q) => q[1])), Math.max(...px.map((q) => q[0])), Math.max(...px.map((q) => q[1]))], l = (list = list || words(host)), t = performance.now();
      // letters written one after the other stay together, on the word the first one was put beside
      const own = owner(l, b), w = l[own], marks = w && b[2] - b[0] > w.w * 0.6 && b[1] < w.y + w.h + 8 && b[3] > w.y - 8; // an underline, a ring or a crossing out is about its own word
      const same = !marks && last && last.l === l && t - last.t < 1800 && Math.max(b[0] - last.b[2], last.b[0] - b[2], b[1] - last.b[3], last.b[1] - b[3]) < 34, i = same ? last.i : own, u = l[i] || { x: 0, y: 0, em: 16 };
      last = { l, t, b, i }; S.push({ a: l[i] ? name(l, i) : null, o: [near(u.x / k, 10), near(u.y / k, 10), near(u.em / k, 10)], p: px.map((q) => [near((q[0] - u.x) / u.em, 1000), near((q[1] - u.y) / u.em, 1000), near(q[2], 100)]) });
    };
    const busy = (v) => { if (o.busy) o.busy(v); };
    const start = () => { cur.on = true; busy(true); I.fit(true); pen(); try { host.setPointerCapture(cur.id); } catch (_) { /* already lifted */ } if (cur.rub) cur.p.forEach(rub); else line(cur.p); };
    const drop = () => { cur = null; busy(false); draw(); };
    host.addEventListener('pointerdown', (e) => {
      if (e.target.closest(NOT) || (o.not && e.target.closest(o.not))) return; const kind = e.pointerType;
      if (cur) { if (kind !== 'pen' || cur.kind === 'pen') { if (e.pointerId !== cur.id) return; } drop(); } // a resting hand never joins the line, and the pencil takes over from one that landed first
      if (!(kind === 'pen' || (kind === 'mouse' && !o.jot) || (o.finger && o.finger() && !(I.Z && I.Z.pinching))) || (e.button > 0 && e.button !== 5)) return;
      const press = !!e.target.closest(PRESS); if (kind === 'mouse' && press) return; if (kind === 'pen' && o.pen) o.pen();
      cur = { id: e.pointerId, kind, p: [at(e)], sx: e.clientX, sy: e.clientY, rub: (o.rub && o.rub()) || e.buttons === 32, on: false }; if (kind === 'pen') e.stopPropagation(); if (kind === 'pen' && !press) start(); // on a button, or with a mouse, it is a tap until it moves
    });
    host.addEventListener('pointermove', (e) => {
      if (!cur || e.pointerId !== cur.id) return; if (cur.kind === 'mouse' && !e.buttons) { finish(); return; }
      const all = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
      (all.length ? all : [e]).forEach((v) => {
        const q = at(v), s = cur.p, l = s[s.length - 1]; if (cur.rub && cur.on) { rub(q); return; }
        if (Math.hypot(q[0] - l[0], q[1] - l[1]) < 0.8 * I.px()) return; q[2] = l[2] * 0.6 + q[2] * 0.4; s.push(q); if (cur.on) seg(s, s.length - 1);
      });
      if (!cur.on && Math.hypot(e.clientX - cur.sx, e.clientY - cur.sy) > 5) start(); if (cur.on) e.stopPropagation();
    });
    const finish = () => { const c = cur; if (!c) return; cur = null; if (!c.on) return; busy(false); block = true; if (c.rub) { if (c.hit && o.changed) o.changed(); return; } keep(c.p); draw(); if (o.started) o.started(); if (o.changed) o.changed(); };
    ['pointerup', 'pointercancel'].forEach((n) => host.addEventListener(n, (e) => { if (cur && e.pointerId === cur.id) { if (cur.on) e.stopPropagation(); finish(); } }));
    host.addEventListener('pointerdown', () => { block = false; }, true);
    host.addEventListener('click', (e) => { if (block && e.detail && !e.target.closest(NOT)) { e.preventDefault(); e.stopPropagation(); } }, true); // a line that crossed a button is not a tap on it
    host.addEventListener('dragstart', (e) => { if (cur) e.preventDefault(); });
    // Safari pans with the Pencil unless the touch is stopped here. A tap on a button is left alone
    const stop = (e) => { if (e.target.closest(NOT)) return; if (cur || [...e.changedTouches].some((t) => t.touchType === 'stylus')) if (e.type === 'touchmove' || !e.target.closest(PRESS)) e.preventDefault(); };
    host.addEventListener('touchstart', stop, { passive: false }); host.addEventListener('touchmove', stop, { passive: false });
    if (I.Z) I.Z.stops.add(() => { if (cur && cur.kind !== 'pen') drop(); }); // a second finger means zoom, not writing
    return { draw, undo: () => { S.pop(); last = null; draw(); if (o.changed) o.changed(); }, clear: () => { S.length = 0; last = null; draw(); if (o.changed) o.changed(); } };
  };
  window.INKOVER.place = place;
})();
