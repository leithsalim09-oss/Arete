/* Copy page, on every page you can write on. One picture goes on the clipboard: the question, set on white, with your writing under it, the same as
   Copy page in Space. The app, the Race sim (sim/index.html) and the cards (play/index.html) each load this. copy-page.js picks what to copy in the app.
   How it works: docs/copy-page.md */
(function () {
  const W = 720, LEFT = 44, WIDE = 632, SCALE = 1500 / W, INK = '#14307c';
  const el = (html) => { const d = document.createElement('div'); d.innerHTML = html || ''; return d; };

  /* ---------- writing ---------- */
  // a pad's strokes ([[x, y, how hard], ...] on a page 1000 wide), as strokes on this page: [x, y, how hard, x, y, ...]
  const fromPad = (S) => (S || []).filter((s) => s.length).map((s) => s.flatMap(([x, y, z]) => [x * WIDE / 1000 + LEFT, y * WIDE / 1000, z]));
  const stroke = (x, p) => {
    const n = p.length / 3, wide = (i) => 0.9 + p[i * 3 + 2] * 2.6; x.strokeStyle = x.fillStyle = INK; x.lineCap = x.lineJoin = 'round';
    if (n < 3) { x.beginPath(); x.arc(p[0], p[1], 1.4, 0, 7); x.fill(); }
    for (let i = 1; i < n; i++) { const a = (i - 1) * 3, b = i * 3, z = Math.max(0, i - 2) * 3; x.lineWidth = wide(i); x.beginPath(); x.moveTo((p[z] + p[a]) / 2, (p[z + 1] + p[a + 1]) / 2); x.quadraticCurveTo(p[a], p[a + 1], (p[a] + p[b]) / 2, (p[a + 1] + p[b + 1]) / 2); x.stroke(); }
  };
  const low = (l) => l.reduce((m, s) => { for (let i = 1; i < s.length; i += 3) m = Math.max(m, s[i]); return m; }, 0);

  /* ---------- the picture ---------- */
  const ready = async (d) => { void d.offsetHeight; await Promise.all([...d.querySelectorAll('img')].map((i) => i.decode().catch(() => {}))); if (document.fonts) await document.fonts.ready; };
  const paper = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); return [c, x]; };
  // list: [{ html: the question, typed: words for its .typed box, pad: a pad's strokes, over: what you wrote on the question itself (over.js) }]. whole: keep a long one as one strip
  const picture = async (list, whole) => {
    const bench = document.createElement('div'); bench.className = 'cpsheet'; bench.inert = true; bench.setAttribute('aria-hidden', 'true');
    const parts = list.map((o) => { const d = el(o.html), t = d.querySelector('.typed'); if (t) t.textContent = o.typed; bench.append(d); return { d, s: fromPad(o.pad), over: o.over }; });
    document.body.append(bench);
    try {
      await ready(bench); let y = 24; parts.forEach((o) => { o.on = o.over && o.over.length ? window.INKOVER.place(o.d, o.over).map((s) => s.flat()) : []; o.y = y; o.h = Math.max(o.d.offsetHeight, Math.ceil(low(o.on))); o.ink = y + o.h + (o.h ? 8 : 0); y = o.ink + (o.s.length ? low(o.s) + 30 : 16); });
      const k = Math.min(SCALE, Math.sqrt(13e6 / (W * y)), 14000 / y), [c, x] = paper(W * k, y * k);
      parts.forEach((o, i) => {
        if (i) { x.setTransform(k, 0, 0, k, 0, 0); x.fillStyle = '#c9ccd2'; x.fillRect(LEFT, o.y - 10, WIDE, 1); }
        x.setTransform(k, 0, 0, k, LEFT * k, o.y * k); window.DRAWSET(x, o.d); o.on.forEach((s) => stroke(x, s)); x.setTransform(k, 0, 0, k, 0, o.ink * k); o.s.forEach((s) => stroke(x, s));
      });
      return whole ? c : fold(c);
    } finally { bench.remove(); }
  };
  /* A long answer goes in columns side by side. Whoever reads the picture shrinks it to fit, so one tall strip would come out too small to read.
     Each cut is made on the emptiest line near where it is due, so it doesn't go through your writing */
  const fold = (c) => {
    const n = Math.min(5, Math.round(Math.sqrt(c.height / c.width / 1.25))); if (n < 2 || c.height < c.width * 1.9) return c;
    const x = c.getContext('2d'), due = c.height / n, cuts = [0];
    for (let i = 1; i < n; i++) {
      const top = Math.round(due * (i - 0.12)), tall = Math.round(due * 0.24), p = x.getImageData(0, top, c.width, tall).data; let run = 0, best = -1, at = tall / 2, least = 1e9;
      for (let r = 0; r < tall; r++) { let dark = 0; for (let j = r * c.width * 4, e = j + c.width * 4; j < e; j += 8) if (p[j] < 200) dark++; if (dark < least) { least = dark; best = -1; run = 0; } run = dark === least ? run + 1 : 0; if (run > best) { best = run; at = r - run / 2; } }
      cuts.push(Math.round(top + at));
    }
    cuts.push(c.height); const tall = Math.max(...cuts.slice(1).map((v, i) => v - cuts[i])), head = 56, [o, y] = paper(c.width * n, tall + head);
    for (let i = 0; i < n; i++) { y.drawImage(c, 0, cuts[i], c.width, cuts[i + 1] - cuts[i], i * c.width, head, c.width, cuts[i + 1] - cuts[i]); y.fillStyle = '#777'; y.font = '26px sans-serif'; y.fillText(`Column ${i + 1} of ${n}`, i * c.width + 90, 38); if (i) { y.fillStyle = '#c9ccd2'; y.fillRect(i * c.width - 1, 0, 2, o.height); } }
    return o;
  };
  // something that is on the screen now, as it is, with the writing on it (the whiteboard in a lesson)
  const screen = async (root, pics) => { const r = root.getBoundingClientRect(), k = Math.min(2, Math.sqrt(15e6 / (r.width * r.height))), [c, x] = paper(r.width * k, r.height * k); x.setTransform(k, 0, 0, k, 0, 0); window.DRAWSET(x, root, 1, pics); return c; };

  /* ---------- onto the clipboard ---------- */
  let wait = 0, url = '', note = null;
  const shut = () => { clearTimeout(wait); if (note) note.remove(); note = null; };
  const say = (b, t) => { if (!b || !b.isConnected) return; b.dataset.was = b.dataset.was || b.innerHTML; b.textContent = t; clearTimeout(b.wait); b.wait = setTimeout(() => { b.innerHTML = b.dataset.was; delete b.dataset.was; }, 2200); };
  // b: the button. made: a promise of the picture. The clipboard is asked for in the same tap, before the picture is ready, because Safari insists
  const go = async (b, made) => {
    if (b.disabled) return; b.disabled = true; shut(); let ok = true, pic = null;
    const blob = Promise.resolve(made).then((c) => new Promise((yes, no) => c.toBlob((z) => (z ? yes(z) : no(new Error('empty'))), 'image/png'))); blob.catch(() => {});
    try { await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]); } catch (_) { ok = false; }
    try { pic = await blob; } catch (e) { console.error(e); }
    b.disabled = false; if (!pic) { say(b, 'Not copied'); return; }
    URL.revokeObjectURL(url); url = URL.createObjectURL(pic); note = document.createElement('div'); note.id = 'cpnote'; note.className = ok ? '' : 'big'; note.setAttribute('role', 'status');
    note.innerHTML = `<img alt="Your page as a picture" src="${url}"><p>${ok ? '<b>Copied</b>Paste it into Claude or ChatGPT.' : '<b>One more step</b>This browser blocked the copy. Press and hold the picture, then Copy.'}</p>${ok ? '' : `<div><a href="${url}" download="arete-page.png">Save picture</a><button>Close</button></div>`}`;
    document.body.append(note); if (ok) { note.onclick = shut; wait = setTimeout(shut, 5000); } else note.querySelector('button').onclick = shut;
  };
  const words = async (t) => {
    try { await navigator.clipboard.writeText(t); return true; } catch (_) { /* an older browser: the way below */ }
    const a = document.createElement('textarea'), was = document.activeElement; a.value = t; a.style.cssText = 'position:fixed;left:-9999px;top:0'; document.body.append(a); a.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (_) { /* refused */ } a.remove(); if (was && was.focus) was.focus({ preventScroll: true }); return ok;
  };
  window.COPY = { go, words, say, picture, screen, shut };
})();
