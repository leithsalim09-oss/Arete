/* The windows on the desk: only what you may have in the exam. Drag by the top, pull the corner, pin or close. A window
   that is not pinned closes when you turn the page. Also the pen, used by the answer pages and the rough paper. */
(function () {
  const esc = A.esc, wins = document.getElementById('wins'), open = {}; let top = 10;
  const PIN = '<svg viewBox="0 0 24 24"><path d="M9 4h6l-1 6 3 3v2H7v-2l3-3zM12 15v5"/></svg>', X = '<svg viewBox="0 0 24 24"><path d="m6 6 12 12M18 6 6 18"/></svg>';
  const KINDS = {
    formulae: { name: 'Formula booklet', w: 480, h: 560, x: 0.62, y: 0.12, paper: true, fill(b) {
      const tabs = window.FORMULAE; b.innerHTML = `<div class="ftabs" role="group" aria-label="Section">${tabs.map((t, i) => `<button data-i="${i}" aria-pressed="${!i}">${t[0]}</button>`).join('')}</div><div class="fbody"></div>`;
      const body = b.querySelector('.fbody'), show = (i) => { body.innerHTML = tabs[i][1].map(([h, l]) => `<h3>${esc(h)}</h3>${l.map(([n, t]) => `<div class="fr">${n ? `<span class="fn">${esc(n)}</span>` : ''}${window.katex ? katex.renderToString(t, { throwOnError: false }) : esc(t)}</div>`).join('')}`).join(''); body.scrollTop = 0; };
      A.loadKatex().then(() => show(0));
      b.firstChild.onclick = (e) => { const t = e.target.closest('button'); if (!t) return; b.querySelectorAll('.ftabs button').forEach((z) => z.setAttribute('aria-pressed', z === t)); show(+t.dataset.i); };
    } },
    calculator: { name: 'fx-CG100', w: 400, h: 690, x: 0.7, y: 0.08, fill(b) { b.innerHTML = '<iframe src="cg100-new/index.html" title="fx-CG100 calculator"></iframe>'; } },
    rough: { name: 'Rough paper', w: 460, h: 420, x: 0.04, y: 0.3, paper: true, fill(b, W) { b.innerHTML = '<div class="rough"></div>'; W.pad(b.firstChild, W.roughInk, 'rough'); } },
    map: { name: 'Track map', w: 760, h: 374, x: 0.44, y: 0.42, keep: true, fill(b, W) { W.fillMap(b); } }
  };
  const W = (window.WIN = { KINDS, roughInk: {}, changed() {}, fillMap() {}, inked() {} });
  const clamp = (v, a, b) => Math.max(a, Math.min(Math.max(a, b), v));
  W.isOpen = (k) => !!open[k];
  W.close = (k) => { if (open[k]) { open[k].remove(); delete open[k]; W.changed(); } };
  W.closeAll = (all) => Object.keys(open).forEach((k) => { if (all || !(KINDS[k].keep || open[k].classList.contains('pinned'))) W.close(k); });
  W.toggle = (k) => {
    if (open[k]) { W.close(k); return; }
    const K = KINDS[k], d = document.createElement('section'), H = innerHeight, w = Math.min(K.w, innerWidth - 20), h = Math.min(K.h, H - 100);
    d.className = 'win' + (K.paper ? ' white' : ''); d.setAttribute('aria-label', K.name);
    // beside a window that is already there, not on top of it
    let left = clamp(innerWidth * K.x, 10, innerWidth - w - 10);
    Object.values(open).forEach((o) => { const r = o.getBoundingClientRect(); if (left < r.right && left + w > r.left && r.left - w - 12 > 0) left = r.left - w - 12; });
    d.style.cssText = `width:${w}px;height:${h}px;left:${left}px;top:${clamp(H * K.y, 12, H - h - 72)}px;z-index:${++top}`;
    d.innerHTML = `<header><b>${K.name}</b><button class="pin" aria-label="Keep it open when you turn the page" title="Keep it open when you turn the page" aria-pressed="false">${PIN}</button><button class="x" aria-label="Close ${K.name}">${X}</button></header><div class="wb"></div><i class="rz" aria-hidden="true"></i>`;
    wins.append(d); open[k] = d; K.fill(d.querySelector('.wb'), W);
    d.addEventListener('pointerdown', () => { d.style.zIndex = ++top; }, true);
    d.querySelector('.x').onclick = () => W.close(k);
    d.querySelector('.pin').onclick = (e) => { const on = d.classList.toggle('pinned'); e.currentTarget.setAttribute('aria-pressed', on); };
    const drag = (grip, move) => { grip.onpointerdown = (e) => {
      if (e.target.closest('button')) return; e.preventDefault(); grip.setPointerCapture(e.pointerId); document.body.classList.add('dragging');
      const x = e.clientX, y = e.clientY, r = d.getBoundingClientRect(); grip.onpointermove = (m) => move(r, m.clientX - x, m.clientY - y);
      grip.onpointerup = grip.onpointercancel = () => { grip.onpointermove = null; document.body.classList.remove('dragging'); };
    }; };
    drag(d.querySelector('header'), (r, x, y) => { d.style.left = clamp(r.left + x, 60 - r.width, innerWidth - 60) + 'px'; d.style.top = clamp(r.top + y, 0, innerHeight - 50) + 'px'; });
    drag(d.querySelector('.rz'), (r, x, y) => { d.style.width = clamp(r.width + x, 280, innerWidth) + 'px'; d.style.height = clamp(r.height + y, 220, innerHeight) + 'px'; });
    W.changed();
  };

  /* ---------- the pen: strokes are points on a page 1000 wide ---------- */
  const tool = (W.tool = { rub: false, finger: false, last: [] }), r1 = (n, d) => Math.round(n * d) / d;
  W.pad = (host, ink, key, read) => {
    const c = document.createElement('canvas'), x = c.getContext('2d'), k = Math.min(2, devicePixelRatio || 1), S = (ink[key] = ink[key] || []); let cur = null, id = 0, pen = false;
    host.append(c); const z = () => host.clientWidth / 1000;
    const seg = (s, i) => { const a = s[i - 1], b = s[i], p = s[i - 2] || a; x.lineWidth = (0.9 + b[2] * 2.6) / z(); x.beginPath(); x.moveTo((p[0] + a[0]) / 2, (p[1] + a[1]) / 2); x.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); x.stroke(); };
    const draw = () => { x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height); x.setTransform(k * z(), 0, 0, k * z(), 0, 0); x.strokeStyle = x.fillStyle = '#14307c'; x.lineCap = x.lineJoin = 'round'; S.forEach((s) => { if (s.length < 3) { x.beginPath(); x.arc(s[0][0], s[0][1], 1.4 / z(), 0, 7); x.fill(); } for (let i = 1; i < s.length; i++) seg(s, i); }); };
    const fit = () => { const w = Math.round(host.clientWidth * k), h = Math.round(host.clientHeight * k); if (!w || (c.width === w && c.height === h)) return; c.width = w; c.height = h; draw(); };
    fit(); new ResizeObserver(fit).observe(host); if (read) return;
    const at = (e) => { const r = c.getBoundingClientRect(), q = 1000 / r.width; return [r1((e.clientX - r.left) * q, 10), r1((e.clientY - r.top) * q, 10), r1(e.pointerType === 'pen' ? e.pressure || 0.2 : 0.42, 100)]; };
    const rub = ([a, b]) => { const n = S.length, r2 = (13 / z()) ** 2; for (let i = n - 1; i >= 0; i--) if (S[i].some((q) => (q[0] - a) ** 2 + (q[1] - b) ** 2 < r2)) S.splice(i, 1); if (S.length !== n) draw(); };
    c.onpointerdown = (e) => {
      if (cur && e.pointerId !== id) { if (e.pointerType !== 'pen' || pen) return; if (!cur.rub) { S.splice(S.indexOf(cur), 1); draw(); } } // the pencil takes over from a hand that landed first
      pen = e.pointerType === 'pen'; if (pen) { try { localStorage.setItem('arete-pen', '1'); } catch (_) { /* storage full */ } } if ((e.pointerType === 'touch' && !tool.finger) || (e.button > 0 && e.button !== 5)) return; try { c.setPointerCapture(e.pointerId); } catch (_) { /* lifted */ } id = e.pointerId; cur = [at(e)]; if (tool.rub || e.buttons === 32) { cur.rub = true; rub(cur[0]); } else { S.push(cur); tool.last.push(() => { S.pop(); draw(); }); } };
    c.onpointermove = (e) => { if (!cur || e.pointerId !== id) return; const all = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (all.length ? all : [e]).forEach((v) => { const q = at(v); if (cur.rub) { rub(q); return; } const l = cur[cur.length - 1]; if (Math.hypot(q[0] - l[0], q[1] - l[1]) * z() < 0.8) return; q[2] = r1(l[2] * 0.6 + q[2] * 0.4, 100); cur.push(q); seg(cur, cur.length - 1); }); };
    c.onpointerup = c.onpointercancel = (e) => { if (!cur || e.pointerId !== id) return; if (!cur.rub && cur.length < 3) draw(); cur = null; W.inked(); };
    const stop = (e) => { if (pen || cur || tool.finger || [...e.changedTouches].some((q) => q.touchType === 'stylus')) e.preventDefault(); }; // Safari pans with the Pencil unless it is stopped here
    c.addEventListener('touchstart', stop, { passive: false }); c.addEventListener('touchmove', stop, { passive: false });
  };
})();
