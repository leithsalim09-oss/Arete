/* Unseen papers: whole mock papers kept for one sitting each (goodbye/README.md, docs/unseen-papers.md).
   The questions stay in goodbye/<id>.json and are read only when a paper is started, so nothing in them can turn up in the
   question bank, a drill, Qualifying, search or another paper. A paper is then sat, timed, marked and rated by papers.js
   like any mock. This list must never say what a paper is about: only its board, its length and when to sit it. */
(function () {
  const A = window.A;
  const PURE = 'Pure Mathematics', FEB = 'February mock';
  const C1 = 'Programming and System Development';
  const C2 = 'Computer Architecture, Data, Communication and Applications';
  const CHOOSE = '<li>In Section A, answer <b>EITHER</b> Context 1 <b>OR</b> Context 2.</li><li>In Section B, answer <b>ONE</b> essay.</li>';
  const HOURS = 'You are advised to spend 1 hour on Section A and 1 hour on Section B.';
  const LIST = [
    { id: 'feb-economics', set: 'feb', sid: 'econ', name: 'Economics mock A', marks: 80, mins: 120, cover: { name: FEB + ', paper A', rules: CHOOSE, advice: HOURS } },
    { id: 'feb-economics-2', set: 'feb', sid: 'econ', name: 'Economics mock B', marks: 80, mins: 120, cover: { name: FEB + ', paper B', rules: CHOOSE, advice: HOURS } },
    { id: 'feb-maths-pure-1', set: 'feb', sid: 'maths', name: 'Maths mock A', marks: 100, mins: 120, cover: { name: FEB + ', paper A', line: PURE } },
    { id: 'feb-maths-pure-2', set: 'feb', sid: 'maths', name: 'Maths mock B', marks: 100, mins: 120, cover: { name: FEB + ', paper B', line: PURE } },
    { id: 'feb-maths-pure-3', set: 'feb', sid: 'maths', name: 'Maths mock C', marks: 100, mins: 120, cover: { name: FEB + ', paper C', line: PURE } },
    { id: 'feb-cs-component-2', set: 'feb', sid: 'cs', name: 'Comp Sci mock A', marks: 100, mins: 165, cover: { name: FEB + ', paper A', line: 'component 2', sub: C2 } },
    { id: 'feb-cs-component-2-b', set: 'feb', sid: 'cs', name: 'Comp Sci mock B', marks: 100, mins: 165, cover: { name: FEB + ', paper B', line: 'component 2', sub: C2 } },
    { id: 'summer-economics-paper-1', set: 'summer', sid: 'econ', name: 'Economics Paper 1', marks: 80, mins: 120, cover: { name: 'Paper 1 Markets and Market Failure', rules: CHOOSE, advice: HOURS } },
    { id: 'summer-economics-paper-1-b', set: 'summer', sid: 'econ', name: 'Economics Paper 1, set B', marks: 80, mins: 120, cover: { name: 'Paper 1 Markets and Market Failure, set B', rules: CHOOSE, advice: HOURS } },
    { id: 'summer-economics-paper-2', set: 'summer', sid: 'econ', name: 'Economics Paper 2', marks: 80, mins: 120, cover: { name: 'Paper 2 National and International Economy', rules: CHOOSE, advice: HOURS } },
    { id: 'summer-economics-paper-2-b', set: 'summer', sid: 'econ', name: 'Economics Paper 2, set B', marks: 80, mins: 120, cover: { name: 'Paper 2 National and International Economy, set B', rules: CHOOSE, advice: HOURS } },
    { id: 'summer-economics-paper-3', set: 'summer', sid: 'econ', name: 'Economics Paper 3', marks: 80, mins: 120, cover: { name: 'Paper 3 Economic Principles and Issues' } },
    { id: 'summer-economics-paper-3-b', set: 'summer', sid: 'econ', name: 'Economics Paper 3, set B', marks: 80, mins: 120, cover: { name: 'Paper 3 Economic Principles and Issues, set B' } },
    { id: 'summer-maths-paper-1', set: 'summer', sid: 'maths', name: 'Maths Paper 1', marks: 100, mins: 120, cover: { name: 'Paper 1', line: PURE + ' 1' } },
    { id: 'summer-maths-paper-1-b', set: 'summer', sid: 'maths', name: 'Maths Paper 1, set B', marks: 100, mins: 120, cover: { name: 'Paper 1, set B', line: PURE + ' 1' } },
    { id: 'summer-maths-paper-2', set: 'summer', sid: 'maths', name: 'Maths Paper 2', marks: 100, mins: 120, cover: { name: 'Paper 2', line: PURE + ' 2' } },
    { id: 'summer-maths-paper-2-b', set: 'summer', sid: 'maths', name: 'Maths Paper 2, set B', marks: 100, mins: 120, cover: { name: 'Paper 2, set B', line: PURE + ' 2' } },
    { id: 'summer-cs-component-1', set: 'summer', sid: 'cs', name: 'Comp Sci Component 1', marks: 100, mins: 165, cover: { name: 'Summer mock', line: 'component 1', sub: C1 } },
    { id: 'summer-cs-component-1-b', set: 'summer', sid: 'cs', name: 'Comp Sci Component 1, set B', marks: 100, mins: 165, cover: { name: 'Summer mock, set B', line: 'component 1', sub: C1 } },
    { id: 'summer-cs-component-2', set: 'summer', sid: 'cs', name: 'Comp Sci Component 2', marks: 100, mins: 165, cover: { name: 'Summer mock', line: 'component 2', sub: C2 } },
    { id: 'summer-cs-component-2-b', set: 'summer', sid: 'cs', name: 'Comp Sci Component 2, set B', marks: 100, mins: 165, cover: { name: 'Summer mock, set B', line: 'component 2', sub: C2 } }
  ];
  const U = (A.unseen = { LIST });
  const KEY = /^unseen:(.+)$/;
  const idOf = (p) => (KEY.exec((p && p.shape) || '') || [])[1] || '';
  U.is = (p) => !!idOf(p);
  U.get = (id) => LIST.find((x) => x.id === id);
  U.cover = (p) => (U.get(idOf(p)) || {}).cover;
  // what its front cover says (exam-covers.js): which real paper it stands for and its name, never its topics
  U.front = (p) => {
    const x = U.get(p.id && U.get(p.id) ? p.id : idOf(p)), c = x.cover, no = +(/-(?:paper|component)-(\d)/.exec(x.id) || [])[1] || (x.sid === 'cs' ? +/\d/.exec(c.line)[0] : x.sid === 'maths' ? 1 : 0), name = c.name.replace(/^Paper \d,? ?/, '');
    const o = { topicIds: [], advice: c.advice, choose: !!c.rules };
    if (x.sid === 'maths') return Object.assign(o, { paper: { no, ref: '9MA0/0' + no, name: c.line }, topic: name.replace(/^s/, 'S') });
    if (x.sid === 'econ') return Object.assign(o, { paper: { no, ref: no ? '7136/' + no : '7136' }, topic: name });
    return Object.assign(o, { paper: { no, ref: `A500U${no}0-1`, name: c.sub }, topic: '', extra: name });
  };
  /* ---------- when to sit each one: one whole paper on a day off, in the run-up to its exam ---------- */
  // x: { today, full (a day off), load, papers: [{ id, date (its exam), ready (share of its topics revised) }] not sat yet, busy: dates of
  // every exam and test }. Never the day of an exam or the day before one. The exam with the most papers left for its days off goes first
  // The second paper for a summer exam is kept for its last four weeks
  const AHEAD = { feb: 28, summer: 56 }, ahead = (p) => (p.set === 'summer' && /-b$/.test(p.id) ? 28 : AHEAD[p.set]);
  U.next = (x) => {
    const gap = A.daysBetweenKeys, on = (i) => A.dayKey(A.fromKey(x.today) + i * A.DAY), next = on(1); // fromKey is midday, so the clocks changing does no harm
    if (!x.full || x.busy.includes(x.today) || x.busy.includes(next)) return null;
    const by = {};
    x.papers.forEach((p) => { const d = gap(x.today, p.date); if (d < 2 || d > ahead(p) || (p.ready < 0.5 && d > 14)) return; (by[p.date + p.sid] = by[p.date + p.sid] || []).push(p); });
    const need = (l) => { let n = 0; for (let i = 0, d = gap(x.today, l[0].date); i <= d - 2; i++) if (x.load(on(i)) > 1) n++; return l.length / Math.max(1, n); };
    return Object.values(by).sort((a, b) => need(b) - need(a) || (a[0].date < b[0].date ? -1 : 1)).map((l) => l[0])[0] || null;
  };
  // which exam each paper is for
  const examFor = (x) => {
    const ex = A.state.exams || [], CTG = { econ: 'econ-feb', maths: 'maths-mid', cs: 'cs-mock' };
    return x.set === 'feb' ? ex.find((e) => e.ctg === CTG[x.sid]) : ex.find((e) => e.fin === x.id.replace(/^summer-/, '').replace('economics', 'econ').replace(/-(paper|component)/, '').replace(/-b$/, ''));
  };
  // the whole paper for today, or null. The one sat today stays, so the day does not ask for a second
  // only: the subjects it may be in, when a close exam has taken over the day (R.only in revise.js)
  U.today = (today, only) => {
    const day = today || A.revise.today(), st = A.state;
    if ((st.papers || []).some((p) => U.is(p) && A.dayKey(A.fc.dayStart(p.ts)) === day)) return null;
    const papers = LIST.filter((x) => !U.sat(x.id) && (!only || only.includes(x.sid))).map((x) => { const e = examFor(x), ids = (e && e.topicIds) || []; return e && e.date ? { id: x.id, set: x.set, sid: x.sid, date: e.date, ready: ids.length ? ids.filter((id) => A.playCards.topicOn(x.sid, id)).length / ids.length : 0 } : null; }).filter(Boolean);
    const p = U.next({ today: day, full: A.revise.load(day) > 1, load: A.revise.load, papers, busy: (st.exams || []).filter((e) => !e.result).map((e) => e.date) });
    return p ? U.get(p.id) : null;
  };
  U.limit = (x) => x.mins * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100);
  U.sat = (id) => (A.state.papers || []).find((z) => z.shape === 'unseen:' + id);

  /* ---------- opening a paper ---------- */
  const open = {}; // id: { qs, choose }, only for papers started on this device since the app was opened
  // the heading a question carries in the file is drawn by the sheet, and Extract A (the figures) comes before the others
  const econText = (s, fig) => {
    s = s.replace(/^(Context \d+|Investigation): /, '').replace(/^Essay \d+\n+/, '');
    const own = /^Figure \d+ and Figure \d+ are also part of Extract [A-H]\.$/m; // the investigation: the charts go where the extract names them
    if (fig && own.test(s)) return s.replace(own, `Figure ${fig} is shown below.`);
    return fig ? s.replace(/^(Study Extracts? [^\n]+)$/m, `$1\n\nFigure ${fig} is shown below.`) : s;
  };
  const build = (d) => {
    const at = {}, qs = d.questions.map((it) => {
      const q = A.buildQuestion(it);
      if (typeof q === 'string') throw new Error(it.id + ': ' + q);
      q.id = it.id; at['q' + String(it.n).padStart(2, '0')] = q.id;
      if (d.subject === 'econ') q.q = econText(q.q, (/Figure (\d+)/.exec((q.diagram || {}).svg || '') || [])[1]);
      if (/^Investigation: /.test(it.q)) q.heading = 'Investigation';
      if (d.subject === 'cs') q.sheet = 'eduqas';
      return q;
    });
    const choose = {}; (d.sections || []).forEach((s) => { if (s.choose === 1) choose[s.name.replace('Section ', '')] = s.of.map((k) => at[k]); });
    return { qs, choose: Object.keys(choose).length ? choose : null };
  };
  U.load = (id) => (open[id] ? Promise.resolve(open[id]) : fetch(`goodbye/${id}.json`).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); }).then((d) => (open[id] = build(d))));
  U.ready = (p) => !U.is(p) || !!open[idOf(p)];
  U.loadFor = (p) => U.load(idOf(p));
  U.q = (id) => { for (const k in open) { const q = open[k].qs.find((x) => x.id === id); if (q) return q; } return null; };
  U.start = (x) => U.load(x.id).then(({ qs, choose }) => {
    const topicIds = qs.map((q) => q.topicId).filter((t, i, a) => a.indexOf(t) === i);
    A.ui.paper = { subjectId: x.sid, topicId: topicIds[0], topicIds, sub: '', source: '', shape: 'unseen:' + x.id, title: x.name, grade: 'any', rank: A.rankOf(qs.reduce((a, q) => a + A.qRating(q), 0) / qs.length), onGrade: null, sprintId: '',
      ids: qs.map((q) => q.id), all: qs.map((q) => q.id), choose, pick: {}, marks: x.marks, limit: Math.ceil(U.limit(x)) * 60000, start: Date.now(), end: 0, phase: 'sit', ticks: {} };
    A.paperKeep(); location.hash = '#/papers/sit';
  });

  /* ---------- one context and one essay: which of them you are answering ---------- */
  U.choose = (p) => (p && p.choose) || null;
  const secOf = (p, q) => Object.keys(p.choose || {}).find((s) => p.choose[s].includes(q.id));
  // on the pace strip: the ones picked, and the first of a section until one is
  U.answering = (p, q) => { const s = secOf(p, q); return !s || (p.pick[s] || p.choose[s][0]) === q.id; };
  // what stands where the writing space goes, for one you have not picked. Empty when there is nothing to pick
  U.pick = (p, q) => { const s = secOf(p, q); if (!s || p.pick[s] === q.id) return ''; const w = s === 'A' ? 'Context' : 'Essay', n = p.choose[s].indexOf(q.id) + 1; return `<button class="go unpick" data-act="unPick" data-s="${s}" data-q="${A.esc(q.id)}">Answer ${w} ${n}${p.pick[s] ? ' instead' : ''}</button>`; };
  A.acts.unPick = (el) => { const p = A.paperInProgress(); if (!p || !p.choose) return; p.pick[el.dataset.s] = el.dataset.q; A.paperKeep(); A.render(); };
  // only what you answered is marked
  const finish = A.acts.pFinish;
  A.acts.pFinish = (el) => {
    const p = A.paperInProgress();
    if (p && p.choose) {
      const miss = Object.keys(p.choose).find((s) => !p.pick[s]);
      if (miss) {
        A.toast(miss === 'A' ? 'Pick the context you answered first' : 'Pick the essay you answered first');
        const b = document.querySelector(`.unpick[data-s="${miss}"]`); if (b) b.closest('.ed-question').scrollIntoView({ block: 'start' });
        return;
      }
      p.ids = p.all.filter((id) => Object.values(p.pick).includes(id));
    }
    finish(el);
  };
  // an Economics paper is numbered and lettered over the whole paper, as printed, whichever parts of it are being marked
  U.plan = (p, qs) => {
    if (!U.is(p)) return null;
    const all = p.all.map(A.paperQById).filter(Boolean), plan = A.aqa.plan(all);
    plan.forEach((x) => { x.ext = {}; x.fig = {}; x.tab = {}; });
    return qs.map((q) => plan[all.indexOf(q)]);
  };
})();
