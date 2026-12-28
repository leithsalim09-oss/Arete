/* The whiteboard in a lesson: the teacher's writing, yours beside it, and the pens in the tray. Styles: v4/lessons.css.
   A stroke is { c: pen, p: [x, y, width x 10, ...] } with the board 1000 across. c 'rub' takes ink off and 'wipe' clears
   everything before it. Strokes are kept with the rest of the handwriting on this device (pen.js). */
(function () {
  const A = window.A, V = A.v4, $ = V.$, $$ = V.$$, LOOK = V.look;
  const TRAY = [['black', 'Black pen', '#20242b'], ['blue', 'Blue pen', '#1746b4'], ['red', 'Red pen', '#c81f2d'], ['green', 'Green pen', '#0c7a45']];
  const narrow = matchMedia('(max-width:1000px)');
  let finger = false;
  // writing is kept per question, and per layout because the words sit in different places
  V.boardKey = (i, j) => ['wb', i, j, LOOK.lay === 'split' && narrow.matches ? 'stack' : LOOK.lay].join('.');
  const penArt = (c) => `<svg viewBox="0 0 150 26" aria-hidden="true"><path fill="#d9dcdf" d="M4 8q0-3 3-3h92v16H7q-3 0-3-3z"/><path fill="#fff" d="M5 9q0-2 2-2h92v5H5z"/><path fill="${c}" d="M34 5h44v16H34z"/><path fill="#fff" fill-opacity=".28" d="M34 7h44v4H34z"/><g class="nib"><path fill="#c3c7cb" d="M99 7h10l5 3v6l-5 3H99z"/><path fill="${c}" d="M114 10.5h6l4 1.5v2l-4 1.5h-6z"/></g><g class="cap"><path fill="${c}" d="M97 4h42q5 0 5 5v8q0 5-5 5H97z"/><path fill="#fff" fill-opacity=".3" d="M97 6.5h43q2 0 2 2v2H97z"/><path fill="#000" fill-opacity=".2" d="M97 18h45q-1 4-4 4H97z"/></g></svg>`;
  const rubArt = '<svg viewBox="0 0 96 34" aria-hidden="true"><path fill="#24272c" d="M3 6q0-4 4-4h82q4 0 4 4v14H3z"/><path fill="#fff" fill-opacity=".14" d="M5 6q0-2 2-2h82q2 0 2 2v3H5z"/><path fill="#8d9298" d="M3 20h90v7q0 4-4 4H7q-4 0-4-4z"/><path stroke="#6d7277" d="M3 24h90M4 28h88"/></svg>';
  const tray = () => `<div class="tray" role="group" aria-label="Pens">${TRAY.map(([k, t, c]) => `<button class="mk1" data-act="v8pen" data-k="${k}" aria-label="${t}" title="${t}" aria-pressed="${LOOK.pen === k}">${penArt(c)}</button>`).join('')}<button class="rb1" data-act="v8pen" data-k="rub" aria-label="Rubber" title="Rubber" aria-pressed="${LOOK.pen === 'rub'}">${rubArt}</button><span class="trayr">${V.hasPen() ? '' : `<button class="fing" data-act="v8finger" aria-pressed="${finger}">Finger</button>`}<button data-act="v8undo">Undo</button><button data-act="v4copy">Copy page</button><button data-act="v8wipe" aria-label="Wipe my writing">Wipe</button></span></div>`;
  V.whiteboard = (i, j, inner) => `<section class="wb" data-ink-key="${V.boardKey(i, j)}"><div class="wbs"><div class="wbi">${inner}<canvas></canvas></div></div>${tray()}</section>`;

  // one repeating tile of ink per colour: solid, with the dry streaks a whiteboard pen leaves
  const tiles = {};
  const inkTile = (k) => {
    if (tiles[k]) return tiles[k];
    const n = 192, c = document.createElement('canvas'), x = c.getContext('2d'); c.width = c.height = n;
    let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    x.fillStyle = (TRAY.find((t) => t[0] === k) || TRAY[1])[2]; x.fillRect(0, 0, n, n); x.lineCap = 'round';
    for (let i = 0; i < 150; i++) { const a = rnd() * n, b = rnd() * n, l = 8 + rnd() * 34; x.strokeStyle = `rgba(255,255,255,${0.05 + rnd() * 0.15})`; x.lineWidth = 0.5 + rnd() * 1.3; x.beginPath(); x.moveTo(a, b); x.lineTo(a + l * 0.8, b - l * 0.6); x.stroke(); }
    return (tiles[k] = c);
  };
  let sees = [];
  V.boards = (book) => { sees.forEach((s) => s.disconnect()); sees = []; $$('.wb').forEach((wb) => board(wb, book)); };
  const board = (wb, book) => {
    const key = wb.dataset.inkKey, ink = (book.pads[key] = book.pads[key] || []), host = $('.wbi', wb), c = $('canvas', host), x = c.getContext('2d'), k = Math.min(2, devicePixelRatio || 1);
    let cur = null, id = 0, pen = false, z = 1, pats = {}, last = null;
    const hint = () => { const p = $('.pad p', host); if (p) p.hidden = !!ink.length && ink[ink.length - 1].c !== 'wipe'; };
    const seg = (s, i) => { // the curve through point i, joined at the midpoints
      const p = s.p, X = (n) => p[n * 3], Y = (n) => p[n * 3 + 1], a = Math.max(0, i - 1), b = Math.max(0, i - 2);
      x.globalCompositeOperation = s.c === 'rub' ? 'destination-out' : 'source-over';
      x.strokeStyle = s.c === 'rub' ? '#000' : (pats[s.c] = pats[s.c] || (() => { const t = x.createPattern(inkTile(s.c), 'repeat'); t.setTransform(new DOMMatrix().scale(k / z / 1.5)); return t; })());
      x.lineWidth = p[i * 3 + 2] / 10; x.beginPath(); x.moveTo((X(b) + X(a)) / 2, (Y(b) + Y(a)) / 2); x.quadraticCurveTo(X(a), Y(a), (X(a) + X(i)) / 2, (Y(a) + Y(i)) / 2); x.stroke();
    };
    const end = (s) => { const n = s.p.length - 3, m = Math.max(0, n - 3); x.beginPath(); x.moveTo((s.p[m] + s.p[n]) / 2, (s.p[m + 1] + s.p[n + 1]) / 2); x.lineTo(s.p[n] + 0.01, s.p[n + 1]); x.stroke(); };
    const draw = () => {
      const w = Math.round(host.clientWidth * k), h = Math.round(host.clientHeight * k); if (!w) return;
      if (c.width !== w || c.height !== h) { c.width = w; c.height = h; } pats = {}; z = w / 1000;
      x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, w, h); x.setTransform(z, 0, 0, z, 0, 0); x.lineCap = x.lineJoin = 'round';
      const from = ink.reduce((a, s, i) => (s.c === 'wipe' ? i + 1 : a), 0);
      ink.slice(from).forEach((s) => { for (let i = 0; i < s.p.length / 3; i++) seg(s, i); end(s); });
    };
    // where the writing space sits on the board, in the same thousandths: Space lifts the writing out from there (keep.js)
    const note = () => { const pad = $('.pad', host); if (!pad) return; const r = c.getBoundingClientRect(), a = pad.getBoundingClientRect(), u = 1000 / r.width; (book.area = book.area || {})[key] = [a.left - r.left, a.top - r.top, a.width, a.height].map((v) => Math.round(v * u)); };
    const add = (e) => {
      const r = c.getBoundingClientRect(), u = 1000 / r.width, X = (e.clientX - r.left) * u, Y = (e.clientY - r.top) * u, p = cur.p, d = last ? Math.hypot(X - last[0], Y - last[1]) / u : 0;
      if (last && d < 1.5) return;
      // a quick stroke is a touch thinner, and a pencil presses
      const press = e.pointerType === 'pen' && e.pressure ? 0.75 + e.pressure * 0.5 : 1, want = cur.c === 'rub' ? 46 : (4.7 - Math.min(1.5, d / 16)) * press, was = last ? last[2] : want, w = was + (want - was) * 0.3;
      last = [X, Y, w]; p.push(Math.round(X * 10) / 10, Math.round(Y * 10) / 10, Math.round(w * u * 10)); seg(cur, p.length / 3 - 1);
    };
    c.onpointerdown = (e) => {
      if (cur && e.pointerId !== id) { if (e.pointerType !== 'pen' || pen) return; ink.splice(ink.indexOf(cur), 1); cur = null; draw(); } // the pencil takes over from a hand that landed first
      if ((e.pointerType === 'touch' && !finger) || (e.button > 0 && e.button !== 5)) return;
      pen = e.pointerType === 'pen'; if (pen) { document.body.classList.add('haspen'); finger = false; try { localStorage.setItem('arete-pen', '1'); } catch (_) { /* storage full */ } }
      e.preventDefault(); try { c.setPointerCapture(e.pointerId); } catch (_) { /* already lifted */ }
      id = e.pointerId; last = null; cur = { c: e.buttons & 32 ? 'rub' : LOOK.pen, p: [] }; ink.push(cur); hint(); add(e); end(cur);
    };
    c.onpointermove = (e) => { if (!cur || e.pointerId !== id) return; const all = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (all.length ? all : [e]).forEach(add); };
    c.onpointerup = c.onpointercancel = (e) => { if (!cur || e.pointerId !== id) return; end(cur); cur = null; note(); V.saveBook(book); };
    // Safari pans with the Pencil unless the touch is stopped here
    const stop = (e) => { if (cur || finger || [...e.changedTouches].some((t) => t.touchType === 'stylus')) e.preventDefault(); };
    c.addEventListener('touchstart', stop, { passive: false }); c.addEventListener('touchmove', stop, { passive: false });
    wb.undo = () => { ink.pop(); draw(); hint(); V.saveBook(book); };
    wb.wipe = () => { if (!ink.length || ink[ink.length - 1].c === 'wipe') return; c.classList.add('wiping'); setTimeout(() => { ink.push({ c: 'wipe', p: [] }); draw(); hint(); V.saveBook(book); c.classList.remove('wiping'); }, V.calm ? 0 : 420); };
    const see = new ResizeObserver(draw); see.observe(host); sees.push(see); draw(); hint();
  };
  narrow.addEventListener('change', () => { if (V.key() === 'lesson' && LOOK.board === 'white') A.render(); });
  A.acts.v8pen = (el) => { LOOK.pen = document.body.dataset.pen = el.dataset.k; V.keepLook(); $$('.tray [data-k]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.k === LOOK.pen)); };
  A.acts.v8finger = () => { finger = !finger; $$('.tray .fing').forEach((b) => b.setAttribute('aria-pressed', finger)); };
  A.acts.v8undo = (el) => { const w = el.closest('.wb'); if (w.undo) w.undo(); };
  A.acts.v8wipe = (el) => { const w = el.closest('.wb'); if (w.wipe) w.wipe(); };
})();
