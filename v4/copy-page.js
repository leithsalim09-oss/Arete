/* What Copy page copies in the app: the question you are on, with your writing. The picture itself is made in copy.js. */
(function () {
  const A = window.A, V = A.v4, $ = V.$, $$ = V.$$, { block, flat, drawn, face } = V.pieces, C = window.COPY;
  // l: [{ q, picked, pad, over }]. over: what you wrote on the question itself, which is then set as it is on the screen. The Race sim asks for its pages here too (sim/app.js)
  V.copyOf = async (l) => { const out = []; for (const o of l) { const on = o.over && o.over.length; out.push({ html: on ? await face(V.face(o.q, o.picked)) : (await block(o.q, o.picked)).v, pad: o.pad, over: on ? o.over : null }); } return C.picture(out); };
  const inBook = async (id, key) => { const b = await V.loadBook(id); return { pad: b.pads[key], over: b.over[key] }; };

  const paper = async (el) => { // the question the button belongs to, or the one you are looking at
    const p = A.paperInProgress(), qs = p.ids.map(A.paperQById).filter(Boolean), leaf = $$('[data-leaf]').filter((z) => z.getBoundingClientRect().top < innerHeight / 2).pop(), q = qs.find((z) => z.id === el.dataset.q) || qs[leaf ? +leaf.dataset.leaf : 0];
    return V.copyOf([{ q, picked: (p.picks || {})[q.id], ...await inBook('paper:' + p.start, q.id) }]);
  };
  const lap = () => { const r = A.ui.rk, b = V.book('quali'); return V.copyOf(A.rkx.G(r).qs.map((q, i) => { const k = [r.weekend.seed, r.seg, r.attempt, i].join(); return { q, pad: b.pads[k], over: b.over[k] }; }).filter((_, i) => r.phase !== 'lap' || i === r.run.cur)); };
  const round = async () => { const c = V.climbing(A.parseRoute().q.t); return V.copyOf([{ q: c.q, picked: c.picked, ...await inBook(c.book, c.q.id) }]); };
  const lesson = async (el) => {
    const board = el.closest('.wb'); // a whiteboard is copied as it stands, your teacher's words and all
    if (board) { const w = $('.wbi', board), pics = new Map(); for (const s of $$('svg', w)) if (!s.closest('.katex, button') && s.getClientRects().length) { const c = await drawn(s).catch(() => null); if (c) pics.set(s, c); } return C.screen(w, pics); }
    const l = A.taught.byId(A.parseRoute().q.id), [i, j] = $('.pad', el.closest('.paper')).dataset.inkKey.split('.'), p = l.parts[i], bits = V.lessonBits, b = await V.loadBook('lesson:' + l.id);
    return C.picture([{ html: await flat(j === 'n' ? `<h3>${A.esc(p.title || p.name)}</h3>${p.teach.map(bits.block).join('')}` : bits.ask(l, +i, +j) + bits.after(l, +i, +j)), pad: b.pads[i + '.' + j], over: b.over[i + '.' + j] }]);
  };
  const card = () => { const up = $('#flip').classList.contains('turned'), t = $('#flip .bk .ans').cloneNode(true); t.querySelectorAll('button').forEach((b) => b.replaceWith(b.textContent)); return C.picture([{ html: $('#flip .ask').innerHTML, pad: V.book('cards').pads[A.ui.review.cur], over: V.book('cards').over[A.ui.review.cur] }].concat(up ? { html: '<h4>The answer</h4>' + t.innerHTML } : [])); };
  const FROM = { 'papers/sit': paper, 'papers/mark': paper, 'quali/ranked': lap, climb: round, lesson, 'cards/study': card };
  A.acts.v4copy = (el) => { const f = FROM[A.parseRoute().key]; if (f) C.go(el, f(el)); };
  addEventListener('hashchange', C.shut);
})();
