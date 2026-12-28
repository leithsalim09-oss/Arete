/* Set text drawn onto a canvas, glyph by glyph. Browsers won't reliably turn HTML into a picture (Safari least of all), so this copies each piece
   of text, line and root sign across. Used by Copy page in Space (question.js) and everywhere else (../v4/copy.js).
   The copy of a formula that KaTeX keeps for screen readers is left out. x: the canvas context, root: what to draw, z: how far root is zoomed, pics: pictures to use in place of diagrams (a Map from svg to canvas). */
(function () {
  window.DRAWSET = (x, root, z = 1, pics) => {
    const o = root.getBoundingClientRect(), X = (v) => (v - o.left) / z, Y = (v) => (v - o.top) / z, range = document.createRange(), num = parseFloat;
    const walk = (n) => {
      if (n.nodeType === 3) {
        if (!n.nodeValue.trim() && n.nodeValue !== '\u00a0') return;
        const cs = getComputedStyle(n.parentNode); if (cs.visibility === 'hidden' || +cs.opacity === 0) return;
        x.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; x.fillStyle = '#111'; x.textBaseline = 'alphabetic';
        const m = x.measureText('x'), up = m.fontBoundingBoxAscent, tall = up + m.fontBoundingBoxDescent;
        const put = (a, b) => { range.setStart(n, a); range.setEnd(n, b); const r = range.getClientRects()[0]; if (r) x.fillText(n.nodeValue.slice(a, b), X(r.left), Y(r.top) + ((r.height / z) - tall) / 2 + up); };
        range.selectNodeContents(n); const rects = range.getClientRects();
        if (cs.whiteSpace === 'pre') { let a = 0; n.nodeValue.split('\n').forEach((l) => { if (l.trim()) put(a, a + l.length); a += l.length + 1; }); }
        else if (rects.length === 1 && !/^\s|\s$|\s\s/.test(n.nodeValue)) put(0, n.length);
        else for (const w of n.nodeValue.matchAll(/\S+/g)) put(w.index, w.index + w[0].length);
        return;
      }
      if (n.nodeType !== 1 || n.classList.contains('katex-mathml')) return; const cs = getComputedStyle(n); if (cs.display === 'none') return; const r = n.getBoundingClientRect(), t = n.tagName.toLowerCase();
      if (t === 'img') { x.drawImage(n, X(r.left), Y(r.top), r.width / z, r.height / z); return; }
      if (t === 'button' || t === 'textarea') return;
      if (t === 'canvas' || (pics && pics.has(n))) { const c = pics && pics.get(n) || n; if (c.width && c.height) x.drawImage(c, X(r.left), Y(r.top), r.width / z, r.height / z); return; }
      if (t === 'svg') {
        const vb = (n.getAttribute('viewBox') || '0 0 1 1').split(/\s+/).map(num), pa = n.getAttribute('preserveAspectRatio') || '', w = r.width / z, h = r.height / z, sl = /slice/.test(pa), kx = w / vb[2], ky = h / vb[3], k = sl ? Math.max(kx, ky) : Math.min(kx, ky), none = pa === 'none';
        const dx = /xMax/.test(pa) ? w - vb[2] * k : /xMid/.test(pa) || !pa ? (w - vb[2] * k) / 2 : 0, clip = n.closest('.hide-tail') || n, c = clip.getBoundingClientRect();
        x.save(); x.beginPath(); x.rect(X(c.left), Y(c.top), c.width / z, c.height / z); x.clip(); x.beginPath(); x.rect(X(r.left), Y(r.top), w, h); x.clip();
        x.translate(X(r.left) + (none ? 0 : dx), Y(r.top)); x.scale(none ? kx : k, none ? ky : k); x.translate(-vb[0], -vb[1]); x.fillStyle = '#111'; n.querySelectorAll('path').forEach((p) => x.fill(new Path2D(p.getAttribute('d')))); x.restore(); return;
      }
      x.fillStyle = '#111';
      const L = X(r.left), T = Y(r.top), w = r.width / z, h = r.height / z, bt = num(cs.borderTopWidth), bb = num(cs.borderBottomWidth), bl = num(cs.borderLeftWidth), br = num(cs.borderRightWidth);
      if (bt) x.fillRect(L, T, w, bt); if (bb) x.fillRect(L, T + h - bb, w, bb); if (bl) x.fillRect(L, T, bl, h); if (br) x.fillRect(L + w - br, T, br, h);
      n.childNodes.forEach(walk);
    };
    walk(root);
  };
})();
