/* The Test area (#/test, from the Pit wall): one page for every exam that has topics (a mock, a school test or a real exam).
   Pick an exam on the strip, then Drills (one card per topic, with its grade) or Race Simulator (one paper over all its topics).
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

  // the rank you pick sets the paper's grade. Next up, the usual one, asks each topic at the grade it is climbing to (papers.js)
  const RANKS = [['next', 'Next up'], ['any', 'Any'], ['B', 'B'], ['A', 'A'], ['A*', 'A*'], ['S', 'S']];
  const RATE = { B: 1550, A: 1700, 'A*': 1900, S: 2050 };
  const rank = () => { const g = localStorage.getItem('arete.paperRank'); return RANKS.some((r) => r[0] === g) ? g : 'next'; };
  A.acts.tRank = (el) => { try { localStorage.setItem('arete.paperRank', el.dataset.v); } catch (e) { /* blocked */ } A.render(); };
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
    A.startPaper({ qs, marks, minutes: Math.ceil(marks * 1.2 * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100)), rank: RATE[rank()] ? rank() : rank() === 'next' ? A.nextRank(qs) : '', R: 0, on: marks }, { subjectId: 'maths', topicIds: ids, shape: 'mock', grade: rank() });
  };
  A.acts.tDrill = (el) => startShape(el.dataset.s, +el.dataset.m || 20);
  A.acts.tMock = startDecMock;

  const shapeCards = (g) => SHAPES.map((sh) => {
    const qs = pool(sh), m = marksOf(qs), unseen = qs.filter((x) => !x.paperAt).length, hist = doneShape(sh.id), last = hist.slice(0, 5).reverse();
    const avg = hist.length ? Math.round(hist.slice(0, 5).reduce((a, p) => a + pcOf(p), 0) / Math.min(5, hist.length)) : null;
    const topicId = shapeTopics(sh)[0], t = topicId ? A.topicGrade(topicId) : null;
    const lesson = sh.topic === '1.7.3' ? 'Product rule' : sh.topic === '1.8.4' ? 'Integration by substitution' : sh.name;
    return `<article class="panel col" style="flex:1 1 320px;gap:10px"><div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><span class="label" style="flex:1">${esc(sh.tag)} . ${esc(sh.topic)}</span>${t ? A.rankBadge(t.g, ' title="Topic grade"') : ''}</div>
      <h2 class="h3" style="margin:0">${esc(sh.name)}</h2>
      ${A.lessonLinks(topicId, lesson, sh.name)}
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
  // every exam with topics, in the subjects' own order (Maths, Comp Sci, Economics), so no subject leads just for being a day earlier
  const exams = () => { const ord = A.state.subjects.map((x) => x.id); return (A.focusExams ? A.focusExams() : []).slice().sort((a, b) => ord.indexOf(a.subjectId) - ord.indexOf(b.subjectId) || (a.date < b.date ? -1 : 1)); };
  A.testNext = () => exams()[0] || null;
  const examById = (id) => (A.state.exams || []).find((x) => x.id === id);
  const tgtOf = (e) => e.target || (A.subject(e.subjectId) || {}).target || 'A';
  const codeOf = (n) => (/^[\d.]+ /.test(n) ? n.split(' ')[0] : '');
  const nameOf = (n) => (/^[\d.]+ /.test(n) ? n.slice(n.indexOf(' ') + 1) : n);
  const rows = (e) => {
    const ord = e.order || [], at = (id) => { const i = ord.indexOf(id); return i < 0 ? 1e9 : i; };
    return (e.topicIds || []).map((id) => ({ id, t: A.topic(id), g: A.topicGrade(id), ready: A.readiness(id, tgtOf(e)), pri: (e.priorityIds || []).indexOf(id) >= 0, stat: (e.stats || {})[id] || '' })).filter((z) => z.t)
      .sort((a, b) => (ord.length ? at(a.id) - at(b.id) : (b.pri - a.pri) || a.ready - b.ready));
  };
  const statLine = (z) => (z.stat ? `<div class="mono muted" style="font-size:11px;letter-spacing:0.04em">${esc(z.stat.toUpperCase())}</div>` : '');
  const href = (id, tab) => '#/test/list?exam=' + id + (tab && tab !== 'drills' ? '&tab=' + tab : '');
  A.acts.tTab = (el) => { location.hash = href(el.dataset.e, el.dataset.v); };

  const startDrill = (e, tid, marks, sub = '') => {
    const plan = A.paperPlan({ subjectId: e.subjectId, topicIds: [tid], sub, marks, grade: rank() });
    if (!plan.qs.length) { A.toast('No questions for this topic yet'); return; }
    plan.qs.sort((a, b) => A.qRating(a) - A.qRating(b));
    A.startPaper(plan, { subjectId: e.subjectId, topicIds: [tid], sub, shape: 'drill', grade: 'any' });
  };
  // Economics mock (mocks.js `pairs`): one 40-mark data context and one 40-mark essay pair, one micro and one macro, like
  // the school's paper. Options come from the mock bank (packs-econ-mock.js); ones not sat for longest go first.
  const pairPlan = (e) => {
    const pool = A.paperPool({ subjectId: e.subjectId, topicIds: e.topicIds, noMcq: true }).filter((q) => A.qMarks(q) === 40);
    const kind = (q) => ((q.parts || []).length === 4 ? 'A' : (q.parts || []).length === 2 ? 'B' : ''), half = (q) => ((A.topic(q.topicId) || {}).topic || {}).group === 'Macroeconomics' ? 'macro' : 'micro';
    const fresh = (l) => l.map((q) => ({ q, k: (q.paperAt || 0) + Math.random() * 864e5 })).sort((x, y) => x.k - y.k).map((z) => z.q);
    const A1 = fresh(pool.filter((q) => kind(q) === 'A')), B1 = fresh(pool.filter((q) => kind(q) === 'B'));
    const a = A1[0], b = a && B1.find((q) => half(q) !== half(a));
    if (!a || !b) return null;
    const qs = [a, b], tot = marksOf(qs), avg = (A.qRating(a) + A.qRating(b)) / 2;
    return { qs, marks: tot, minutes: Math.ceil(tot * (A.PAPER_PACE[e.subjectId] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100)), rank: A.rankOf(avg), R: 0, on: 0 };
  };
  // the mock: one paper over every topic of the exam, its marks and the subject's own pace (papers.js A.PAPER_PACE)
  const startMock = (e) => {
    const paired = e.pairs && pairPlan(e);
    if (paired) { A.startPaper(paired, { subjectId: e.subjectId, topicIds: paired.qs.map((q) => q.topicId), shape: 'mock:' + e.id, grade: rank() }); return; }
    const marks = e.marks || 100, pri = (e.priorityIds || []).filter((id) => (e.topicIds || []).indexOf(id) >= 0), rest = (e.topicIds || []).filter((id) => pri.indexOf(id) < 0);
    let plan;
    if (pri.length && rest.length) {
      // priority topics get 60% of the marks, the rest of the paper's topics 40%
      const a = A.paperPlan({ subjectId: e.subjectId, topicIds: pri, marks: Math.round(marks * 0.6), grade: rank(), noMcq: e.noMcq }), b = A.paperPlan({ subjectId: e.subjectId, topicIds: rest, marks: Math.round(marks * 0.4), grade: rank(), noMcq: e.noMcq });
      const qs = a.qs.concat(b.qs.filter((q) => a.qs.indexOf(q) < 0)).sort((x, y) => A.qRating(x) - A.qRating(y)), tot = marksOf(qs);
      plan = { qs, marks: tot, minutes: Math.ceil(tot * (A.PAPER_PACE[e.subjectId] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100)), rank: rank() === 'next' ? A.nextRank(qs) : a.rank || b.rank, R: a.R, on: a.on + b.on };
    } else plan = A.paperPlan({ subjectId: e.subjectId, topicIds: e.topicIds, marks, grade: rank(), noMcq: e.noMcq });
    if (!plan.qs.length) { A.toast('No questions for these topics yet'); return; }
    const ids = []; plan.qs.forEach((q) => { if (ids.indexOf(q.topicId) < 0) ids.push(q.topicId); });
    A.startPaper(plan, { subjectId: e.subjectId, topicIds: ids, shape: 'mock:' + e.id, grade: rank() });
  };
  A.acts.tDrillT = (el) => { const e = examById(el.dataset.e); if (e) startDrill(e, el.dataset.t, +el.dataset.m || 20, el.dataset.sub); };
  A.acts.tMock2 = (el) => { const e = examById(el.dataset.e); if (e) startMock(e); };

  // Only the Drills view gets the extra shortcut. The actual exam, weighting and grades stay topic-based.
  const drillRows = (e) => {
    const list = rows(e), area = A.parametricArea;
    const parent = list.find(z => z.id === area.topic);
    if (parent) {
      const at = list.findIndex(z => codeOf(z.t.topic.name) === '1.8.2');
      list.splice((at < 0 ? list.indexOf(parent) : at) + 1, 0, {
        ...parent, sub: area.sub, title: area.title, group: 'Integration', stat: '', pri: false
      });
    }
    return list;
  };
  const topicCard = (e, z, g) => {
    const qs = A.paperPool({ subjectId: e.subjectId, topicIds: [z.id], sub: z.sub }), m = marksOf(qs), unseen = qs.filter((x) => !x.paperAt).length;
    const hist = (A.state.papers || []).filter((p) => p.shape === 'drill' && (!z.sub || p.sub === z.sub) && (p.topicIds || [p.topicId]).length === 1 && (p.topicIds || [p.topicId])[0] === z.id).sort((a, b) => b.ts - a.ts), last = hist.slice(0, 3).reverse();
    const deck = A.fc.deckFor(e.subjectId, z.id), cards = A.fc.topicCards(z.id).length, cn = A.fc.counts(deck), due = cn.new + cn.learn + cn.review;
    const name = z.t.topic.name, p = Math.round(z.ready * 100);
    const group = z.group || z.t.topic.group || '', title = z.title || nameOf(name);
    const area = A.parametricArea;
    const scope = z.sub || (z.id === area.topic ? 'Parametric equations' : '');
    const lessons = A.lessonLinks(z.id, scope, title);
    const subs = new Set(qs.map(q => q.subtopic).filter(k => k && (z.sub || k !== area.sub)));
    const keywords = [title, codeOf(name), group, ...subs].join(' ');
    const drill = (n, cls) => `<button class="btn sm ${cls}" data-act="tDrillT" data-e="${e.id}" data-t="${z.id}" data-sub="${esc(z.sub)}" data-m="${n}" ${qs.length ? '' : 'disabled title="No questions for this topic yet"'}>${n === 10 ? 'Quick 10 marks' : n + ' marks'}</button>`;
    return `<article class="panel col" data-keywords="${esc(keywords)}" data-topic="${esc(z.id)}" data-group="${esc(group)}" style="flex:1 1 320px;gap:10px"><div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><span class="label" style="flex:1">${z.pri ? 'PRIORITY . ' : ''}${esc(group)}${codeOf(name) ? ' . ' + esc(codeOf(name)) : ''}</span>${A.gradeRing(z.g)}</div>
      <h2 class="h3" style="margin:0">${esc(title)}</h2>${statLine(z)}
      ${z.sub ? `<p class="note" style="margin:0">Focused drill · Shares the grade and deck for ${esc(nameOf(name))}.</p>` : ''}
      ${lessons}
      <div class="line"><span style="flex:1">Ready for ${esc(tgtOf(e))}</span><span class="num" style="font-size:16px">${p}%</span></div><div class="ready-bar"><span style="width:${p}%"></span></div>
      <div class="line"><span style="flex:1">In the bank</span><span class="num" style="font-size:16px">${qs.length ? plural(qs.length, 'question') + ', ' + m + ' marks' : 'none yet'}</span></div>
      ${qs.length && RATE[g] ? `<div class="line"><span style="flex:1">Near ${esc(g)} rank</span><span class="num" style="font-size:16px">${plural(qs.filter((x) => near(x, g)).length, 'question')}</span></div><div class="line"><span style="flex:1">Not yet sat in a paper</span><span class="num" style="font-size:16px">${unseen}</span></div>` : ''}
      <div class="line"><span style="flex:1">Cards</span><span class="num" style="font-size:16px">${cards ? due + ' due of ' + cards : 'no deck yet'}</span></div>
      <div class="line"><span style="flex:1">Last drills</span><span style="display:flex;gap:6px;align-items:center">${last.length ? last.map((x) => `<span class="tag2 ${pcOf(x) >= 70 ? 'ok' : pcOf(x) < 40 ? 'rust' : ''}">${pcOf(x)}%</span>`).join('') : '<span class="mono muted" style="font-size:12px">none yet</span>'}</span></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">${drill(10, '') + drill(20, 'ghost') + drill(40, 'ghost')}${cards ? `<button class="btn sm ghost" data-act="fcStudy" data-deck="${esc(deck)}" ${due ? '' : 'disabled'}>Study cards</button>` : ''}<a class="btn sm ghost" href="#/cards/topic?id=${z.id}">View decks</a></div></article>`;
  };
  // the subjects, evenly: just the subject name
  const strip = (list, cur) => `<section class="row" style="gap:16px">${list.map((e) => {
    const s = A.subject(e.subjectId), on = e.id === cur.id;
    return `<a class="panel" href="${href(e.id)}" ${on ? 'aria-current="true"' : ''} style="flex:1 1 200px;text-align:left;color:var(--text);padding:20px 24px;text-decoration:none;${on ? 'border-color:var(--accent);box-shadow:0 0 0 1px var(--accent) inset;' : ''}">
      <span class="h3" style="color:${s ? s.color : 'inherit'}">${esc(s ? s.name : '')}</span></a>`;
  }).join('')}</section>`;

  const mockPanel = (e) => {
    const marks = e.marks || 100, pl = A.paperPool({ subjectId: e.subjectId, topicIds: e.topicIds }), have = marksOf(pl), mocks = (A.state.papers || []).filter((p) => p.shape === 'mock:' + e.id).sort((a, b) => b.ts - a.ts);
    const groups = {}, order = []; (e.topicIds || []).forEach((id) => { const t = A.topic(id); if (!t) return; const k = t.topic.group || 'Topics'; if (!groups[k]) { groups[k] = 0; order.push(k); } groups[k]++; });
    const lines = e.parts || order.map((k) => ({ a: k, b: plural(groups[k], 'topic') }));
    const mins = Math.ceil(marks * (A.PAPER_PACE[e.subjectId] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100));
    return `<section class="panel col out" style="gap:12px"><span class="label">${esc(A.subject(e.subjectId).name)} mock</span><h2 class="h3" style="margin:0">The whole paper, ${marks} marks</h2>
      <div style="display:flex;flex-direction:column">${lines.map((m) => `<div class="line"><span style="flex:1">${esc(m.a)}</span><span class="num" style="font-size:16px">${esc(m.b)}</span></div>`).join('')}
        ${(e.priorityIds || []).length ? `<div class="line"><span style="flex:1">Priority topics get 60% of the marks</span><span class="num" style="font-size:16px">${e.priorityIds.length} of ${(e.topicIds || []).length} topics</span></div>` : ''}
        <div class="line"><span style="flex:1">Marks of questions in the bank for these topics</span><span class="num" style="font-size:16px">${have} of ${marks}</span></div></div>
      ${have < marks ? `<p class="note" style="margin:0">The bank is short of a full ${marks} marks, so the paper will be shorter until more questions are added.</p>` : ''}
      <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center"><button class="btn" data-act="tMock2" data-e="${e.id}" ${have ? '' : 'disabled'}>Start the mock</button>${mocks.length ? `<span class="mono muted" style="font-size:12px">Last attempts: ${mocks.slice(0, 5).reverse().map((p) => p.got + '/' + p.marks).join(', ')}</span>` : '<span class="mono muted" style="font-size:12px">None sat yet</span>'}</div></section>`;
  };

  // The two supplied references are transcribed so they remain readable at phone widths.
  A.acts.entryGoals = () => {
    const box = document.createElement('dialog');
    box.className = 'entry-goals';
    box.setAttribute('aria-label', 'Entry requirements');
    box.innerHTML = `<form method="dialog"><strong>Entry requirements</strong>
      <button type="button" aria-label="Enlarge text" aria-pressed="false">Aa</button>
      <button aria-label="Close" autofocus>×</button></form>
      <div class="entry-content"><section class="entry-offer">
      <h2>Guaranteed offer <span aria-hidden="true">⌃</span></h2>
      <p>You’ll get a guaranteed offer at the department's minimum entry level* if:</p>
      <ol><li>Your predicted grades meet the minimum entry standard of AAA at A-level or equivalent.</li>
      <li>You show clear motivation for the subject in your personal statement (check our guidance for tips).</li>
      <li>You score above the department's minimum in its admissions test and/or interview (only for departments that use one or both). If the department doesn't use an interview or admissions test, only criteria 1 and 2 apply.</li></ol></section>
      <section class="entry-standard"><h2>Minimum entry standard</h2><strong>A*A*A – A*AAA</strong></section></div>`;
    const zoom = box.querySelector('[aria-pressed]');
    zoom.onclick = () => zoom.setAttribute('aria-pressed', box.classList.toggle('large'));
    box.onclick = e => { if (e.target === box) box.close(); };
    box.onclose = () => box.remove();
    document.body.append(box);
    box.showModal();
  };
  A.routes.test = {
    render(q) {
      const list = exams();
      if (!list.length) return `<section class="panel"><div class="label"><a href="#/" style="color:inherit">Home</a>. Mocks</div><h1 class="h1" style="margin-top:6px">No mock yet</h1><p class="note">Add an exam in Telos, then pick its topics on the Countdown page.</p><div><a class="btn" href="#/telos">Telos</a></div></section>`;
      const e = list.find((x) => x.id === q.exam) || list.find(x => x.subjectId === q.subject) || list[0];
      const tab = q.tab === 'mock' ? 'mock' : 'drills', g = rank(), rs = tab === 'drills' ? drillRows(e) : [];
      const tabs = [['drills', 'Drills'], ['mock', 'Mock']].map((t) => `<button class="${tab === t[0] ? 'on' : ''}" data-act="tTab" data-e="${e.id}" data-v="${t[0]}" aria-pressed="${tab === t[0]}">${t[1]}</button>`).join('');
      return `<section><div class="label"><a href="#/" style="color:inherit">Home</a>. Mocks</div><h1 class="h1" style="margin-top:6px">${esc(e.name)}. <em>Lock in<button class="lock-dot" type="button" aria-label="View entry requirements" data-act="entryGoals">.</button></em></h1></section>
        ${strip(list, e)}
        <section class="panel" style="gap:12px"><div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">View</span><div class="seg" role="group" aria-label="View">${tabs}</div><span style="flex:1"></span><span class="label">Rank</span><div class="seg pseg" role="group" aria-label="Rank">${RANKS.map((r) => `<button class="${r[0] === g ? 'on' : ''}" data-act="tRank" data-v="${r[0]}">${r[1]}</button>`).join('')}</div></div></section>
        ${tab === 'mock' ? mockPanel(e) : `<div class="topic-filter">
          <input type="search" placeholder="Search topic, chapter or code…" aria-label="Find a mock topic" id="mock-find" value="${esc(q.find || '')}">
          <select id="mock-sort" aria-label="Sort mock topics"><option value="priority">Recommended</option><option value="syllabus">Syllabus order</option></select>
          <span class="mono" aria-live="polite" id="mock-count"></span></div>
          <p class="note" id="mock-empty" hidden>No matching drills. Try a chapter or topic code.</p>
          <section class="row mock-grid" style="align-items:stretch">${rs.map((z) => topicCard(e, z, g)).join('') || '<p class="note">No topics picked yet.</p>'}</section>
          ${e.subjectId === 'maths' ? decHtml(g) : ''}`}
        <p class="note" style="margin:0"><a href="#/countdown?id=${e.id}">Change the topics</a></p>`;
    }
  };
  A.routes.test.mount = (q) => {
    const input = document.getElementById('mock-find');
    if (!input) return;
    const grid = document.querySelector('.mock-grid'), sort = document.getElementById('mock-sort');
    const clean = str => str.toLowerCase().replace(/[^a-z0-9.]+/g, ' ').trim();
    const tiles = Array.from(grid.querySelectorAll('article'));
    const keywords = tiles.map(tile => clean(tile.dataset.keywords + ' ' + Array.from(tile.querySelectorAll('[data-lesson]'), l => l.dataset.lesson).join(' ')));
    const syllabus = A.state.subjects.flatMap(s => s.topics.map(t => t.id));
    const order = tile => tile.dataset.group === 'Integration' && tile.dataset.topic === A.parametricArea.topic
      ? syllabus.findIndex(id => id.startsWith('m-1-8-2-')) + 0.5 : syllabus.indexOf(tile.dataset.topic);
    const arrange = () => {
      const list = sort.value === 'syllabus' ? tiles.slice().sort((a,b) => order(a) - order(b)) : tiles;
      grid.append(...list);
    };
    const filter = () => {
      const words = clean(input.value).split(' ');
      tiles.forEach((tile,i) => { tile.hidden = !words.every(word => /^\d+\.\d+\.\d+$/.test(word) ? keywords[i].split(' ').includes(word) : keywords[i].includes(word)); });
      const count = tiles.filter(t => !t.hidden).length;
      document.getElementById('mock-count').textContent = plural(count, 'drill');
      document.getElementById('mock-empty').hidden = !tiles.length || !!count;
    };
    const update = () => {
      const params = new URLSearchParams(location.hash.split('?')[1] || '');
      if (input.value) params.set('find', input.value); else params.delete('find');
      if (sort.value === 'syllabus') params.set('order', sort.value); else params.delete('order');
      const query = params.toString().replace(/\+/g, '%20');
      history.replaceState(history.state, '', '#/test/list' + (query ? '?' + query : ''));
    };
    input.oninput = () => { filter(); update(); };
    sort.onchange = () => { arrange(); update(); };
    if (q.order === 'syllabus') { sort.value = 'syllabus'; arrange(); }
    filter();
  };
  A.routes.test.nav = 'pitwall';
})();
