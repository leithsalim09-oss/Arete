/* The exam formula booklet beside a Maths lesson: a small window you can move and resize, opened from the top bar. The booklet itself is
   space/formulas.js, the same one as in Space. It is the exam's, not the teacher's, and says so. */
(function () {
  const A = window.A, V = A.v4, T = A.taught, icon = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`, SIGMA = '<path d="M17.5 7V4.500H6.500L13 12l-6.500 7.500h11V17"/>';
  const kept = () => { try { return JSON.parse(localStorage.getItem('arete-formulas')) || {}; } catch (_) { return {}; } }, keep = (o) => { try { localStorage.setItem('arete-formulas', JSON.stringify({ ...kept(), ...o })); } catch (_) { /* blocked */ } };
  const lesson = () => (V.key() === 'lesson' && T.byId(A.parseRoute().q.id)) || null; let el = null, of = null;
  V.formulaButton = () => { const l = lesson(); return l && l.subject === 'maths' ? `<button class="lookb formb" data-act="v8forms" aria-label="Formula booklet" aria-expanded="${!!el}">${icon(SIGMA)}<span>Formulas</span></button>` : ''; };
  const shown = () => V.$$('.formb').forEach((b) => b.setAttribute('aria-expanded', !!el));
  const close = () => { if (!el) return; el.remove(); el = null; of = null; shown(); };
  const put = (b) => { // kept on the screen
    const top = 76, w = Math.max(280, Math.min(b.w, innerWidth - 12)), h = Math.max(220, Math.min(b.h, innerHeight - top - 8)), x = Math.max(6, Math.min(b.x, innerWidth - w - 6)), y = Math.max(top, Math.min(b.y, innerHeight - h - 8));
    Object.assign(el.style, { width: w + 'px', height: h + 'px', left: x + 'px', top: y + 'px' }); return { x, y, w, h };
  };
  const place = () => { const r = el.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  const pull = (h, move) => h.addEventListener('pointerdown', (e) => {
    if (e.button || e.target.closest('header button')) return; e.preventDefault(); const s = place(), id = e.pointerId; h.setPointerCapture(id);
    const go = (v) => { if (v.pointerId === id && el) put(move(s, v.clientX - e.clientX, v.clientY - e.clientY)); }, end = (v) => { if (v.pointerId !== id) return; h.removeEventListener('pointermove', go); h.removeEventListener('lostpointercapture', end); if (el) keep({ at: place() }); };
    h.addEventListener('pointermove', go); h.addEventListener('lostpointercapture', end);
  });
  const open = async () => {
    const l = lesson(); if (!l || !(await A.loadKatex())) { if (l) A.toast('The formulas didn’t load. Try again.'); return; } if (el || lesson() !== l) return; const big = innerWidth > 760, k = kept();
    el = document.createElement('section'); el.id = 'formulas'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Formula booklet'); of = l.id;
    el.innerHTML = `<header><b>Exam formula booklet</b><button class="moon" aria-label="Dark paper" title="Dark paper">${icon('<path d="M19.500 14.500A8 8 0 0 1 9.500 4.500a8 8 0 1 0 10 10z"/>')}</button><button class="x" aria-label="Close" title="Close">${icon('<path d="M6 6l12 12M18 6 6 18"/>')}</button></header><div class="in"></div><i class="grip"></i>`; document.body.append(el);
    put(big && k.at ? k.at : big ? { x: innerWidth - 480, y: 96, w: 460, h: Math.min(620, innerHeight - 120) } : { x: 6, y: innerHeight, w: innerWidth, h: innerHeight * 0.55 });
    const codes = T.topicsOf(l).map((t) => (/^[\d.]+(?= )/.exec(t.name) || [''])[0]).filter(Boolean), book = window.FormulaBook(V.$('.in', el), { codes, note: 'For this lesson', dark: !!k.dark });
    V.$('.moon', el).onclick = () => keep({ dark: book.dark() }); V.$('.x', el).onclick = close; pull(V.$('header', el), (s, x, y) => ({ ...s, x: s.x + x, y: s.y + y })); pull(V.$('.grip', el), (s, x, y) => ({ ...s, w: s.w + x, h: s.h + y })); shown();
  };
  A.acts.v8forms = () => (el ? close() : open());
  addEventListener('hashchange', () => { const l = lesson(); if (el && (!l || l.id !== of)) close(); });
  addEventListener('resize', () => { if (el) put(place()); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && el && el.contains(document.activeElement)) { e.stopImmediatePropagation(); close(); } }, true);
})();
