/* The pages inside a paper: A.sheet(o) draws one page of the real paper for its subject, with what is on it in the middle. Used by the
   Race sim (sim/race.js), and by A.examPage for the mocks, sprints and unseen papers.
   Measured from the real papers (June 2025 for Maths and Economics, June 2023 for Computer Science), in hundredths of the page's
   width (--u), so type, margins, writing lines, page numbers and barcodes keep their real proportions at any size. */
(function () {
  const A = window.A, t = A.xt, at = A.xat, box = (x, y, x1, y1, cls) => `<i class="${cls}" style="${at(x, y, x1 - x, y1 - y)}"></i>`, two = (n) => String(n).padStart(2, '0');

  /* a real Code 39 barcode, drawn the way each board's own font does it */
  const CH = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ', BITS = [0x034, 0x121, 0x061, 0x160, 0x031, 0x130, 0x070, 0x025, 0x124, 0x064, 0x109, 0x049, 0x148, 0x019, 0x118, 0x058, 0x00D, 0x10C, 0x04C, 0x01C, 0x103, 0x043, 0x142, 0x013, 0x112, 0x052, 0x007, 0x106, 0x046, 0x016, 0x181, 0x0C1, 0x1C0, 0x091, 0x190, 0x0D0];
  const barcode = (s, wide) => {
    let x = 0, d = ''; ['*', ...s, '*'].forEach((c) => { const b = c === '*' ? 0x094 : BITS[CH.indexOf(c)]; for (let i = 8; i >= 0; i--) { const w = b >> i & 1 ? wide : 1; if (i % 2 === 0) d += `M${+x.toFixed(2)} 0h${w}v10h-${w}z`; x += w; } x += 1; });
    return `<svg class="bar39" viewBox="0 0 ${+(x - 1).toFixed(2)} 10" preserveAspectRatio="none"><path d="${d}"/></svg>`;
  };
  const bars = (s, x, y, x1, y1, base, size, wide) => { const cell = (x1 - x) / (s.length + 2); return `<div style="${at(x, y, x1 - x, y1 - y)}">${barcode(s, wide)}</div>` + [...s].map((c, i) => t('dg', x + cell * (i + 1), base, size, c, 'ctr', cell)).join(''); };

  /* ---------- what is printed round the edge of each page ---------- */
  // the numbers the board prints on its pages are private files too (docs/private-files.md); signed out, a page has the paper's own code
  const serials = () => { const s = A.signedFile && A.signedFile('pages/serials.json'); try { return s ? JSON.parse(s) : null; } catch (e) { return null; } };
  const maths = (o) => {
    const odd = o.n % 2, S = serials(), [code, of] = o.serial || (S ? S.maths[o.paper.no] || S.maths[31] : [o.code || 'ARETE', '']), sx = odd ? 1.03 : 95.17, qx = odd ? 7.13 : 86.79, NO = '<b>DO NOT WRITE IN THIS AREA</b>'.repeat(3);
    return `<div class="hatch ${odd ? 'up' : ''}" style="${at(sx, 5.8, 3.82)}">${NO}</div><div class="frame"></div>`
      + (odd ? box(95.43, 5.01, 100, 5.6, 'blk') : box(0, 5.01, 4.45, 5.6, 'blk'))
      + `<div class="low">${odd ? box(95.43, 0, 100, 0.59, 'blk') : box(0, 0, 4.45, 0.59, 'blk')}
        ${[0, 1, 2, 3].map((i) => box(qx + i * 1.495, 1.74, qx + i * 1.495 + 1.38, 3.1, 'sq' + i)).join('')}
        ${o.n ? bars(code + two(o.n) + of, 31.8, -0.51, 68, 2.91, 4.4, 1.62, 3) + t('ss', odd ? 84.25 : 8.75, 0.02, 2.02, o.n, 'b' + (odd ? ' rt' : ''), 7) : ''}
        ${odd && !o.last ? t('ss', 80.3, 3.2, 2.02, 'Turn over', 'sb it rt', 11) + box(92.66, 1.86, 93.84, 3.23, 'tri') : ''}</div>`;
  };
  const econ = (o) => {
    const odd = o.n % 2, T = (x, y, s, h, c, w) => t('ar', x, y, s, h, c, w);
    return `<div class="frame"></div>${o.n ? T(40, 6.6, 1.848, o.n, 'ctr', 20) : ''}${['Do not write', 'outside the', 'box'].map((l, i) => T(91.4, 9.9 + i * 1.35, 1.176, l, 'it ctr', 7)).join('')}
      <div class="low">${o.n ? bars(two(o.n), 12.34, 4.04, 21.32, 8.3, 9.74, 1.75, 3) : ''}${T(70, 9.68, 1.176, (o.serial || (serials() || { econ: '' }).econ) + o.paper.ref, 'rt', 20.45)}${odd && !o.last ? T(70, 3, 1.848, 'Turn over ►', 'b rt', 20.7) : ''}</div>`;
  };
  const cs = (o) => {
    const odd = o.n % 2, c = o.paper.no, T = (x, y, s, h, k, w) => t('ar', x, y, s, h, k, w);
    return `${o.n ? T(40, 12.1, 1.848, o.n, 'ctr', 20) : ''}${odd ? box(95.81, 2.78, 97.71, 11.53, 'blk') + `<div class="ar side" style="${at(95.9, 65, 0, 4.84)}"><span>${(serials() || { cs: 'ARETE' }).cs}${c}01</span><span>${two(o.n || 0)}</span></div>` : ''}
      <div class="low">${T(29.3, 1.8, 1.01, serials() ? '© WJEC CBAC Ltd.' : 'Areté practice paper.')}${T(46.93, 1.8, 1.01, `(${o.paper.ref})`)}${odd && !o.last ? T(70, 1.8, 1.848, 'Turn over.', 'b rt', 20.4) : ''}</div>`;
  };
  const EDGE = { maths, econ, cs };
  /* o: sid, paper (from A.realPaper), code (the paper's own, for when the real one isn't here), n (page number, 0 for an extra page), last, html,
     serial (a past paper's own: [number, pages] in Maths, the words before its reference in Economics) */
  A.sheet = (o) => `<section class="xp xp-${o.sid}"><div class="xpi"><div class="xpe" aria-hidden="true">${EDGE[o.sid](o)}</div><div class="xpb">${o.html}</div></div></section>`;
  // how far apart the writing lines are, when the lines are 1000 wide: ink is kept in those units
  A.sheetRow = { maths: 39.17, econ: 57.6, cs: 52 };
  // one page of a paper in progress, as papers.js, aqa-sheet.js and eduqas-sheet.js set it. The first page after the cover is page 2
  A.examPage = (p, n, last, cls, html) => A.sheet({ sid: p.subjectId, paper: A.paperOf(p), code: A.coverCode(p), n, last, html });
  // AQA's box on how to fill in the circles: the real one, or null while it isn't here
  A.sheetChoice = () => { const u = A.signedPicture('pages/aqa-choice.svg'); return u ? `<img class="xhow" src="${u}" alt="Only one answer per question is allowed. For each question completely fill in the circle alongside the appropriate answer.">` : null; };
  A.sheetBlank = '<div class="xblank"><p>There are no questions printed on this page</p><b>DO NOT WRITE ON THIS PAGE<br>ANSWER IN THE SPACES PROVIDED</b></div>';
})();
