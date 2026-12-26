/* A page you can write on. A pen or mouse writes and a finger scrolls (unless you switch it on). Strokes are points on a
   page 1000 wide, so they fit any screen. What you write on a paper is kept on this device (IndexedDB) for the last few papers,
   what you write in a round until it is marked (v4/climb.js), and what you write in a lesson until the lesson is removed. */
(function () {
  const A = window.A, V = A.v4, $ = V.$, $$ = V.$$;
  const tool = { rub: false, finger: false, last: [] }, books = new Map(), KEEP = 5;

  /* ---------- where the ink is kept ---------- */
  const db = () => new Promise((ok, no) => {
    const r = indexedDB.open('arete-ink', 1);
    r.onupgradeneeded = () => r.result.createObjectStore('ink', { keyPath: 'id' });
    r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error);
  });
  const work = (mode, f) => db().then((d) => new Promise((ok, no) => {
    const t = d.transaction('ink', mode), r = f(t.objectStore('ink'));
    t.oncomplete = () => { d.close(); ok(r && r.result); };
    t.onerror = () => { d.close(); no(t.error); };
  }));
  const kept = (b) => /^(paper|lesson|climb):/.test(b.id);
  const blank = (id) => { const b = { id, pads: {}, tall: {} }; books.set(id, b); return b; };
  // a book is one paper (kept) or one lap or card session (forgotten when the app closes)
  V.book = (id) => books.get(id) || blank(id);
  V.loadBook = async (id) => {
    if (books.has(id)) return books.get(id);
    const b = await work('readonly', (s) => s.get(id)).catch(() => null);
    if (books.has(id)) return books.get(id);
    if (!b) return blank(id);
    books.set(id, b); return b;
  };
  const write = (b) => {
    if (books.get(b.id) !== b) return; // thrown away while its last stroke was waiting to be saved
    b.t = Date.now(); b.dirty = false;
    const { id, t, pads, tall, area } = b;
    work('readwrite', (s) => {
      s.put({ id, t, pads, tall, area });
      const r = s.getAll();
      r.onsuccess = () => r.result.filter((x) => /^paper:/.test(x.id)).sort((x, y) => y.t - x.t).slice(KEEP).forEach((x) => s['delete'](x.id)); // the oldest papers' ink
    }).catch(() => {});
  };
  let wait = 0;
  const save = (b) => { if (!kept(b)) return; b.dirty = true; clearTimeout(wait); wait = setTimeout(() => write(b), 600); };
  V.saveBook = save;
  // a lesson that was removed, or a paper that was thrown away, takes its writing with it
  V.dropBook = (id) => { books.delete(id); work('readwrite', (s) => s['delete'](id)).catch(() => {}); };
  const flush = () => books.forEach((b) => { if (b.dirty) write(b); }); // the last stroke may still be waiting
  addEventListener('pagehide', flush);
  document.addEventListener('visibilitychange', () => { if (document.hidden) flush(); });

  /* ---------- one writing area ---------- */
  // true once a pencil has written on this device: from then on a hand on a card is a resting hand
  V.hasPen = () => { try { return !!localStorage.getItem('arete-pen'); } catch (_) { return false; } };
  // opt.jot: pen only, so a tap still turns the card. opt.read: shows the ink, no writing.
  V.pad = (host, book, key, opt = {}) => {
    if (!host || host.querySelector(':scope > canvas')) return;
    const c = document.createElement('canvas'), x = c.getContext('2d'), k = Math.min(2, devicePixelRatio || 1), S = (book.pads[key] = book.pads[key] || []);
    let cur = null, pen = false, id = 0; // id: the pointer that is writing, so a resting hand never joins the line or ends it
    if (V.hasPen()) document.body.classList.add('haspen');
    host.append(c); if (book.tall[key]) host.style.height = book.tall[key] + 'px';
    const hint = $('p', host); if (hint && S.length) hint.hidden = true;
    const scale = () => host.clientWidth / 1000;
    const seg = (s, i) => {
      const a = s[i - 1], b = s[i], z = s[i - 2] || a;
      x.lineWidth = (0.9 + b[2] * 2.6) / scale(); x.beginPath(); x.moveTo((z[0] + a[0]) / 2, (z[1] + a[1]) / 2);
      x.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); x.stroke();
    };
    const draw = () => {
      const z = k * scale();
      x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height); x.setTransform(z, 0, 0, z, 0, 0);
      x.strokeStyle = x.fillStyle = '#14307c'; x.lineCap = x.lineJoin = 'round';
      S.forEach((s) => {
        if (s.length < 3) { x.beginPath(); x.arc(s[0][0], s[0][1], 1.4 / scale(), 0, 7); x.fill(); }
        for (let i = 1; i < s.length; i++) seg(s, i);
      });
    };
    const fit = () => { const w = Math.round(host.clientWidth * k), h = Math.round(host.clientHeight * k); if (!w || (c.width === w && c.height === h)) return; c.width = w; c.height = h; draw(); };
    const r1 = (n, d) => Math.round(n * d) / d;
    const at = (e) => { const r = c.getBoundingClientRect(), z = 1000 / r.width; return [r1((e.clientX - r.left) * z, 10), r1((e.clientY - r.top) * z, 10), r1(e.pointerType === 'pen' ? e.pressure || 0.2 : 0.42, 100)]; };
    const rub = ([a, b]) => { const n = S.length, r2 = (13 / scale()) ** 2; for (let i = n - 1; i >= 0; i--) if (S[i].some((q) => (q[0] - a) ** 2 + (q[1] - b) ** 2 < r2)) S.splice(i, 1); if (S.length !== n) draw(); };
    if (!opt.read) {
      const ok = (e) => e.pointerType === 'pen' || (!opt.jot && (e.pointerType === 'mouse' || tool.finger));
      c.onpointerdown = (e) => {
        if (cur && e.pointerId !== id) { if (e.pointerType !== 'pen' || pen) { e.stopPropagation(); return; } if (!cur.rub) { S.splice(S.indexOf(cur), 1); draw(); } } // the pencil takes over from a hand that landed first
        pen = e.pointerType === 'pen'; if (!ok(e) || (e.button > 0 && e.button !== 5)) return;
        if (pen) { document.body.classList.add('haspen'); try { localStorage.setItem('arete-pen', '1'); } catch (_) { /* storage full */ } }
        e.stopPropagation(); fit();
        try { c.setPointerCapture(e.pointerId); } catch (_) { /* already lifted */ }
        if (hint) hint.hidden = true;
        id = e.pointerId; cur = [at(e)];
        if (tool.rub || e.buttons === 32) { cur.rub = true; rub(cur[0]); } else { S.push(cur); tool.last.push(host); }
      };
      c.onpointermove = (e) => {
        if (!cur || e.pointerId !== id) return;
        e.stopPropagation(); const all = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
        (all.length ? all : [e]).forEach((v) => {
          const q = at(v); if (cur.rub) { rub(q); return; }
          const l = cur[cur.length - 1]; if (Math.hypot(q[0] - l[0], q[1] - l[1]) * scale() < 0.8) return;
          q[2] = r1(l[2] * 0.6 + q[2] * 0.4, 100); cur.push(q); seg(cur, cur.length - 1);
        });
      };
      c.onpointerup = c.onpointercancel = (e) => { if (!cur || e.pointerId !== id) return; e.stopPropagation(); if (!cur.rub && cur.length < 3) draw(); cur = null; save(book); };
      // Safari pans with the Pencil unless the touch is stopped here
      const stop = (e) => { if (pen || cur || [...e.changedTouches].some((q) => q.touchType === 'stylus') || (tool.finger && !opt.jot)) e.preventDefault(); };
      c.addEventListener('touchstart', stop, { passive: false }); c.addEventListener('touchmove', stop, { passive: false });
      host.undo = () => { S.pop(); draw(); save(book); };
      host.taller = (px) => { book.tall[key] = host.offsetHeight + px; host.style.height = book.tall[key] + 'px'; save(book); };
    }
    fit(); new ResizeObserver(fit).observe(host);
  };

  V.TOOLS = '<div class="tools" role="group" aria-label="Pen"><button data-act="v4ink" data-ink="pen">Pen</button><button data-act="v4ink" data-ink="rub">Rubber</button><button data-act="v4ink" data-ink="undo">Undo</button><button data-act="v4ink" data-ink="finger" class="fing">Finger</button></div>';
  V.tools = () => {
    $$('[data-ink]').forEach((b) => { const k = b.dataset.ink; if (k !== 'undo') b.setAttribute('aria-pressed', k === 'pen' ? !tool.rub : k === 'rub' ? tool.rub : tool.finger); });
    document.body.classList.toggle('rubbing', tool.rub);
  };
  A.acts.v4ink = (el) => {
    const k = el.dataset.ink;
    if (k === 'undo') { while (tool.last.length) { const h = tool.last.pop(); if (h.isConnected) { h.undo(); break; } } }
    else if (k === 'finger') tool.finger = !tool.finger;
    else tool.rub = k === 'rub';
    V.tools();
  };
  A.acts.v4taller = (el) => { const near = el.previousElementSibling, h = near && near.matches('.pad') ? near : $('.pad', el.closest('.paper')); if (h && h.taller) h.taller(340); };
})();
