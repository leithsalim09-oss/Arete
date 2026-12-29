/* A paper as one big page you can move about, like Space: a finger or the trackpad moves it, two fingers zoom, the pen only ever writes.
   BIGPAGE(view, o) takes what is in view and lays it out once at its own width, then scales it, so nothing reflows as you zoom.
   INK(host, draw) is the canvas a writing area draws on. On a big page the canvas sits beside the paper, not in it, and covers only what is in
   sight, one canvas pixel to one screen pixel: anything the browser scales goes soft on an iPad, and a whole zoomed page would not fit in its memory. */
(function () {
  const BASE = 900, KEEP = 'arete-bigzoom', now = () => performance.now(), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const kept = () => { try { return +localStorage.getItem(KEEP) || 0; } catch (_) { return 0; } }, keep = (v) => { try { localStorage.setItem(KEEP, v); } catch (_) { /* private window */ } };

  /* o: flick(1 or -1) when a page that isn't wider than the screen is flicked sideways, finger() true while a finger writes, y where to open (a share of the height), moved(y) */
  window.BIGPAGE = (view, o = {}) => {
    const el = (c) => { const d = document.createElement('div'); d.className = c; return d; };
    const wrap = el('zm-wrap'), page = el('zm-page'), ink = el('zm-ink'), pill = el('zm-pill'), surfaces = new Set(), stops = new Set();
    page.append(...view.childNodes); wrap.append(page, ink); view.append(wrap); view.classList.add('zm-view');
    pill.setAttribute('role', 'group'); pill.setAttribute('aria-label', 'Zoom'); pill.innerHTML = '<button data-k="1" aria-label="Zoom in">+</button><button class="zm-pc" data-k="0" aria-label="Back to the usual size"></button><button data-k="-1" aria-label="Zoom out">−</button>'; view.after(pill);
    // r: the zoom, where 1 is as wide as the screen. It is kept, so the next page opens the same
    let W = 0, base = BASE, k = 1, r = 0;
    const usual = () => (W < BASE ? 1 : Math.max(0.8, BASE / W)), ratio = (v) => { v = clamp(v, 0.4, 4); return Math.abs(v - 1) < 0.04 ? 1 : Math.abs(v / usual() - 1) < 0.04 ? usual() : v; };
    const lay = () => {
      k = W / base * r; wrap.style.transform = ''; page.style.width = base + 'px'; page.style.transform = `scale(${k})`;
      wrap.style.cssText = `width:${base * k}px;height:${page.offsetHeight * k}px;margin-left:${Math.max(0, Math.round((W - base * k) / 2))}px`;
      pill.querySelector('.zm-pc').textContent = Math.round(r / usual() * 100) + '%';
    };
    const seen = (force) => surfaces.forEach((f) => f(force));
    const size = () => {
      const w = view.clientWidth; if (!w) return; const y = W ? view.scrollTop / k : 0, was = W; W = w; base = W < 760 ? W : BASE; // on a phone the page is set for a phone
      r = ratio(kept() || usual()); lay(); if (was) view.scrollTop = y * k; seen(true);
    };
    const zoom = (to, cx, cy) => { // the point under (cx, cy) stays where it is
      const a = wrap.getBoundingClientRect(), x = (cx - a.left) / k, y = (cy - a.top) / k; r = ratio(to); keep(Math.abs(r - usual()) < 0.01 ? '' : r); lay();
      const b = wrap.getBoundingClientRect(); view.scrollLeft += b.left + x * k - cx; view.scrollTop += b.top + y * k - cy; seen(true);
    };
    pill.onclick = (e) => { const b = e.target.closest('button'); if (!b) return; const v = view.getBoundingClientRect(), s = +b.dataset.k; zoom(s ? r * (s > 0 ? 1.25 : 0.8) : usual(), v.left + v.width / 2, v.top + (s ? v.height / 2 : 60)); };
    const Z = (view.big = { view, wrap, ink, surfaces, stops, get k() { return k; }, get pinching() { return !!(pan && pan.pinch); }, wide: () => base * k > W + 2, zoom, size });

    /* ---------- fingers, as in Space: one moves the page, two zoom, a palm does nothing ---------- */
    const fingers = new Map(); let pan = null, glide = 0, penAt = -1e4, dragged = 0;
    const halt = () => { cancelAnimationFrame(glide); if (pan && pan.pinch) wrap.style.transform = ''; if (pan) wrap.style.translate = ''; pan = null; };
    const mid = () => { const f = [...fingers.values()].slice(0, 2); return f.length < 2 ? null : { x: (f[0].x + f[1].x) / 2, y: (f[0].y + f[1].y) / 2, d: Math.max(1, Math.hypot(f[0].x - f[1].x, f[0].y - f[1].y)) }; };
    const hold = (e) => ({ x: e.clientX, y: e.clientY, top: view.scrollTop, left: view.scrollLeft, t: now(), on: '', vx: 0, vy: 0, lx: e.clientX, ly: e.clientY, lt: e.timeStamp });
    view.addEventListener('pointerdown', (e) => {
      if (e.pointerType === 'pen') { penAt = now(); if (pan && !pan.pinch && now() - pan.t < 450) { view.scrollTop = pan.top; view.scrollLeft = pan.left; } halt(); fingers.clear(); return; } // the hand landed first: put the page back
      if (e.pointerType !== 'touch' || now() - penAt < 500 || Math.max(e.width || 0, e.height || 0) > 90) return;
      cancelAnimationFrame(glide); fingers.set(e.pointerId, { x: e.clientX, y: e.clientY });
      if (fingers.size === 1) { dragged = 0; pan = o.finger && o.finger() && e.target.closest('.pad, .inkable') ? null : hold(e); }
      else { stops.forEach((f) => f()); halt(); const a = wrap.getBoundingClientRect(); dragged = now(); pan = { pinch: mid(), r, at: [a.left, a.top], k: 1 }; }
    }, true);
    view.addEventListener('pointermove', (e) => {
      if (e.pointerType === 'pen') { if (e.buttons || e.pressure) penAt = now(); return; }
      const f = fingers.get(e.pointerId); if (!f) return; f.x = e.clientX; f.y = e.clientY; if (!pan) return;
      if (pan.pinch) { const m = mid(); if (!m) return; const q = m.d / pan.pinch.d; pan.k = Math.abs(q - 1) < 0.04 && pan.k === 1 ? 1 : clamp(q, 0.4 / pan.r, 4 / pan.r); pan.m = m; wrap.style.transform = `translate(${m.x - pan.at[0] - (pan.pinch.x - pan.at[0]) * pan.k}px,${m.y - pan.at[1] - (pan.pinch.y - pan.at[1]) * pan.k}px) scale(${pan.k})`; return; }
      const dx = e.clientX - pan.x, dy = e.clientY - pan.y;
      if (!pan.on) { if (Math.hypot(dx, dy) < 8) return; pan.on = Z.wide() ? 'both' : Math.abs(dx) > Math.abs(dy) * 1.2 ? 'side' : 'down'; dragged = now(); Object.assign(pan, { x: e.clientX, y: e.clientY, lx: e.clientX, ly: e.clientY, lt: e.timeStamp }); try { view.setPointerCapture(e.pointerId); } catch (_) { /* lifted */ } return; }
      dragged = now(); if (pan.on === 'side') { if (o.flick) wrap.style.translate = dx * 0.35 + 'px'; } else { view.scrollTop = pan.top - dy; if (pan.on === 'both') view.scrollLeft = pan.left - dx; }
      const dt = Math.max(1, e.timeStamp - pan.lt); pan.vx = pan.vx * 0.6 + (e.clientX - pan.lx) / dt * 0.4; pan.vy = pan.vy * 0.6 + (e.clientY - pan.ly) / dt * 0.4; pan.lx = e.clientX; pan.ly = e.clientY; pan.lt = e.timeStamp;
    }, true);
    const lift = (e) => {
      if (e.pointerType === 'pen') { penAt = now(); return; } if (!fingers.delete(e.pointerId) || !pan) return; const p = pan;
      if (p.pinch) { pan = null; wrap.style.transform = ''; if (p.m) { view.scrollLeft += p.pinch.x - p.m.x; view.scrollTop += p.pinch.y - p.m.y; if (p.k !== 1) zoom(p.r * p.k, p.m.x, p.m.y); else seen(); } return; } // the finger still down does nothing until it is lifted
      pan = null; if (p.on === 'side') { wrap.style.translate = ''; const d = p.lx - p.x; if (o.flick && e.type !== 'pointercancel' && (Math.abs(d) > 70 || Math.abs(p.vx) > 0.5)) o.flick(d < 0 ? 1 : -1); return; }
      if (!p.on || e.timeStamp - p.lt > 70) return; let x = p.on === 'both' ? p.vx * 16 : 0, y = p.vy * 16; const go = () => { view.scrollLeft -= x; view.scrollTop -= y; x *= 0.955; y *= 0.955; if (Math.hypot(x, y) > 0.4 && view.isConnected) glide = requestAnimationFrame(go); }; go();
    };
    view.addEventListener('pointerup', lift, true); view.addEventListener('pointercancel', lift, true);
    // a lift that never arrived: once nothing is on the glass, let go of everything
    ['touchend', 'touchcancel'].forEach((n) => view.addEventListener(n, (e) => { if (!e.touches.length) setTimeout(() => { if (fingers.size && now() - dragged > 60) { fingers.clear(); halt(); } }, 90); }, { passive: true }));
    view.addEventListener('click', (e) => { if (dragged && now() - dragged < 400) { e.preventDefault(); e.stopPropagation(); } dragged = 0; }, true); // a drag that ended on a button is not a tap on it
    ['gesturestart', 'gesturechange'].forEach((n) => view.addEventListener(n, (e) => e.preventDefault(), { passive: false }));
    view.addEventListener('wheel', (e) => { cancelAnimationFrame(glide); if (e.ctrlKey || e.metaKey) { e.preventDefault(); zoom(r * Math.exp(-e.deltaY * 0.004), e.clientX, e.clientY); } }, { passive: false });
    let raf = 0; view.addEventListener('scroll', () => { if (raf) return; raf = requestAnimationFrame(() => { raf = 0; seen(); if (o.moved) o.moved(view.scrollTop / k); }); }, { passive: true });
    size(); new ResizeObserver(() => { if (view.clientWidth !== W) size(); else seen(); }).observe(view); new ResizeObserver(() => { lay(); seen(true); }).observe(page);
    // printed as ordinary pages, with the writing back on them
    const print = (e) => { if (!view.isConnected) { removeEventListener('beforeprint', print); removeEventListener('afterprint', print); return; } surfaces.forEach((f) => f(true, e.type === 'beforeprint')); }; addEventListener('beforeprint', print); addEventListener('afterprint', print);
    if (o.y) view.scrollTop = o.y * k; return Z;
  };

  // Two fingers off the paper (the top bar, the dark edge) zoomed the whole app, and the paper then would not let you zoom back out. While a paper
  // is open that zoom never starts. An app that is already zoomed is left alone, so it can still be pinched back.
  const whole = (e) => { if ((!e.touches || e.touches.length > 1) && e.cancelable && document.querySelector('.zm-view') && (!window.visualViewport || visualViewport.scale < 1.02)) e.preventDefault(); };
  ['gesturestart', 'gesturechange', 'touchmove'].forEach((n) => document.addEventListener(n, whole, { passive: false }));

  /* draw(x) paints every stroke; x is already set so that the area is 1000 wide. on: what the pen touches. px: a screen pixel in those units, at the zoom you are at */
  window.INK = (host, draw, idle = () => false) => { // idle() says there is nothing to show, so no memory is taken
    const c = document.createElement('canvas'), x = c.getContext('2d'), v = host.closest('.zm-view'), Z = v && v.big, pen = Math.min(2, devicePixelRatio || 1); let win = null;
    const line = () => host.clientWidth / 1000, k = () => (Z ? Z.k : 1);
    const plain = (force) => { const w = Math.round(host.clientWidth * pen), h = Math.round(host.clientHeight * pen); if (idle()) { c.width = c.height = 0; return; } if (!w || (!force && c.width === w && c.height === h)) return; c.width = w; c.height = h; paint(); };
    const paint = () => { const z = line() * (win ? k() * win.d : pen); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, c.width, c.height); x.setTransform(z, 0, 0, z, win ? -win.x * win.d : 0, win ? -win.y * win.d : 0); draw(x); };
    const fit = (force, flat) => {
      if (!Z) { plain(force); return; } if (!host.isConnected) { Z.surfaces.delete(fit); return; }
      if (flat) { win = null; host.append(c); c.style.cssText = ''; plain(true); return; } if (c.parentNode !== Z.ink) { Z.ink.append(c); force = true; } if (idle()) { win = null; c.width = c.height = 0; return; }
      const h = host.getBoundingClientRect(), s = Z.view.getBoundingClientRect(), a = [Math.max(0, s.left - h.left), Math.max(0, s.top - h.top), Math.min(h.width, s.right - h.left), Math.min(h.height, s.bottom - h.top)];
      if (a[2] <= a[0] || a[3] <= a[1]) { if (win || force) { win = null; c.width = c.height = 0; } return; }
      if (!force && win && a[0] >= win.x - 1 && a[1] >= win.y - 1 && a[2] <= win.x + win.w + 1 && a[3] <= win.y + win.h + 1) return;
      const mx = s.width * 0.15, my = s.height * 0.35, X = Math.floor(Math.max(0, a[0] - mx)), Y = Math.floor(Math.max(0, a[1] - my)), w = Math.ceil(Math.min(h.width, a[2] + mx) - X), t = Math.ceil(Math.min(h.height, a[3] + my) - Y), d = Math.min(pen, Math.sqrt(12e6 / (w * t))), o = Z.ink.getBoundingClientRect();
      win = { x: X, y: Y, w, h: t, d }; c.width = Math.round(w * d); c.height = Math.round(t * d); c.style.cssText = `left:${h.left - o.left + X}px;top:${h.top - o.top + Y}px;width:${w}px;height:${t}px`; paint();
    };
    if (Z) { Z.surfaces.add(fit); Z.ink.append(c); } else host.append(c); new ResizeObserver(() => fit(!!Z)).observe(host);
    return { c, x, Z, on: Z ? host : c, fit, paint, line, px: () => 1 / (line() * k()), at: (e) => { const r = (Z ? host : c).getBoundingClientRect(), q = 1000 / r.width; return [(e.clientX - r.left) * q, (e.clientY - r.top) * q]; } };
  };
})();
