/* The Test area (#/test, from the Pit wall): one page for every exam that has topics (a contingency, a school test or a real exam).
   Pick an exam on the strip, then Drills (one card per topic, with its grade) or Contingency (the mock, one paper over all its topics).
   Drills and mocks are normal papers (A.startPaper), so they are marked, rated and graded like any other; their results keep
   `shape` ('drill', 'mock:<exam id>') so progress shows here. The December assessment shapes (docs/dec-assessment-2026.md)
   stay under Maths, Drills. See docs/test-area.md. */
(function () {
  const A = window.A;
  const esc = A.esc;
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
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const marksOf = (qs) => qs.reduce((a, q) => a + A.qMarks(q), 0);
  const pcOf = (p) => (p.marks ? Math.round((p.got / p.marks) * 100) : 0);
  const today = () => A.dayKey(Date.now());
  const daysTo = (k) => A.daysBetweenKeys(today(), k);

  /* ---------- the December assessment shapes (Maths, kept under Drills) ---------- */
  const pool = (sh) => A.state.questions.filter((q) => q.subjectId === 'maths' && A.fmtOf(q) === 'exam' && q.type !== 'trace' && sh.match(q));
  const shapeTopics = (sh) => { const t = A.state.subjects.find((s) => s.id === 'maths').topics.find((x) => x.name.indexOf(sh.topic + ' ') === 0); return t ? [t.id] : []; };
  const doneShape = (id) => (A.state.papers || []).filter((p) => p.shape === id).sort((a, b) => b.ts - a.ts);

  // the rank you pick sets the paper's grade, so questions are chosen by rating around it (the same windows as Race sim papers)
  const RANKS = [['any', 'Any'], ['D', 'D'], ['C', 'C'], ['B', 'B'], ['A', 'A'], ['A*', 'A*'], ['S', 'S']];
  const RATE = { D: 1250, C: 1400, B: 1550, A: 1700, 'A*': 1900, S: 2050 };
  const rank = () => { const g = localStorage.getItem('arete.testRank') || 'A'; return RANKS.some((r) => r[0] === g) ? g : 'A'; };
  A.acts.tRank = (el) => { try { localStorage.setItem('arete.testRank', el.dataset.v); } catch (e) { /* blocked */ } A.render(); };
  const near = (q, g) => RATE[g] ? A.qRating(q) >= RATE[g] - 125 && A.qRating(q) <= RATE[g] + 175 : true;
  const startShape = (id, marks) => {
    const sh = A.testShapes.get(id), ids = shapeTopics(sh);
    const plan = A.paperPlan({ subjectId: 'maths', topicIds: ids, shape: id, marks, grade: rank() });
    if (!plan.qs.length) { A.toast('No questions for this shape yet'); return; }
    plan.qs.sort((a, b) => A.qRating(a) - A.qRating(b));
    A.startPaper(plan, { subjectId: 'maths', topicIds: ids, shape: id, grade: 'any' });
  };
  // the December mock: one block of questions per shape, in paper order, about 40 marks
  const startDecMock = () => {
    const qs = []; let marks = 0;
    SHAPES.filter((s) => s.mock).forEach((sh) => {
      const plan = A.paperPlan({ subjectId: 'maths', topicIds: shapeTopics(sh), shape: sh.id, marks: sh.mock, grade: rank() });
      plan.qs.forEach((q) => { if (qs.indexOf(q) < 0) { qs.push(q); marks += A.qMarks(q); } });
    });
    if (!qs.length) { A.toast('No questions yet'); return; }
    const ids = []; qs.forEach((q) => { if (ids.indexOf(q.topicId) < 0) ids.push(q.topicId); });
    A.startPaper({ qs, marks, minutes: Math.ceil(marks * 1.2 * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100)), rank: RATE[rank()] ? rank() : '', R: 0, on: marks }, { subjectId: 'maths', topicIds: ids, shape: 'mock', grade: rank() });
  };
  A.acts.tDrill = (el) => startShape(el.dataset.s, +el.dataset.m || 20);
  A.acts.tMock = startDecMock;

  const shapeCards = (g) => SHAPES.map((sh) => {
    const qs = pool(sh), m = marksOf(qs), unseen = qs.filter((x) => !x.paperAt).length, hist = doneShape(sh.id), last = hist.slice(0, 5).reverse();
    const avg = hist.length ? Math.round(hist.slice(0, 5).reduce((a, p) => a + pcOf(p), 0) / Math.min(5, hist.length)) : null;
    const t = A.topicGrade && shapeTopics(sh)[0] ? A.topicGrade(shapeTopics(sh)[0]) : null;
    return `<article class="panel col" style="flex:1 1 320px;gap:10px"><div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><span class="label" style="flex:1">${esc(sh.tag)} . ${esc(sh.topic)}</span>${t ? A.rankBadge(t.g, ' title="Topic grade"') : ''}</div>
      <h2 class="h3" style="margin:0">${esc(sh.name)}</h2>
      <div class="line"><span style="flex:1">In the bank</span><span class="num" style="font-size:16px">${plural(qs.length, 'question')}, ${m} marks</span></div>
      ${RATE[g] ? `<div class="line"><span style="flex:1">Near ${esc(g)} rank</span><span class="num" style="font-size:16px">${plural(qs.filter((x) => near(x, g)).length, 'question')}</span></div>` : ''}
      <div class="line"><span style="flex:1">Not yet sat in a paper</span><span class="num" style="font-size:16px">${unseen}</span></div>
      <div class="line"><span style="flex:1">Last ${last.length || 5} drills</span><span style="display:flex;gap:6px;align-items:center">${last.length ? last.map((p) => `<span class="tag2 ${pcOf(p) >= 70 ? 'ok' : pcOf(p) < 40 ? 'rust' : ''}">${pcOf(p)}%</span>`).join('') + `<span class="mono muted" style="font-size:12px">avg ${avg}%</span>` : '<span class="mono muted" style="font-size:12px">none yet</span>'}</span></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn sm" data-act="tDrill" data-s="${sh.id}" data-m="10" ${qs.length ? '' : 'disabled'}>Quick 10 marks</button><button class="btn sm ghost" data-act="tDrill" data-s="${sh.id}" data-m="20" ${qs.length ? '' : 'disabled'}>20 marks</button><button class="btn sm ghost" data-act="tDrill" data-s="${sh.id}" data-m="40" ${qs.length ? '' : 'disabled'}>40 marks</button></div></article>`;
  }).join('');
  const decHtml = (g) => {
    const mocks = doneShape('mock'), mockMarks = SHAPES.reduce((a, s) => a + s.mock, 0);
    return `<details class="panel sm"><summary style="cursor:pointer;min-height:44px;display:flex;align-items:center"><span class="label">December assessment shapes. Done on Thu 10 Dec, kept for practice</span></summary>
      <div style="display:flex;flex-direction:column;gap:18px;margin-top:12px"><div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center"><button class="btn sm" data-act="tMock">December mock, about ${mockMarks} marks</button>${mocks.length ? `<span class="mono muted" style="font-size:12px">Last: ${mocks.slice(0, 5).reverse().map((p) => p.got + '/' + p.marks).join(', ')}</span>` : ''}</div>
      <section class="row" style="align-items:stretch">${shapeCards(g)}</section></div></details>`;
  };

  /* ---------- exams, topics and starting a paper ---------- */
  const exams = () => (A.focusExams ? A.focusExams() : []);
  A.testNext = () => exams()[0] || null;
  const examById = (id) => (A.state.exams || []).find((x) => x.id === id);
  const tgtOf = (e) => e.target || (A.subject(e.subjectId) || {}).target || 'A';
  const codeOf = (n) => (/^[\d.]+ /.test(n) ? n.split(' ')[0] : '');
  const nameOf = (n) => (/^[\d.]+ /.test(n) ? n.slice(n.indexOf(' ') + 1) : n);
  const dayLeft = (e) => { const d = daysTo(e.date); return d === 0 ? 'Today' : d + (d === 1 ? ' day to go' : ' days to go'); };
  const dateText = (e) => new Date(A.fromKey(e.date)).toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
  const tipDate = (e) => (e.placeholder && e.placeholder === e.date ? ' (placeholder date, change it in Telos)' : '');
  const rows = (e) => {
    const ord = e.order || [], at = (id) => { const i = ord.indexOf(id); return i < 0 ? 1e9 : i; };
    return (e.topicIds || []).map((id) => ({ id, t: A.topic(id), g: A.topicGrade(id), ready: A.readiness(id, tgtOf(e)), pri: (e.priorityIds || []).indexOf(id) >= 0, stat: (e.stats || {})[id] || '' })).filter((z) => z.t)
      .sort((a, b) => (ord.length ? at(a.id) - at(b.id) : (b.pri - a.pri) || a.ready - b.ready));
  };
  const statLine = (z) => (z.stat ? `<div class="mono muted" style="font-size:11px;letter-spacing:0.04em">${esc(z.stat.toUpperCase())}</div>` : '');
  const href = (id, tab) => '#/test?exam=' + id + (tab && tab !== 'drills' ? '&tab=' + tab : '');
  A.acts.tTab = (el) => { location.hash = href(el.dataset.e, el.dataset.v); };

  const startDrill = (e, tid, marks) => {
    const plan = A.paperPlan({ subjectId: e.subjectId, topicIds: [tid], marks, grade: rank() });
    if (!plan.qs.length) { A.toast('No questions for this topic yet'); return; }
    plan.qs.sort((a, b) => A.qRating(a) - A.qRating(b));
    A.startPaper(plan, { subjectId: e.subjectId, topicIds: [tid], shape: 'drill', grade: 'any' });
  };
  // the contingency: one paper over every topic of the exam, its marks and the subject's own pace (papers.js A.PAPER_PACE)
  const startContingency = (e) => {
    const marks = e.marks || 100, pri = (e.priorityIds || []).filter((id) => (e.topicIds || []).indexOf(id) >= 0), rest = (e.topicIds || []).filter((id) => pri.indexOf(id) < 0);
    let plan;
    if (pri.length && rest.length) {
      // priority topics get 60% of the marks, the rest of the paper's topics 40%
      const a = A.paperPlan({ subjectId: e.subjectId, topicIds: pri, marks: Math.round(marks * 0.6), grade: rank() }), b = A.paperPlan({ subjectId: e.subjectId, topicIds: rest, marks: Math.round(marks * 0.4), grade: rank() });
      const qs = a.qs.concat(b.qs.filter((q) => a.qs.indexOf(q) < 0)).sort((x, y) => A.qRating(x) - A.qRating(y)), tot = marksOf(qs);
      plan = { qs, marks: tot, minutes: Math.ceil(tot * (A.PAPER_PACE[e.subjectId] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100)), rank: a.rank || b.rank, R: a.R, on: a.on + b.on };
    } else plan = A.paperPlan({ subjectId: e.subjectId, topicIds: e.topicIds, marks, grade: rank() });
    if (!plan.qs.length) { A.toast('No questions for these topics yet'); return; }
    const ids = []; plan.qs.forEach((q) => { if (ids.indexOf(q.topicId) < 0) ids.push(q.topicId); });
    A.startPaper(plan, { subjectId: e.subjectId, topicIds: ids, shape: 'mock:' + e.id, grade: rank() });
  };
  A.acts.tDrillT = (el) => { const e = examById(el.dataset.e); if (e) startDrill(e, el.dataset.t, +el.dataset.m || 20); };
  A.acts.tContingency = (el) => { const e = examById(el.dataset.e); if (e) startContingency(e); };

  const topicCard = (e, z, g) => {
    const qs = A.paperPool({ subjectId: e.subjectId, topicIds: [z.id] }), m = marksOf(qs), unseen = qs.filter((x) => !x.paperAt).length;
    const hist = (A.state.papers || []).filter((p) => p.shape === 'drill' && (p.topicIds || [p.topicId]).length === 1 && (p.topicIds || [p.topicId])[0] === z.id).sort((a, b) => b.ts - a.ts), last = hist.slice(0, 3).reverse();
    const deck = A.fc.deckFor(e.subjectId, z.id), cards = A.fc.topicCards(z.id).length, cn = A.fc.counts(deck), due = cn.new + cn.learn + cn.review;
    const name = z.t.topic.name, p = Math.round(z.ready * 100);
    const drill = (n, cls) => `<button class="btn sm ${cls}" data-act="tDrillT" data-e="${e.id}" data-t="${z.id}" data-m="${n}">${n === 10 ? 'Quick 10 marks' : n + ' marks'}</button>`;
    return `<article class="panel col" style="flex:1 1 320px;gap:10px"><div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><span class="label" style="flex:1">${z.pri ? 'PRIORITY . ' : ''}${esc(z.t.topic.group || '')}${codeOf(name) ? ' . ' + esc(codeOf(name)) : ''}</span>${A.gradeRing(z.g)}</div>
      <h2 class="h3" style="margin:0">${esc(nameOf(name))}</h2>${statLine(z)}
      <div class="line"><span style="flex:1">Ready for ${esc(tgtOf(e))}</span><span class="num" style="font-size:16px">${p}%</span></div>
      <div class="line"><span style="flex:1">In the bank</span><span class="num" style="font-size:16px">${qs.length ? plural(qs.length, 'question') + ', ' + m + ' marks' : 'none yet'}</span></div>
      ${qs.length && RATE[g] ? `<div class="line"><span style="flex:1">Near ${esc(g)} rank</span><span class="num" style="font-size:16px">${plural(qs.filter((x) => near(x, g)).length, 'question')}</span></div><div class="line"><span style="flex:1">Not yet sat in a paper</span><span class="num" style="font-size:16px">${unseen}</span></div>` : ''}
      <div class="line"><span style="flex:1">Cards</span><span class="num" style="font-size:16px">${cards ? due + ' due of ' + cards : 'no deck yet'}</span></div>
      <div class="line"><span style="flex:1">Last drills</span><span style="display:flex;gap:6px;align-items:center">${last.length ? last.map((x) => `<span class="tag2 ${pcOf(x) >= 70 ? 'ok' : pcOf(x) < 40 ? 'rust' : ''}">${pcOf(x)}%</span>`).join('') : '<span class="mono muted" style="font-size:12px">none yet</span>'}</span></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">${qs.length ? drill(10, '') + drill(20, 'ghost') + drill(40, 'ghost') : ''}${cards ? `<button class="btn sm ${qs.length ? 'ghost' : ''}" data-act="fcStudy" data-deck="${esc(deck)}" ${due ? '' : 'disabled'}>Study cards</button>` : `<a class="btn sm ${qs.length ? 'ghost' : ''}" href="#/cards/topic?id=${z.id}">${qs.length ? 'Cards' : 'Make the cards'}</a>`}</div></article>`;
  };
  const topicRow = (e, z) => {
    const name = z.t.topic.name, p = Math.round(z.ready * 100), tone = p >= 75 ? 'ok' : p < 45 ? 'bad' : 'am';
    return `<div class="line" style="flex-wrap:wrap"><div style="flex:1 1 220px;min-width:0"><div style="font-size:16px;font-weight:600">${esc(nameOf(name))}</div><div class="mono muted" style="font-size:11px">${z.pri ? 'PRIORITY . ' : ''}${esc((z.t.topic.group || '').toUpperCase())}${codeOf(name) ? ' . ' + esc(codeOf(name)) : ''}</div>${statLine(z)}</div>
      ${A.gradeRing(z.g)}<span class="rdy"><span class="bar"><i class="${tone}" style="width:${Math.max(2, p)}%"></i></span><span class="mono">${p}% READY</span></span>
      <button class="btn ghost sm" data-act="tDrillT" data-e="${e.id}" data-t="${z.id}" data-m="20">Drill 20</button></div>`;
  };

  const strip = (list, cur) => `<section class="row" style="gap:16px">${list.map((e) => {
    const s = A.subject(e.subjectId), on = e.id === cur.id, p = Math.round(A.examReadiness(e) * 100);
    return `<a class="panel" href="${href(e.id)}" ${on ? 'aria-current="true"' : ''} style="flex:1 1 260px;text-align:left;color:var(--text);gap:8px;padding:20px 24px;text-decoration:none;${on ? 'border-color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset;' : ''}">
      <div style="display:flex;align-items:center;gap:10px"><span class="label" style="flex:1;color:${s ? s.color : 'inherit'}">${esc((s ? s.name : '').toUpperCase())}${e.paper ? ' . ' + esc(e.paper.toUpperCase()) : ''}</span><span class="mono muted" style="font-size:12px">${p}% READY</span></div>
      <span class="h3">${esc(e.name)}</span><span class="num" style="font-size:16px">${esc(dayLeft(e))}</span></a>`;
  }).join('')}</section>`;

  const contingency = (e) => {
    const marks = e.marks || 100, pl = A.paperPool({ subjectId: e.subjectId, topicIds: e.topicIds }), have = marksOf(pl), mocks = (A.state.papers || []).filter((p) => p.shape === 'mock:' + e.id).sort((a, b) => b.ts - a.ts);
    const groups = {}, order = []; (e.topicIds || []).forEach((id) => { const t = A.topic(id); if (!t) return; const k = t.topic.group || 'Topics'; if (!groups[k]) { groups[k] = 0; order.push(k); } groups[k]++; });
    const lines = e.parts || order.map((k) => ({ a: k, b: plural(groups[k], 'topic') }));
    const mins = Math.ceil(marks * (A.PAPER_PACE[e.subjectId] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100));
    return `<section class="panel col out" style="gap:12px"><span class="label">${esc(A.subject(e.subjectId).name)} contingency</span><h2 class="h3" style="margin:0">The whole paper, ${marks} marks</h2>
      <p class="note" style="margin:0">One paper over every topic on this exam, timed at the real pace (${Math.floor(mins / 60)} h ${mins % 60} min with your extra time) and rated around the rank above. It is marked like any other paper and counts towards your grades.</p>
      <div style="display:flex;flex-direction:column">${lines.map((m) => `<div class="line"><span style="flex:1">${esc(m.a)}</span><span class="num" style="font-size:16px">${esc(m.b)}</span></div>`).join('')}
        ${(e.priorityIds || []).length ? `<div class="line"><span style="flex:1">Priority topics get 60% of the marks</span><span class="num" style="font-size:16px">${e.priorityIds.length} of ${(e.topicIds || []).length} topics</span></div>` : ''}
        <div class="line"><span style="flex:1">Marks of questions in the bank for these topics</span><span class="num" style="font-size:16px">${have} of ${marks}</span></div></div>
      ${have < marks ? `<p class="note" style="margin:0">The bank is short of a full ${marks} marks, so the paper will be shorter until more questions are added.</p>` : ''}
      <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center"><button class="btn" data-act="tContingency" data-e="${e.id}" ${have ? '' : 'disabled'}>Sit the ${esc(A.subject(e.subjectId).name)} contingency</button>${mocks.length ? `<span class="mono muted" style="font-size:12px">Last attempts: ${mocks.slice(0, 5).reverse().map((p) => p.got + '/' + p.marks).join(', ')}</span>` : '<span class="mono muted" style="font-size:12px">None sat yet</span>'}</div></section>`;
  };

  A.routes.test = {
    render(q) {
      const list = exams();
      if (!list.length) return `<section class="panel"><div class="label"><a href="#/pitwall" style="color:inherit">Pit wall</a>. Test area</div><h1 class="h1" style="margin-top:6px">No exam to lock in yet</h1><p class="note">The Test area lists every exam that has topics. Add an exam in Telos, then pick its topics on the Countdown page.</p><div><a class="btn" href="#/telos">Telos</a></div></section>`;
      const e = list.find((x) => x.id === q.exam) || list[0], tab = q.tab === 'mock' ? 'mock' : 'drills', g = rank(), rs = rows(e), s = A.subject(e.subjectId);
      const cards = rs.slice(0, 6).map((z) => topicCard(e, z, g)).join(''), rest = rs.slice(6);
      const tabs = [['drills', 'Drills'], ['mock', (s ? s.name : '') + ' contingency']].map((t) => `<button class="${tab === t[0] ? 'on' : ''}" data-act="tTab" data-e="${e.id}" data-v="${t[0]}" aria-pressed="${tab === t[0]}">${t[1]}</button>`).join('');
      return `<section><div class="label"><a href="#/pitwall" style="color:inherit">Pit wall</a>. Test area</div><h1 class="h1" style="margin-top:6px">${esc(e.name)}. <em>Lock in.</em></h1>
        <p class="soft" style="font-size:16px;line-height:1.55;margin-top:12px;max-width:680px">${esc(dateText(e))}${esc(tipDate(e))}. ${e.note ? esc(e.note) + ' ' : ''}Pick a rank, then a topic and a length, or sit the ${esc(s ? s.name : '')} contingency.</p></section>
        ${strip(list, e)}
        <section class="panel" style="gap:12px"><div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">View</span><div class="seg" role="group" aria-label="View">${tabs}</div><span style="flex:1"></span><span class="label">Rank of the drills</span><div class="seg pseg" role="group" aria-label="Rank">${RANKS.map((r) => `<button class="${r[0] === g ? 'on' : ''}" data-act="tRank" data-v="${r[0]}">${r[1]}</button>`).join('')}</div></div>
          <p class="note" style="margin:0">Drills and the ${esc(s ? s.name : '')} contingency pick questions rated around this rank (B about 1550, A 1700, A* 1900, S above). If the bank is thin there, the nearest questions fill in. ${e.order ? 'Topics are in order of importance.' : 'Least ready topics come first.'} Target ${esc(tgtOf(e))}.</p></section>
        ${tab === 'mock' ? contingency(e) : `<section class="row" style="align-items:stretch">${cards || '<p class="note">No topics picked yet.</p>'}</section>
          ${rest.length ? `<details class="panel sm"><summary style="cursor:pointer;min-height:44px;display:flex;align-items:center"><span class="label">${rest.length} more ${rest.length === 1 ? 'topic' : 'topics'}${e.order ? ', in order of importance' : ', most ready last'}</span></summary><div style="margin-top:10px">${rest.map((z) => topicRow(e, z)).join('')}</div></details>` : ''}
          ${e.leftOff ? `<p class="note" style="margin:0">${esc(e.leftOff)}</p>` : ''}
          ${e.subjectId === 'maths' ? decHtml(g) : ''}`}
        <p class="note" style="margin:0"><a href="#/countdown?id=${e.id}">Change the topics or the target</a> on the Countdown page, or <a href="#/telos">add another exam</a> in Telos. Any exam with topics shows up here.</p>`;
    }
  };
  A.routes.test.nav = 'pitwall';
})();
