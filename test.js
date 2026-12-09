/* The Test area (#/test, from the Pit wall): drills built from the question shapes on the December assessment (Thu 10 Dec 2026).
   The shapes are listed in docs/dec-assessment-2026.md. A drill is a normal paper (A.startPaper) built only from one shape,
   so it is marked, rated and graded like any other, and its result is kept with `shape` so progress shows here. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const TEST_DAY = '2026-12-10';
  const txt = (q) => [q.q, q.explanation].concat((q.parts || []).map((p) => p.q), (q.scheme || []).map((r) => r[1])).join(' ');
  const inTopic = (q, id) => String(q.topicId || '').indexOf('m-' + id + '-') === 0;
  // the shapes, in the order they are likely to sit on the paper. `marks` is what a drill asks for, `part` is the share of the 40 mark mock
  const SHAPES = [
    { id: 'prod', name: 'Product rule: stationary points', tag: 'Q1', topic: '1.7.3', mock: 7, note: 'Differentiate with the product rule, set dy/dx = 0, find the stationary point or points (x or the coordinates), often with e^x or ln x.',
      match: (q) => inTopic(q, '1-7-3') && (q.subtopic === 'Product rule' || /product rule/i.test(txt(q))) && /stationary|turning point|maximum|minimum/i.test(txt(q)) },
    { id: 'prodall', name: 'Product rule: other', tag: 'Q1', topic: '1.7.3', mock: 0, note: 'Product rule without stationary points: tangents, normals, show that.',
      match: (q) => inTopic(q, '1-7-3') && (q.subtopic === 'Product rule' || /product rule/i.test(txt(q))) && !A.testShapes.get('prod').match(q) },
    { id: 'trigsub', name: 'Trig substitution', tag: '7 marks', topic: '1.8.4', mock: 7, note: 'x = 2 sin u or 2 cos u. Find dx/du, change the limits, use the identity, integrate. Harder than it looks, so do many.',
      match: (q) => inTopic(q, '1-8-4') && /\bx = *-?\d*\s*(sin|cos|tan)\b|\bx = *\d*\s*(sin|cos|tan)\s*(theta|u)/i.test(txt(q)) },
    { id: 'sub', name: 'Other substitutions', tag: 'Integration', topic: '1.8.4', mock: 0, note: 'Every other integration by substitution: u = a function of x, definite and indefinite.',
      match: (q) => inTopic(q, '1-8-4') && q.subtopic === 'Integration by substitution' && !A.testShapes.get('trigsub').match(q) },
    { id: 'binunk', name: 'Binomial: find a and b', tag: 'Year 2', topic: '1.4.6', mock: 8, note: '(a + bx)^(1/3) with the first two terms given. The first term gives a by cubing, the next coefficient gives b, then the x^2 term and validity.',
      match: (q) => inTopic(q, '1-4-6') && /\((a|ax) [+-] (b|bx)\)\^\(?1\/3\)?/.test(q.q) && /first two terms/.test(q.q) && q.q.indexOf('(1 + 2x)') < 0 },
    { id: 'binvar', name: 'Binomial: other find a and b', tag: 'Year 2', topic: '1.4.6', mock: 0, note: 'Other powers, given x^2 coefficients, ratios of coefficients, and one with an extra bracket.',
      match: (q) => inTopic(q, '1-4-6') && (q.subtopic === 'Finding unknowns' || /Finding a and b/.test(q.detail || '')) && !A.testShapes.get('binunk').match(q) },
    { id: 'bin', name: 'Binomial: everything', tag: 'Year 2', topic: '1.4.6', mock: 0, note: 'Expansions for any rational n, validity, approximations, partial fractions.',
      match: (q) => inTopic(q, '1-4-6') },
    { id: 'geo', name: 'Geometric series', tag: 'Sequences', topic: '1.4.4', mock: 8, note: 'nth term, sum, sum to infinity, convergence, and contexts like savings and depreciation.',
      match: (q) => inTopic(q, '1-4-4') },
    { id: 'imp', name: 'Implicit differentiation', tag: 'Calculus', topic: '1.7.4', mock: 6, note: 'dy/dx from an equation in x and y, then a tangent, normal or stationary points.',
      match: (q) => inTopic(q, '1-7-4') && q.subtopic === 'Implicit differentiation' },
    { id: 'normlim', name: 'Normal: upper and lower limits', tag: 'Short', topic: '2.4.1', mock: 0, note: 'Find the limits that enclose the middle p% or a stated probability, then a probability between them.',
      match: (q) => inTopic(q, '2-4-1') && /Upper and lower limits/.test(q.detail || '') },
    { id: 'norm', name: 'Normal distribution', tag: 'Short', topic: '2.4.1', mock: 4, note: 'The one short question: probabilities, inverse normal, find mu or sigma.',
      match: (q) => inTopic(q, '2-4-1') }
  ];
  A.testShapes = { list: SHAPES, get: (id) => SHAPES.find((s) => s.id === id) };
  const pool = (sh) => A.state.questions.filter((q) => q.subjectId === 'maths' && A.fmtOf(q) === 'exam' && q.type !== 'trace' && sh.match(q));
  const topicIds = (sh) => { const t = A.state.subjects.find((s) => s.id === 'maths').topics.find((x) => x.name.indexOf(sh.topic + ' ') === 0); return t ? [t.id] : []; };
  const marksOf = (qs) => qs.reduce((a, q) => a + A.qMarks(q), 0);
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const done = (id) => (A.state.papers || []).filter((p) => p.shape === id).sort((a, b) => b.ts - a.ts);
  const pcOf = (p) => (p.marks ? Math.round((p.got / p.marks) * 100) : 0);
  const left = () => { const ms = new Date(TEST_DAY + 'T09:00:00') - Date.now(); if (ms <= 0) return 'The test is today or past'; const h = Math.floor(ms / 3600000), d = Math.floor(h / 24); return d ? d + ' d ' + (h % 24) + ' h to go' : h + ' h to go'; };

  // the rank you pick sets the paper's grade, so questions are chosen by rating around it (the same windows as Race sim papers)
  const RANKS = [['any', 'Any'], ['D', 'D'], ['C', 'C'], ['B', 'B'], ['A', 'A'], ['A*', 'A*'], ['S', 'S']];
  const RATE = { D: 1250, C: 1400, B: 1550, A: 1700, 'A*': 1900, S: 2050 };
  const rank = () => { const g = localStorage.getItem('arete.testRank') || 'A'; return RANKS.some((r) => r[0] === g) ? g : 'A'; };
  A.acts.tRank = (el) => { try { localStorage.setItem('arete.testRank', el.dataset.v); } catch (e) { /* blocked */ } A.render(); };
  const near = (q, g) => RATE[g] ? A.qRating(q) >= RATE[g] - 125 && A.qRating(q) <= RATE[g] + 175 : true;
  const startShape = (id, marks) => {
    const sh = A.testShapes.get(id), ids = topicIds(sh);
    const plan = A.paperPlan({ subjectId: 'maths', topicIds: ids, shape: id, marks, grade: rank() });
    if (!plan.qs.length) { A.toast('No questions for this shape yet'); return; }
    plan.qs.sort((a, b) => A.qRating(a) - A.qRating(b));
    A.startPaper(plan, { subjectId: 'maths', topicIds: ids, shape: id, grade: 'any' });
  };
  // the mock: one block of questions per shape, in paper order, about 40 marks
  const startMock = () => {
    const qs = []; let marks = 0;
    SHAPES.filter((s) => s.mock).forEach((sh) => {
      const plan = A.paperPlan({ subjectId: 'maths', topicIds: topicIds(sh), shape: sh.id, marks: sh.mock, grade: rank() });
      plan.qs.forEach((q) => { if (qs.indexOf(q) < 0) { qs.push(q); marks += A.qMarks(q); } });
    });
    if (!qs.length) { A.toast('No questions yet'); return; }
    const ids = []; qs.forEach((q) => { if (ids.indexOf(q.topicId) < 0) ids.push(q.topicId); });
    A.startPaper({ qs, marks, minutes: Math.ceil(marks * 1.2 * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100)), rank: RATE[rank()] ? rank() : '', R: 0, on: marks }, { subjectId: 'maths', topicIds: ids, shape: 'mock', grade: rank() });
  };
  A.acts.tDrill = (el) => startShape(el.dataset.s, +el.dataset.m || 20);
  A.acts.tMock = startMock;

  A.routes.test = {
    render() {
      const g = rank();
      const cards = SHAPES.map((sh) => {
        const qs = pool(sh), m = marksOf(qs), unseen = qs.filter((q) => !q.paperAt).length, hist = done(sh.id), last = hist.slice(0, 5).reverse();
        const avg = hist.length ? Math.round(hist.slice(0, 5).reduce((a, p) => a + pcOf(p), 0) / Math.min(5, hist.length)) : null;
        const t = A.topicGrade && topicIds(sh)[0] ? A.topicGrade(topicIds(sh)[0]) : null;
        return `<article class="panel col" style="flex:1 1 320px;gap:10px"><div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><span class="label" style="flex:1">${esc(sh.tag)} . ${esc(sh.topic)}</span>${t ? A.rankBadge(t.g, ' title="Topic grade"') : ''}</div>
          <h2 class="h3" style="margin:0">${esc(sh.name)}</h2>
          <div class="line"><span style="flex:1">In the bank</span><span class="num" style="font-size:16px">${plural(qs.length, 'question')}, ${m} marks</span></div>
          ${RATE[g] ? `<div class="line"><span style="flex:1">Near ${esc(g)} rank</span><span class="num" style="font-size:16px">${plural(qs.filter((q) => near(q, g)).length, 'question')}</span></div>` : ''}
          <div class="line"><span style="flex:1">Not yet sat in a paper</span><span class="num" style="font-size:16px">${unseen}</span></div>
          <div class="line"><span style="flex:1">Last ${last.length || 5} drills</span><span style="display:flex;gap:6px;align-items:center">${last.length ? last.map((p) => `<span class="tag2 ${pcOf(p) >= 70 ? 'ok' : pcOf(p) < 40 ? 'rust' : ''}">${pcOf(p)}%</span>`).join('') + `<span class="mono muted" style="font-size:12px">avg ${avg}%</span>` : '<span class="mono muted" style="font-size:12px">none yet</span>'}</span></div>
          <div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn sm" data-act="tDrill" data-s="${sh.id}" data-m="10" ${qs.length ? '' : 'disabled'}>Quick 10 marks</button><button class="btn sm ghost" data-act="tDrill" data-s="${sh.id}" data-m="20" ${qs.length ? '' : 'disabled'}>20 marks</button><button class="btn sm ghost" data-act="tDrill" data-s="${sh.id}" data-m="40" ${qs.length ? '' : 'disabled'}>40 marks</button></div></article>`;
      }).join('');
      const mocks = done('mock'), mockMarks = SHAPES.reduce((a, s) => a + s.mock, 0);
      return `<section><div class="label"><a href="#/pitwall" style="color:inherit">Pit wall</a>. Test area</div><h1 class="h1" style="margin-top:6px">December assessment. <em>Lock in.</em></h1>
        <p class="soft" style="font-size:16px;line-height:1.55;margin-top:12px;max-width:640px">Thu 10 Dec, 40 marks, 50 minutes. ${esc(left())}. Pick a rank, then pick a shape and a length: you get a paper of only those questions, marked and rated like any race sim.</p></section>
        <section class="panel" style="gap:12px"><div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Rank of the drills</span><div class="seg pseg" role="group" aria-label="Rank">${RANKS.map((r) => `<button class="${r[0] === g ? 'on' : ''}" data-act="tRank" data-v="${r[0]}">${r[1]}</button>`).join('')}</div></div>
          <p class="note" style="margin:0">Drills and the mock pick questions rated around this rank (B about 1550, A 1700, A* 1900, S above). If the bank is thin there, the nearest questions fill in, and the paper is labelled with the rank you picked.</p></section>
        <section class="panel col out" style="gap:12px"><span class="label">Full mock</span><h2 class="h3" style="margin:0">One of every shape, about ${mockMarks} marks</h2>
          <p class="note" style="margin:0">Product rule first, then the 7 mark substitution, binomial, geometric series, implicit differentiation and one short normal question. Timed at 1.2 minutes a mark.</p>
          <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center"><button class="btn" data-act="tMock">Start the mock</button>${mocks.length ? `<span class="mono muted" style="font-size:12px">Last mocks: ${mocks.slice(0, 5).reverse().map((p) => p.got + '/' + p.marks).join(', ')}</span>` : ''}</div></section>
        <section class="row" style="align-items:stretch">${cards}</section>`;
    }
  };
  A.routes.test.nav = 'pitwall';
})();
