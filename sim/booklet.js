/* The paper as a booklet you can flick through. One big page to zoom and move (v4/big.js), one page at a time, or an open spread with the question on the left and the writing on the right.
   Flick with a finger, drag a page with the mouse, use the arrow keys, two fingers on the trackpad, or the folded corner. The pen only ever writes. */
(function () {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), el = (c, h) => { const d = document.createElement('div'); d.className = c; if (h) d.innerHTML = h; return d; };
  /* o: count, page(i) gives {cover} or {l, r}, ready(el, i, live) puts the ink on, turned(i), end() when you turn past the last page */
  window.BOOKLET = (host, o) => {
    const root = el('bk'), scroll = {}; host.replaceChildren(root); let at = 0, split = false, full = false, busy = null, now = null;
    const face = (i, side, live) => { // side: one, l or r
      const p = o.page(i), d = el('pg qp ' + side + (p.cover ? ' cov' : '')); if (p.cover) { if (side === 'l') d.classList.add('none'); else d.innerHTML = p.cover; } else d.innerHTML = `<div class="scr">${side === 'l' ? p.l : side === 'r' ? p.r : p.l + p.r}</div>`;
      if (live && !p.cover) { const s = d.firstChild; s.onscroll = () => { scroll[i + side] = s.scrollTop; }; } return d;
    };
    const set = (d, i, side) => { const s = d.querySelector('.scr'); if (s) s.scrollTop = scroll[i + side] || 0; };
    const spread = (i, live) => { const d = el('sp'), sides = split ? ['l', 'r'] : ['one'], f = sides.map((s) => face(i, s, live)); d.append(...f); return { d, f, sides }; };
    // the big page: both pages of a question under each other, to zoom and move. The front cover stays a plain page
    const step = (k) => { const b = at + k; if (b >= 0 && b < o.count) go(b); };
    const big = () => {
      const p = o.page(at), d = el('pg qp one scr', p.l + p.r); root.className = 'bk single'; root.replaceChildren(d); now = null;
      window.BIGPAGE(d, { flick: step, y: scroll[at + 'big'], moved: (y) => { scroll[at + 'big'] = y; } }); o.ready(root, at, true);
    };
    const show = () => {
      if (full && !o.page(at).cover) { big(); return; }
      root.className = 'bk ' + (split ? 'two' : 'single'); now = spread(at, true); root.replaceChildren(now.d); now.f.forEach((f, k) => set(f, at, now.sides[k])); o.ready(now.d, at, true);
      const last = now.f[now.f.length - 1]; if (at < o.count - 1) last.append(el('fold', '<button data-book="1" aria-label="Turn the page"></button>'));
    };
    /* a turn from page a to page b, as something that can stop half way: p runs from 0 to 1 */
    const turning = (a, b) => {
      const on = b > a, A = spread(a), B = spread(b), W = root.clientWidth; let leaf, under, draw;
      const dim = el('dim'), sheen = el('dim sheen');
      if (!split) { // one page: the top page swings up from its left edge
        const top = on ? A : B, low = on ? B : A; under = low.d; leaf = top.d; leaf.classList.add('leaf'); under.append(dim); leaf.append(sheen); root.replaceChildren(under, leaf);
        draw = (p) => { const q = on ? p : 1 - p; leaf.style.transform = `rotateY(${-q * 91}deg)`; leaf.style.opacity = q > 0.96 ? (1 - q) / 0.04 : 1; dim.style.opacity = 0.5 * (1 - q); sheen.style.opacity = q * 0.35; };
      } else { // a spread: the leaf turns over the middle
        const L = on ? A.f[0] : B.f[0], R = on ? B.f[1] : A.f[1], F = on ? A.f[1] : B.f[1], K = on ? B.f[0] : A.f[0]; under = el('sp open'); under.append(L, R); leaf = el('leaf two'); F.classList.add('front'); K.classList.add('backf'); leaf.append(F, K); under.append(dim); root.replaceChildren(under, leaf);
        const shut = F.classList.contains('cov'), half = shut ? root.clientHeight * 210 / 297 / 2 : 0; // the closed paper lies in the middle, and slides over as it opens
        draw = (p) => { const q = on ? p : 1 - p; leaf.style.transform = `translateX(${-half * (1 - q)}px) rotateY(${-q * 180}deg)`; if (shut) under.style.opacity = Math.min(1, q * 2.5); dim.style.opacity = 0.32 * Math.sin(q * Math.PI); };
      }
      [A, B].forEach((z, k) => { const i = k ? b : a; z.f.forEach((f, j) => { set(f, i, z.sides[j]); }); o.ready({ querySelectorAll: (s) => z.f.flatMap((f) => [...f.querySelectorAll(s)]) }, i, false); });
      draw(0); return { a, b, on, draw, p: 0, W: split ? W / 2 : W };
    };
    const land = (i) => { busy = null; const moved = i !== at; at = i; show(); if (moved) o.turned(i); };
    const run = (t, to, ms) => new Promise((done) => { const from = t.p, s = performance.now(); const step = (n) => { const k = clamp((n - s) / ms, 0, 1), e = 1 - Math.pow(1 - k, 2.4); t.p = from + (to - from) * e; t.draw(t.p); if (k < 1 && t === busy) requestAnimationFrame(step); else done(); }; requestAnimationFrame(step); });
    const go = async (b, quick) => {
      b = clamp(b, 0, o.count - 1); if (b === at || (busy && busy.drag)) return; if (busy) { const w = busy.b; busy = null; at = w; } if (calm || quick || full) { land(b); return; }
      // a jump over several pages riffles through the ones between
      const n = Math.abs(b - at), stops = n < 3 ? [b] : [at + Math.sign(b - at), at + Math.round((b - at) / 2), b]; let a = at;
      for (const z of [...new Set(stops)]) { const t = (busy = turning(a, z)); await run(t, 1, stops.length > 1 ? 150 : 430); if (busy !== t) return; a = z; } land(b);
    };
    const next = (k) => { const b = (busy ? busy.b : at) + k; if (b >= o.count) o.end(); else if (b >= 0) go(b); };

    /* dragging: a finger anywhere, or the mouse anywhere that isn't for writing */
    let d = null, penAt = 0;
    root.addEventListener('pointerdown', (e) => { if (e.pointerType === 'pen') { penAt = Date.now(); d = null; return; } if (root.querySelector('.zm-view') || busy || e.button || e.target.closest('button,a,input') || (e.pointerType === 'mouse' && e.target.closest('.pad, .inkable')) || Date.now() - penAt < 900 || e.width > 60) return; d = { x: e.clientX, y: e.clientY, id: e.pointerId, t: performance.now(), v: 0, lx: e.clientX }; });
    addEventListener('pointermove', (e) => {
      if (e.pointerType === 'pen' && e.buttons) penAt = Date.now(); if (!d || e.pointerId !== d.id || !root.isConnected) return; const x = e.clientX - d.x, y = e.clientY - d.y;
      if (!d.turn) { if (Math.abs(y) > 12 && Math.abs(y) > Math.abs(x)) { d = null; return; } if (Math.abs(x) < (full ? 60 : 9)) return; if (full) { d = null; step(x < 0 ? 1 : -1); return; } const b = at + (x < 0 ? 1 : -1); if (b < 0 || b >= o.count) { d = null; return; } getSelection().removeAllRanges(); d.turn = busy = turning(at, b); busy.drag = true; }
      const n = performance.now(); d.v = d.v * 0.6 + (e.clientX - d.lx) / Math.max(1, n - d.t) * 0.4; d.lx = e.clientX; d.t = n; const t = d.turn; t.p = clamp((t.on ? -x : x) / (t.W * (split ? 1.6 : 0.85)), 0, 1); t.draw(t.p);
    });
    const up = async (e) => { if (!d || e.pointerId !== d.id) return; const t = d.turn, v = d.v; d = null; if (!t) return; t.drag = false; const yes = e.type !== 'pointercancel' && ((t.on ? -v : v) > 0.35 || t.p > 0.42); await run(t, yes ? 1 : 0, 260); if (busy === t) land(yes ? t.b : t.a); };
    addEventListener('pointerup', up); addEventListener('pointercancel', up);
    let push = 0, rest = 0; root.addEventListener('wheel', (e) => { const z = root.querySelector('.zm-view'); if (e.ctrlKey || (z && z.big.wide()) || Math.abs(e.deltaX) < Math.abs(e.deltaY) * 1.4) return; e.preventDefault(); const n = Date.now(); if (n < rest) { rest = Math.max(rest, n + 120); return; } push += e.deltaX; if (Math.abs(push) > 70) { const k = Math.sign(push); push = 0; rest = n + 520; if (at + k >= 0 && at + k < o.count) next(k); } }, { passive: false });
    root.addEventListener('click', (e) => { const b = e.target.closest('[data-book]'); if (b) next(+b.dataset.book); });
    show();
    return { go, next, at: () => at, still: () => !busy, redraw: show, view(v) { if (busy) land(busy.b); split = v === 'split'; full = v === 'page'; show(); } }; // v: page, split or race
  };
})();
