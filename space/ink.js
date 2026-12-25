/* The pen. Strokes are points on a sheet 720 units wide, so they fit any screen. Finished ink sits on tiles that scroll with the
   paper; the stroke being written is drawn on its own layer the moment each point arrives, which is what keeps it from lagging. */
(function () {
  const W = 720, TILE = 360, SHARP = 6; // SHARP: the most pixels a unit of paper gets, so a big zoom can't run an iPad out of memory
  const INKS = { ink: ['#14307c', '#f2efe8'], black: ['#17181b', '#a9b8d8'], red: ['#c4262e', '#ff8a85'], green: ['#12734a', '#7fd4a8'], sun: ['#ffd84a', '#c9a21c'], rose: ['#ff9db0', '#b04a62'], sky: ['#8fd0ff', '#2f7fb8'] };
  const HL = 0.42; // how strong the highlighter is
  const now = () => performance.now(), r2 = (n) => Math.round(n * 100) / 100; // coarser than this and a slow line comes out lumpy

  /* ---------- the shape of a stroke ---------- */
  // p is flat: x, y, pressure, x, y, pressure…
  const radius = (w, pr) => w * (0.28 + 0.62 * pr);
  function outline(p, w) {
    const path = new Path2D(), n = p.length / 3, dot = (x, y, r) => { path.moveTo(x + r, y); path.arc(x, y, r, 0, 6.2832); };
    if (n < 3) { dot(p[0], p[1], radius(w, Math.max(0.5, p[2]))); if (n === 1) return path; }
    let ax = p[0], ay = p[1], ar = radius(w, p[2]), nx = 0, ny = 0;
    dot(ax, ay, ar);
    const to = (x, y, r) => {
      const dx = x - ax, dy = y - ay, l = Math.hypot(dx, dy); if (l < 0.05) return;
      const ux = -dy / l, uy = dx / l;
      if (ux * nx + uy * ny < 0.985) dot(ax, ay, ar); // a corner: fill it round
      const o = nx || ny ? 0.5 : 0, bx = ax - dx / l * o, by = ay - dy / l * o; // reach back a little, or hairlines show between pieces
      path.moveTo(bx - ux * ar, by - uy * ar); path.lineTo(x - ux * r, y - uy * r); path.lineTo(x + ux * r, y + uy * r); path.lineTo(bx + ux * ar, by + uy * ar); path.closePath();
      ax = x; ay = y; ar = r; nx = ux; ny = uy;
    };
    for (let i = 1; i < n; i++) {
      const a = (i - 1) * 3, b = i * 3, last = i === n - 1, ex = last ? p[b] : (p[b] + p[b + 3]) / 2, ey = last ? p[b + 1] : (p[b + 1] + p[b + 4]) / 2, er = radius(w, last ? p[b + 2] : (p[b + 2] + p[b + 5]) / 2);
      const sx = i === 1 ? p[a] : (p[a] + p[b]) / 2, sy = i === 1 ? p[a + 1] : (p[a + 1] + p[b + 1]) / 2, sr = ar, k = Math.min(16, Math.max(1, Math.ceil(Math.hypot(ex - sx, ey - sy) / 1.2)));
      for (let j = 1; j <= k; j++) { const t = j / k, u = 1 - t; to(u * u * sx + 2 * u * t * p[b] + t * t * ex, u * u * sy + 2 * u * t * p[b + 1] + t * t * ey, sr + (er - sr) * t); }
    }
    dot(ax, ay, ar); return path;
  }
  function ribbon(p) {
    const path = new Path2D(), n = p.length / 3; path.moveTo(p[0], p[1]);
    for (let i = 1; i < n - 1; i++) { const b = i * 3; path.quadraticCurveTo(p[b], p[b + 1], (p[b] + p[b + 3]) / 2, (p[b + 1] + p[b + 4]) / 2); }
    path.lineTo(p[p.length - 3] + (n === 1 ? 0.1 : 0), p[p.length - 2]); return path;
  }
  const shapes = new WeakMap();
  const shape = (s) => { let v = shapes.get(s); if (!v) shapes.set(s, v = s.k === 'h' ? ribbon(s.p) : outline(s.p, s.w)); return v; };
  function paint(x, s, night, fresh) {
    const c = INKS[s.c] ? INKS[s.c][night ? 1 : 0] : s.c, path = fresh ? (s.k === 'h' ? ribbon(s.p) : outline(s.p, s.w)) : shape(s);
    if (s.k === 'h') { x.strokeStyle = c; x.lineWidth = s.w; x.lineCap = 'round'; x.lineJoin = 'round'; x.stroke(path); } else { x.fillStyle = c; x.fill(path); }
  }
  const box = (p, w) => { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let i = 0; i < p.length; i += 3) { a = Math.min(a, p[i]); c = Math.max(c, p[i]); b = Math.min(b, p[i + 1]); d = Math.max(d, p[i + 1]); } return [a - w, b - w, c + w, d + w]; };
  const make = (o) => { o.p = o.p.map(r2); o.b = box(o.p, o.k === 'h' ? o.w / 2 : o.w); return o; };
  const all = (list) => list.reduce((m, s) => [Math.min(m[0], s.b[0]), Math.min(m[1], s.b[1]), Math.max(m[2], s.b[2]), Math.max(m[3], s.b[3])], [1e9, 1e9, -1e9, -1e9]);
  const hits = (a, b) => a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
  const segDist = (x, y, a, b, c, d) => { const dx = c - a, dy = d - b, l = dx * dx + dy * dy, t = l ? Math.max(0, Math.min(1, ((x - a) * dx + (y - b) * dy) / l)) : 0; return Math.hypot(x - a - t * dx, y - b - t * dy); };

  /* ---------- hold still at the end of a stroke and it straightens ---------- */
  function tidy(p) {
    const n = p.length / 3, x0 = p[0], y0 = p[1], x1 = p[p.length - 3], y1 = p[p.length - 2], b = box(p, 0), w = b[2] - b[0], h = b[3] - b[1], chord = Math.hypot(x1 - x0, y1 - y0);
    let len = 0, off = 0;
    for (let i = 1; i < n; i++) { len += Math.hypot(p[i * 3] - p[i * 3 - 3], p[i * 3 + 1] - p[i * 3 - 2]); off = Math.max(off, segDist(p[i * 3], p[i * 3 + 1], x0, y0, x1, y1)); }
    if (len < 40) return null;
    if (chord > len * 0.8 && off < chord * 0.16) return { kind: 'line', p: line(x0, y0, x1, y1) };
    if (chord < len * 0.22 && w > 24 && h > 24) {
      const round = Math.abs(w - h) < Math.max(w, h) * 0.16, rx = round ? (w + h) / 4 : w / 2, ry = round ? rx : h / 2, cx = (b[0] + b[2]) / 2, cy = (b[1] + b[3]) / 2, out = [];
      for (let i = 0; i <= 72; i++) out.push(cx + rx * Math.cos(i / 72 * 6.2832), cy + ry * Math.sin(i / 72 * 6.2832), 0.5);
      return { kind: 'round', p: out };
    }
    return null;
  }
  function line(x0, y0, x1, y1) {
    const a = Math.abs(Math.atan2(y1 - y0, x1 - x0)); // nearly level or upright snaps
    if (a < 0.06 || a > 3.08) y1 = y0; else if (Math.abs(a - 1.5708) < 0.06) x1 = x0;
    const k = Math.max(2, Math.ceil(Math.hypot(x1 - x0, y1 - y0) / 8)), out = [];
    for (let i = 0; i <= k; i++) out.push(x0 + (x1 - x0) * i / k, y0 + (y1 - y0) * i / k, 0.5);
    return out;
  }

  /* ---------- the sheet ---------- */
  // on: { change, select, height, zoom, finger, tool, tap2, tap3 }
  window.Ink = function (el, on) {
    const { view, spacer, sheet, tiles, live } = el, lx = live.getContext('2d');
    const tool = { name: 'pen', pen: { c: 'ink', w: 2.6 }, hl: { c: 'sun', w: 18 }, rub: { whole: true, r: 11 }, finger: false };
    let page = null, z = 1, fit = 1, H = 1200, dpr = 1, ld = 1, tileMap = new Map(), hide = null, limit = Infinity;
    let act = null, sel = null, penAt = -1e9, penSeen = false, hover = null, dirty = null;
    const past = new WeakMap(); // page -> { undo, redo }
    const hist = () => { let h = past.get(page); if (!h) past.set(page, h = { undo: [], redo: [] }); return h; };
    const snap = () => ({ s: page.s, q: page.q, qh: page.qh, mark: page.mark });

    /* ---- drawing ---- */
    const back = () => Math.min(dpr * z, SHARP); // pixels per unit: one canvas pixel is one screen pixel, so the writing is never stretched
    const layer = (t, k) => {
      if (t[k]) return t[k];
      const c = document.createElement('canvas'), b = back(); c.className = k; c.width = Math.round(W * b); c.height = Math.round(TILE * b); c.style.cssText = `top:${t.i * TILE * z}px;width:${W * z}px;height:${TILE * z}px`;
      if (k === 'hl') tiles.prepend(c); else tiles.append(c);
      t[k] = c.getContext('2d'); return t[k];
    };
    const aim = (x, t) => { const b = back(); x.setTransform(b, 0, 0, b, 0, -t.i * TILE * b); };
    const shown = () => (limit === Infinity ? page.s : page.s.slice(0, limit));
    const redraw = (t, area) => {
      const r = area || [0, t.i * TILE, W, (t.i + 1) * TILE];
      ['hl', 'ink'].forEach((k) => {
        const mine = shown().filter((s) => (s.k === 'h') === (k === 'hl') && !(hide && hide.has(s)) && hits(s.b, [r[0], Math.max(r[1], t.i * TILE), r[2], Math.min(r[3], (t.i + 1) * TILE)]));
        if (!mine.length && !t[k]) return;
        const x = layer(t, k); x.save(); aim(x, t);
        x.beginPath(); x.rect(r[0], r[1], r[2] - r[0], r[3] - r[1]); x.clip(); x.clearRect(r[0], r[1], r[2] - r[0], r[3] - r[1]);
        mine.forEach((s) => paint(x, s, page.night)); x.restore();
      });
    };
    const drop = (t) => { ['ink', 'hl'].forEach((k) => { if (t[k]) { t[k].canvas.width = 0; t[k].canvas.remove(); } }); };
    const near = () => (back() > 3.5 ? 60 : 200); // zoomed right in, each tile is big (up to 37 MB), so only the ones in sight are kept
    const span = () => { const a = view.scrollTop / z, b = a + view.clientHeight / z; return [Math.max(0, Math.floor((a - near()) / TILE)), Math.min(Math.ceil(H / TILE) - 1, Math.floor((b + near()) / TILE))]; };
    const place = () => { if (!page) return; const [a, b] = span(); tileMap.forEach((t, i) => { const more = back() > 3.5 ? 0 : 1; if (i < a - more || i > b + more) { drop(t); tileMap.delete(i); } }); for (let i = a; i <= b; i++) if (!tileMap.has(i)) { const t = { i }; tileMap.set(i, t); redraw(t); } };
    const fresh = () => { tileMap.forEach(drop); tileMap.clear(); place(); };
    const patch = (area) => tileMap.forEach((t) => { if (area[3] > t.i * TILE && area[1] < (t.i + 1) * TILE) redraw(t, [area[0] - 2, area[1] - 2, area[2] + 2, area[3] + 2]); });
    const stamp = (s) => tileMap.forEach((t) => { if (s.b[3] > t.i * TILE && s.b[1] < (t.i + 1) * TILE) { const x = layer(t, s.k === 'h' ? 'hl' : 'ink'); aim(x, t); paint(x, s, page.night); } });

    /* ---- the live layer sits over the window, not the sheet ---- */
    let ox = 0, oy = 0;
    const where = () => { const a = spacer.getBoundingClientRect(), b = view.getBoundingClientRect(); ox = a.left - b.left; oy = a.top - b.top; return [a.left, a.top]; };
    const wipe = () => { if (!dirty) return; lx.setTransform(1, 0, 0, 1, 0, 0); lx.clearRect(...dirty); dirty = null; };
    const begin = (b, pad = 0) => { // b: the part of the sheet about to be drawn
      wipe(); const d = ld, k = d * z, x = Math.floor((b[0] - pad) * k + ox * d) - 3, y = Math.floor((b[1] - pad) * k + oy * d) - 3;
      dirty = [x, y, Math.ceil((b[2] - b[0] + pad * 2) * k) + 6, Math.ceil((b[3] - b[1] + pad * 2) * k) + 6];
      lx.setTransform(k, 0, 0, k, ox * d, oy * d);
    };
    const drawLive = () => {
      if (!page) return; where();
      if (act && act.kind === 'draw') {
        const s = act.s, p = act.snap ? s.p : s.p.concat(act.tail || []), v = { ...s, p };
        begin(box(p, s.k === 'h' ? s.w : s.w * 1.2)); lx.globalAlpha = s.k === 'h' ? HL : 1; paint(lx, v, page.night, true); lx.globalAlpha = 1;
      } else if (act && act.kind === 'lasso') {
        begin(box(act.p, 4)); lx.beginPath(); for (let i = 0; i < act.p.length; i += 3) lx.lineTo(act.p[i], act.p[i + 1]);
        lx.fillStyle = '#e0897a1c'; lx.fill(); dash(); lx.stroke();
      } else if (sel) {
        const [a, b, c, d] = selBox(); begin([a, b, c, d], 16);
        if (hide) { lx.save(); lx.transform(sel.m, 0, 0, sel.m, sel.o[0] * (1 - sel.m) + sel.dx, sel.o[1] * (1 - sel.m) + sel.dy); sel.list.forEach((s) => { lx.globalAlpha = s.k === 'h' ? HL : 1; paint(lx, s, page.night); }); lx.globalAlpha = 1; lx.restore(); }
        dash(); lx.beginPath(); lx.roundRect(a, b, c - a, d - b, 6 / z); lx.stroke(); lx.setLineDash([]);
        lx.beginPath(); lx.arc(c, d, 7 / z, 0, 7); lx.fillStyle = '#fff'; lx.fill(); lx.lineWidth = 1.5 / z; lx.stroke();
      } else if (hover && page) {
        const r = tool.name === 'rub' ? tool.rub.r / z : 0; if (!r) { wipe(); return; }
        begin([hover[0] - r, hover[1] - r, hover[0] + r, hover[1] + r], 3); lx.beginPath(); lx.arc(hover[0], hover[1], r, 0, 7); lx.lineWidth = 1.4 / z; lx.strokeStyle = page.night ? '#ffffffb0' : '#00000080'; lx.setLineDash([]); lx.stroke();
      } else wipe();
    };
    const dash = () => { lx.lineWidth = 1.5 / z; lx.strokeStyle = page.night ? '#f7d6cf' : '#b5503d'; lx.setLineDash([6 / z, 5 / z]); };
    const selBox = () => { const b = sel.b, f = (x, y) => [sel.o[0] + (x - sel.o[0]) * sel.m + sel.dx, sel.o[1] + (y - sel.o[1]) * sel.m + sel.dy], p = f(b[0], b[1]), q = f(b[2], b[3]); return [p[0] - 8, p[1] - 8, q[0] + 8, q[1] + 8]; };

    /* ---- size ---- */
    const lowest = () => page.s.reduce((m, s) => Math.max(m, s.b[3]), page.qh || 0);
    const whole = (v) => Math.floor(v * dpr * TILE + 0.001) / dpr / TILE; // the nearest zoom at which the paper and each tile are a whole number of screen pixels
    const size = () => { spacer.style.marginLeft = Math.max(0, Math.round((view.clientWidth - W * z) / 2 * dpr) / dpr) + 'px'; spacer.style.width = W * z + 'px'; spacer.style.height = H * z + 'px'; sheet.style.height = H + 'px'; sheet.style.transform = `scale(${z})`; tiles.style.transform = ''; };
    const grow = () => { const h = Math.ceil(Math.max(lowest() + 620, (view.clientHeight + 40) / z, H) / 36) * 36; if (h !== H) { H = h; size(); place(); on.height && on.height(H); } }; // the paper never runs out
    const measure = () => {
      dpr = devicePixelRatio || 1;
      const w = view.clientWidth, h = view.clientHeight; if (!w) return;
      const d = ld = Math.min(3, dpr); live.width = Math.round(w * d); live.height = Math.round(h * d); live.style.width = live.width / d + 'px'; live.style.height = live.height / d + 'px'; dirty = null;
      const was = fit; fit = whole(Math.min(1.24, (w - (w > 760 ? 48 : 0)) / W)); z = whole(Math.max(fit * 0.6, Math.min(4, z * (fit / was))));
    };
    const layout = () => { const y = view.scrollTop / z; measure(); size(); if (page) { grow(); view.scrollTop = y * z; fresh(); drawLive(); } on.zoom && on.zoom(z / fit); };
    const zoomTo = (nz, cx, cy) => { // keep the point under (cx, cy) where it is
      nz = Math.max(fit * 0.6, Math.min(fit * 4, nz)); nz = Math.abs(nz / fit - 1) < 0.05 ? fit : whole(nz);
      const [l, t] = where(), x = (cx - l) / z, y = (cy - t) / z; z = nz; size(); grow();
      const [l2, t2] = where(); view.scrollLeft += l2 + x * z - cx; view.scrollTop += t2 + y * z - cy; fresh(); drawLive(); on.zoom && on.zoom(z / fit);
    };

    /* ---- changing the page ---- */
    const commit = (change, keep) => { const h = hist(); h.undo.push(snap()); if (h.undo.length > 300) h.undo.shift(); h.redo = []; Object.assign(page, change); page.at = Date.now(); if (!keep) grow(); on.change && on.change(page, change); };
    const jump = (from, to) => { const h = hist(); if (!h[from].length) return false; h[to].push(snap()); const s = h[from].pop(), q = page.q !== s.q || page.mark !== s.mark; Object.assign(page, s); page.at = Date.now(); clear(); fresh(); on.change && on.change(page, s, q); return true; };
    const clear = () => { if (hide) { const b = sel ? sel.b : null; hide = null; if (b) patch(b); } sel = null; wipe(); on.select && on.select(null); };

    /* ---- writing ---- */
    const at = (e, o = act.o) => [(e.clientX - o[0]) / z, (e.clientY - o[1]) / z];
    const press = (e, a, x, y) => {
      if (e.pointerType === 'pen') return e.pressure || 0.3;
      const v = a.lastT ? Math.hypot(x - a.lx, y - a.ly) / Math.max(1, e.timeStamp - a.lastT) : 0; // a mouse has no pressure: quick strokes thin out a little
      return Math.max(0.3, 0.56 - v * 0.11);
    };
    const add = (e) => {
      const a = act, [x, y] = at(e), p = a.s.p, i = p.length - 3, pr = press(e, a, x, y);
      if (Math.hypot(x - a.lx, y - a.ly) * z < (e.pointerType === 'mouse' ? 2 : 1.1)) return; // closer together than this the points only add wobble. The line still reaches the nib
      const k = e.pointerType === 'pen' ? 0.72 : 0.5; // how much of the new point to trust: smooths a shaky line
      p.push(p[i] + (x - p[i]) * k, p[i + 1] + (y - p[i + 1]) * k, p[i + 2] * 0.65 + pr * 0.35);
      a.lx = x; a.ly = y; a.lastT = e.timeStamp;
    };
    const hold = (e) => { // resting at the end of a stroke
      const a = act; if (a.hx !== undefined && Math.hypot(e.clientX - a.hx, e.clientY - a.hy) < 5) return;
      a.hx = e.clientX; a.hy = e.clientY; clearTimeout(a.wait);
      a.wait = setTimeout(() => { if (act !== a || a.snap) return; const t = tidy(a.s.p.concat(a.tail || [])); if (t) { a.snap = t.kind; a.s.p = t.p; a.tail = null; drawLive(); } }, 480);
    };
    const erase = (x, y) => {
      const r = tool.rub.r / z, area = [x - r, y - r, x + r, y + r]; let changed = null; const out = [];
      page.s.forEach((s) => {
        const reach = r + (s.k === 'h' ? s.w / 2 : s.w * 0.5), p = s.p; let hit = false;
        if (hits(s.b, area)) for (let i = 0; i < p.length && !hit; i += 3) hit = segDist(x, y, p[Math.max(0, i - 3)], p[Math.max(0, i - 3) + 1], p[i], p[i + 1]) < reach;
        if (!hit) { out.push(s); return; }
        changed = changed ? all([{ b: changed }, s]) : s.b;
        if (tool.rub.whole) return;
        let run = []; // rub part of a stroke: keep what is outside the circle
        const end = () => { if (run.length > 3) out.push(make({ ...s, p: run })); run = []; };
        for (let i = 0; i < p.length; i += 3) {
          const j = Math.max(0, i - 3), n = Math.max(1, Math.ceil(Math.hypot(p[i] - p[j], p[i + 1] - p[j + 1]) / 2));
          for (let k = i ? 1 : n; k <= n; k++) { const t = k / n, a = p[j] + (p[i] - p[j]) * t, b = p[j + 1] + (p[i + 1] - p[j + 1]) * t; if (Math.hypot(a - x, b - y) < reach) end(); else if (k === n || !run.length || n > 3) run.push(a, b, p[j + 2] + (p[i + 2] - p[j + 2]) * t); }
        }
        end();
      });
      if (changed) { if (!act.did) { const h = hist(); h.undo.push(snap()); h.redo = []; act.did = true; } page.s = out; patch(changed); }
    };
    const inside = (poly, x, y) => { let c = false; for (let i = 0, j = poly.length - 3; i < poly.length; j = i, i += 3) if ((poly[i + 1] > y) !== (poly[j + 1] > y) && x < (poly[j] - poly[i]) * (y - poly[i + 1]) / (poly[j + 1] - poly[i + 1]) + poly[i]) c = !c; return c; };
    const choose = (list) => { sel = { list, b: all(list), dx: 0, dy: 0, m: 1 }; sel.o = [sel.b[0], sel.b[1]]; drawLive(); on.select && on.select(client()); };
    const client = () => { const b = selBox(), [l, t] = where(); return { left: l + b[0] * z, top: t + b[1] * z, right: l + b[2] * z, bottom: t + b[3] * z }; };

    const start = (e) => {
      const o = where(), [x, y] = [(e.clientX - o[0]) / z, (e.clientY - o[1]) / z]; let name = tool.name;
      if (e.buttons & 32 || (e.pointerType === 'mouse' && e.button === 2)) name = 'rub'; // the pen's own eraser, or the right mouse button
      act = { id: e.pointerId, o, type: e.pointerType, t: Date.now(), lx: x, ly: y, lastT: e.timeStamp };
      try { view.setPointerCapture(e.pointerId); } catch (_) { /* already lifted */ }
      if (name === 'lasso' && sel) {
        const b = selBox(), corner = Math.hypot(x - b[2], y - b[3]) * z < 20;
        if (corner || (x > b[0] && x < b[2] && y > b[1] && y < b[3])) { act.kind = corner ? 'scale' : 'move'; act.from = [x, y, sel.dx, sel.dy, sel.m]; hide = new Set(sel.list); patch(sel.b); on.select && on.select(null, true); drawLive(); return; }
      }
      if (sel) settle(), clear();
      if (name === 'rub') { act.kind = 'rub'; hover = [x, y]; erase(x, y); drawLive(); }
      else if (name === 'lasso') { act.kind = 'lasso'; act.p = [x, y, 0]; }
      else { const h = name === 'hl', c = h ? tool.hl : tool.pen; act.kind = 'draw'; act.s = { k: h ? 'h' : 'p', c: c.c, w: c.w, t: Date.now(), d: 0, p: [x, y, e.pointerType === 'pen' ? e.pressure || 0.3 : 0.45] }; hold(e); drawLive(); }
    };
    const move = (e) => {
      const a = act;
      if (a.kind === 'draw') {
        if (a.snap) { if (a.snap === 'line') { const [x, y] = at(e); a.s.p = line(a.s.p[0], a.s.p[1], x, y); drawLive(); } return; }
        const many = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (many.length ? many : [e]).forEach(add);
        const pr = a.s.p[a.s.p.length - 1]; a.tail = [a.lx, a.ly, pr]; // reach right up to the nib
        if (e.pointerType === 'pen' && e.getPredictedEvents) { const g = e.getPredictedEvents()[0]; if (g) { const [x, y] = at(g); if (Math.hypot(x - a.lx, y - a.ly) * z < 24) a.tail.push(x, y, pr); } }
        hold(e); drawLive();
      } else if (a.kind === 'rub') { const many = e.getCoalescedEvents ? e.getCoalescedEvents() : []; (many.length ? many : [e]).forEach((v) => { const [x, y] = at(v), k = Math.max(1, Math.ceil(Math.hypot(x - a.lx, y - a.ly) * z / 8)); for (let i = 1; i <= k; i++) erase(a.lx + (x - a.lx) * i / k, a.ly + (y - a.ly) * i / k); a.lx = x; a.ly = y; hover = [x, y]; }); drawLive(); }
      else if (a.kind === 'lasso') { const [x, y] = at(e); a.p.push(x, y, 0); drawLive(); }
      else if (a.kind === 'move') { const [x, y] = at(e); sel.dx = a.from[2] + x - a.from[0]; sel.dy = a.from[3] + y - a.from[1]; drawLive(); }
      else if (a.kind === 'scale') { const [x, y] = at(e), w = sel.b[2] - sel.b[0], h = sel.b[3] - sel.b[1], d = Math.hypot(w, h) || 1; sel.m = Math.max(0.25, Math.min(4, a.from[4] + ((x - a.from[0]) * w + (y - a.from[1]) * h) / d / d)); drawLive(); }
    };
    const end = (e, lost) => {
      const a = act; act = null; clearTimeout(a.wait);
      if (a.kind === 'draw') {
        if (!a.snap && a.tail) a.s.p.push(a.lx, a.ly, a.s.p[a.s.p.length - 1] * (a.type === 'pen' ? 0.8 : 0.75));
        a.s.d = Date.now() - a.t; const s = make(a.s); wipe();
        if (lost && s.p.length < 9) return;
        commit({ s: page.s.concat(s) }); stamp(s);
      } else if (a.kind === 'rub') { if (a.did) { page.at = Date.now(); on.change && on.change(page, { s: page.s }); } if (a.type !== 'mouse') hover = null; drawLive(); }
      else if (a.kind === 'lasso') { const list = page.s.filter((s) => { let n = 0; for (let i = 0; i < s.p.length; i += 3) if (inside(a.p, s.p[i], s.p[i + 1])) n++; return n > s.p.length / 3 * 0.55; }); wipe(); if (list.length) choose(list); }
      else settle(true);
    };
    const settle = (again) => { // put a moved selection down
      if (!sel) return; const { dx, dy, m, o } = sel; hide = null;
      if (!dx && !dy && m === 1) { patch(sel.b); drawLive(); if (again) on.select && on.select(client()); return; }
      const swap = new Map(sel.list.map((s) => [s, make({ ...s, w: s.w * m, p: s.p.map((v, i) => (i % 3 === 2 ? v : o[i % 3] + (v - o[i % 3]) * m + (i % 3 ? dy : dx))) })])), was = sel.b;
      commit({ s: page.s.map((s) => swap.get(s) || s) }); const list = [...swap.values()]; patch(was); patch(all(list)); if (again) choose(list);
    };
    const swapSel = (f) => { const swap = new Map(sel.list.map((s) => [s, make(f(s))])); commit({ s: page.s.map((s) => swap.get(s) || s) }); const list = [...swap.values()]; patch(all(list)); choose(list); };

    /* ---- fingers: one scrolls, two zoom, a palm does nothing ---- */
    const fingers = new Map(); let pan = null, glide = 0, taps = null;
    const stopPan = () => { cancelAnimationFrame(glide); pan = null; };
    const mid = () => { const f = [...fingers.values()].slice(0, 2); return f.length < 2 ? null : { x: (f[0].x + f[1].x) / 2, y: (f[0].y + f[1].y) / 2, d: Math.hypot(f[0].x - f[1].x, f[0].y - f[1].y) }; };
    const touchDown = (e) => {
      if ((act && act.type === 'pen') || now() - penAt < 500 || Math.max(e.width || 0, e.height || 0) > 90) return; // a resting hand
      cancelAnimationFrame(glide); fingers.set(e.pointerId, { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY });
      if (fingers.size === 1) { taps = { n: 1, t: now(), ok: true }; pan = { x: e.clientX, y: e.clientY, top: view.scrollTop, left: view.scrollLeft, t: now(), on: false, vy: 0, lt: now(), ly: e.clientY }; if (tool.finger) start(e); }
      else { if (taps) taps.n = fingers.size; if (act && act.type === 'touch') { act.kind === 'rub' || wipe(); clearTimeout(act.wait); act = null; } const m = mid(); pan = { pinch: m, z, l: view.scrollLeft, top: view.scrollTop, k: 1, t: now() }; }
    };
    const touchMove = (e) => {
      const f = fingers.get(e.pointerId); if (!f) return; if (taps && Math.hypot(e.clientX - f.x0, e.clientY - f.y0) > 10) taps.ok = false;
      f.x = e.clientX; f.y = e.clientY; if (!pan) return;
      if (pan.pinch) { const m = mid(); if (!m) return; const k = m.d / pan.pinch.d; pan.m = m; pan.k = Math.abs(k - 1) < 0.04 && pan.k === 1 ? 1 : k; const r = spacer.getBoundingClientRect(); if (!pan.r) pan.r = [r.left, r.top]; const px = (pan.pinch.x - pan.r[0]) / pan.z, py = (pan.pinch.y - pan.r[1]) / pan.z, kz = pan.z * pan.k; const to = `translate(${m.x - pan.r[0] - px * kz}px,${m.y - pan.r[1] - py * kz}px)`; sheet.style.transform = `${to} scale(${kz})`; tiles.style.transform = `${to} scale(${pan.k})`; wipe(); return; }
      if (act) return;
      const dy = e.clientY - pan.y, dx = e.clientX - pan.x; if (!pan.on && Math.hypot(dx, dy) < 8) return;
      if (!pan.on) { pan.on = true; pan.y = e.clientY; pan.x = e.clientX; pan.ly = e.clientY; pan.lt = e.timeStamp; return; }
      view.scrollTop = pan.top - dy; if (z > fit * 1.02) view.scrollLeft = pan.left - dx;
      const dt = Math.max(1, e.timeStamp - pan.lt); pan.vy = pan.vy * 0.6 + (e.clientY - pan.ly) / dt * 0.4; pan.ly = e.clientY; pan.lt = e.timeStamp;
    };
    const touchUp = (e) => {
      if (!fingers.has(e.pointerId)) return; fingers.delete(e.pointerId);
      if (pan && pan.pinch) { const p = pan; pan = null; size(); if (p.m && taps && !taps.ok) { view.scrollTop += p.pinch.y - p.m.y; view.scrollLeft += p.pinch.x - p.m.x; if (p.k !== 1) zoomTo(p.z * p.k, p.m.x, p.m.y); } }
      else if (pan && pan.on) { let v = e.timeStamp - pan.lt < 70 ? pan.vy * 16 : 0; pan = null; if (Math.abs(v) > 1) { const go = () => { view.scrollTop -= v; v *= 0.955; if (Math.abs(v) > 0.4) glide = requestAnimationFrame(go); }; go(); } }
      if (!fingers.size && taps) { const t = taps; taps = null; if (t.ok && now() - t.t < 320) { if (t.n === 2) on.tap2 && on.tap2(); else if (t.n === 3) on.tap3 && on.tap3(); else if (t.n === 1 && !tool.finger) on.finger && on.finger(penSeen); } }
    };

    /* ---- events ---- */
    const free = (e) => e.target.closest && e.target.closest('[data-free]'); // buttons and the paste box on the sheet
    view.addEventListener('pointerdown', (e) => {
      if (!page || limit !== Infinity || free(e)) return;
      if (e.pointerType === 'touch') { touchDown(e); return; }
      if (e.pointerType === 'mouse') { if (e.button === 1 || e.target === view && (e.offsetX > view.clientWidth || e.offsetY > view.clientHeight)) return; e.preventDefault(); if (document.activeElement && document.activeElement !== document.body) document.activeElement.blur(); }
      else {
        penAt = now(); penSeen = true;
        if (pan && !pan.pinch && now() - pan.t < 450) view.scrollTop = pan.top; // the hand landed first: put the page back
        if (pan && pan.pinch) size(); stopPan(); fingers.clear(); taps = null;
      }
      if (act) { if (act.type === 'touch') { clearTimeout(act.wait); act = null; wipe(); } else return; }
      start(e);
    });
    view.addEventListener('pointermove', (e) => {
      if (e.pointerType === 'pen') penAt = now();
      if (act && e.pointerId === act.id) { move(e); if (act && act.type !== 'touch') return; }
      if (e.pointerType === 'touch') { touchMove(e); return; }
      if (!act && page && tool.name === 'rub' && !free(e)) { const [l, t] = where(); hover = [(e.clientX - l) / z, (e.clientY - t) / z]; drawLive(); }
    });
    const up = (e) => { if (e.pointerType === 'pen') penAt = now(); if (act && e.pointerId === act.id) end(e, e.type === 'pointercancel'); if (e.pointerType === 'touch') touchUp(e); };
    view.addEventListener('pointerup', up); view.addEventListener('pointercancel', up);
    view.addEventListener('pointerleave', () => { if (!act && hover) { hover = null; drawLive(); } });
    view.addEventListener('contextmenu', (e) => { if (!free(e)) e.preventDefault(); });
    // Safari scrolls, selects and magnifies with the Pencil unless the touch is stopped here
    ['touchstart', 'touchmove'].forEach((n) => view.addEventListener(n, (e) => { if (!free(e) && e.cancelable) e.preventDefault(); }, { passive: false }));
    ['gesturestart', 'gesturechange'].forEach((n) => document.addEventListener(n, (e) => e.preventDefault(), { passive: false }));
    view.addEventListener('wheel', (e) => { if (e.ctrlKey || e.metaKey) { e.preventDefault(); zoomTo(z * Math.exp(-e.deltaY * 0.004), e.clientX, e.clientY); } }, { passive: false });
    let raf = 0; view.addEventListener('scroll', () => { if (raf) return; raf = requestAnimationFrame(() => { raf = 0; place(); if (sel || hover) { drawLive(); if (sel && !act) on.select && on.select(client()); } on.scroll && on.scroll(view.scrollTop / z); }); });
    new ResizeObserver(() => { if (view.clientWidth) layout(); }).observe(view);

    return {
      tool, INKS, W,
      open(p) { if (sel) settle(); clear(); act = null; limit = Infinity; page = p; H = 0; z = fit; if (!view.clientWidth) return; measure(); z = fit; H = 720; size(); grow(); view.scrollTop = 0; fresh(); on.zoom && on.zoom(1); },
      get page() { return page; }, get selection() { return sel && sel.list; }, get zoom() { return z; },
      get busy() { return !!(act || sel); }, forget() { past.delete(page); }, // forget: the page came from another device, so there is nothing here to undo
      commit, refresh() { grow(); fresh(); }, undo: () => jump('undo', 'redo'), redo: () => jump('redo', 'undo'),
      can: () => { const h = page && hist(); return [!!h && h.undo.length > 0, !!h && h.redo.length > 0]; },
      deselect() { if (sel) { settle(); clear(); } }, setTool(n) { if (sel) { settle(); clear(); } tool.name = n; hover = null; wipe(); },
      remove() { const gone = new Set(sel.list), b = sel.b; clear(); commit({ s: page.s.filter((s) => !gone.has(s)) }); patch(b); },
      copy() { const list = sel.list.map((s) => make({ ...s, t: Date.now(), p: s.p.map((v, i) => (i % 3 === 2 ? v : v + 26)) })); clear(); commit({ s: page.s.concat(list) }); list.forEach(stamp); choose(list); },
      recolor(c) { swapSel((s) => ({ ...s, c })); },
      shift(from, by) { return page.s.map((s) => (s.b[1] >= from - 6 ? make({ ...s, p: s.p.map((v, i) => (i % 3 === 1 ? v + by : v)) }) : s)); },
      resetZoom() { const r = view.getBoundingClientRect(); zoomTo(fit, r.left + r.width / 2, r.top + 80); },
      // replay: show the first n strokes, with the next one part written
      replay(n, part) { const was = limit; limit = n === null ? Infinity : n; if (n === null || n < was || was === Infinity) fresh(); else for (let i = was; i < n; i++) if (page.s[i]) stamp(page.s[i]); wipe(); const s = part && page.s[n]; if (s) { where(); const v = { ...s, p: s.p.slice(0, Math.max(3, Math.round(s.p.length / 3 * part) * 3)) }; begin(s.b); lx.globalAlpha = s.k === 'h' ? HL : 1; paint(lx, v, page.night, true); lx.globalAlpha = 1; } }
    };
  };
  Object.assign(window.Ink, { paint, make, all, W, HL, INKS });
})();
