/* What the simulator takes from the app and gives back to it. The app is the page around this one (v4/sim.js): it picks the questions,
   keeps the running paper and the ink, and rates what you hand in. Opened on its own, this page goes to the app. */
(function () {
  const L = parent !== window && parent.A, V = L && L.v4; if (!V || !V.sim) { location.replace('#/papers'); throw new Error('The simulator opens inside Areté.'); }
  const A = (window.A = Object.create(L)); // question-math.js adds this page's own typesetting to it
  const pace = (sid) => (L.PAPER_PACE[sid] || 1.2) * (1 + (Number((L.state.prefs || {}).extra) || 0) / 100), real = (id) => L.paperQById(id), sum = (l, f) => l.reduce((a, x) => a + f(x), 0);
  const subjects = V.subjects().filter((s) => L.sheetRow[s.id]).map((s) => ({ id: s.id, name: s.name, topics: s.topics.map((t) => ({ id: t.id, name: V.bare(t.name), group: t.group || 'Topics' })) }));

  /* a question as the simulator uses it. s: its mark scheme rows; g: the rows and marks of each part */
  const clean = (h) => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('.ed-lines').forEach((z) => z.remove()); return d.innerHTML; };
  const questions = (sid, ids) => {
    const qs = ids.map(real).filter(Boolean), plan = L.paperPlanInfo({ subjectId: sid, shape: '' }, qs);
    return qs.map((q, i) => {
      const info = plan && plan[i], fix = info && L.aqa.schemeFix(info), alt = (r) => /^ALT\b/i.test(r[0] || '');
      return { id: q.id, t: q.topicId, sub: q.subtopic || '', m: L.qMarks(q), r: L.qRating(q), k: q.type, a: q.answer, n: info ? info.first : i + 1, last: info ? info.last : i + 1, h: clean(L.paperQ(q, i + 1, info || { paper: true })), why: q.explanation ? A.questionMath(q.explanation, sid) : '',
        s: L.qRows(q).map((r) => ({ c: r[0] || '', m: L.qx.rowMarks(r), l: r[2] ? (fix ? fix.label(r[2]) : r[2]) : '', h: A.questionMath(fix ? fix.text(r[1]) : r[1], sid) })),
        g: q.parts && q.parts.length ? q.parts.map((p) => ({ l: p.label, n: (p.scheme || []).length, w: sum(p.scheme || [], (r) => (alt(r) ? 0 : L.qx.rowMarks(r))) })) : null };
    });
  };
  // a paper from the bank, picked the way the app picks every paper
  const plan = (o) => {
    let pl, grade = o.rank; if (o.drill) { const d = V.drillPlan(o.sid, o.topics[0], o.marks, 'next'); pl = d.pl; grade = d.grade; } else pl = L.paperPlan({ subjectId: o.sid, topicIds: o.topics, marks: o.marks, grade: o.rank });
    if (!pl.qs.length) return null; const qs = o.sid === 'econ' ? L.aqa.order(pl.qs) : pl.qs;
    return { ids: qs.map((q) => q.id), rank: pl.rank || 'A', grade, mins: pl.minutes, on: pl.on, R: pl.R };
  };
  const offers = () => V.offers().filter((o) => L.sheetRow[o.sid]).slice(0, 3).map((o) => ({ kind: o.kind, sid: o.sid, name: o.name, rank: o.rank || (o.kind === 'run' && L.paperInProgress().rank) || '', marks: o.marks, mins: o.mins, topics: o.topicIds || [], why: o.why, go: o.go, pic: o.pic, id: o.id, drill: o.kind === 'topic' }));
  const exam = (sid) => { const e = V.examFor(sid); return e ? `${/[A-Z]/.test(e.name) ? e.name : L.subject(sid).name + ' ' + e.name}, ${new Date(e.date + 'T12:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'long' })}` : L.subject(sid).name; };
  // questions for the three qualifying laps: written ones, none sat lately
  const laps = (sid) => L.paperPool({ subjectId: sid, topicIds: [] }).filter((q) => q.type !== 'mcq').map((q) => ({ id: q.id, t: q.topicId, m: L.qMarks(q), r: L.qRating(q), k: q.type, old: Date.now() - (q.paperAt || 0) < 30 * L.DAY }));

  const go = (h) => { if (parent.location.hash !== h) parent.location.hash = h; }, KEY = 'racesim-grid';
  window.LIVE = {
    subjects, pace, questions, plan, offers, exam, laps, go, run: () => L.paperInProgress(), at: () => V.sim.at(),
    // the grid you qualified for, until that race starts
    grid(v) { try { if (v === null) localStorage.removeItem(KEY); else if (v) localStorage.setItem(KEY, JSON.stringify({ ...v, at: Date.now() })); else { const g = JSON.parse(localStorage.getItem(KEY)); return g && Date.now() - g.at < 2 * L.DAY && g.ids.every(real) ? g : null; } } catch (e) { /* storage blocked */ } return null; },
    lapped(id) { const q = real(id); if (q) { q.paperAt = Date.now(); L.save(); } },
    // true once nothing else is running: only one paper can
    free() { const p = L.paperInProgress(); if (!p) return true; if (!parent.confirm('A paper is already running. Throw it away and start this one?')) return false; L.ui.paper = null; L.paperKeep(); V.dropBook('paper:' + p.start); return true; },
    drop() { L.acts.v4drop(); return !L.paperInProgress(); },
    // lights out: from here it is an ordinary paper of the app's, kept on this device, with the simulator's own notes in p.sim
    start(P) { const qs = P.ids.map(real); L.startPaper({ qs, marks: P.marks, rank: P.rank, R: P.R, on: P.on, minutes: P.mins }, { subjectId: P.sid, topicIds: P.topics, grade: P.grade || P.rank }); const p = L.ui.paper; p.picks = {}; p.sim = { key: P.key, start: P.start, name: P.name, spent: P.spent, flags: {}, seen: {}, tall: {}, ai: {}, pg: 0 }; this.grid(null); L.paperKeep(); return this.join(P, p, V.book('paper:' + p.start)); },
    join(P, p, book) { return Object.assign(P, { live: p, book, ink: book.pads, ticks: p.ticks, picks: p.picks = p.picks || {}, t0: p.start, start: p.sim.start, flags: p.sim.flags, seen: p.sim.seen, tall: p.sim.tall, ai: p.sim.ai, spent: p.sim.spent }); },
    ink: (p) => V.loadBook('paper:' + p.start), keep(P) { if (P && P.live && !P.z) L.paperKeep(); }, inked(P) { if (P && P.book) V.saveBook(P.book); },
    finish(P) { L.acts.pFinish(); P.used = (P.live.end - P.live.start) / 1000; },
    earned: (id, ticks) => L.earned(real(id), ticks || {}),
    // hand the marks in once: ratings, grades, the calendar and the copy in Space are the app's
    submit(P) { const had = new Set((L.state.papers || []).map((z) => z.id)); L.acts.pSubmit(); const z = L.state.papers.find((x) => !had.has(x.id)); if (z) V.sim.done(z.id); P.z = z || {}; },
    moves: (z) => (z.matchIds || []).map((id) => L.state.matches.find((m) => m.id === id)).filter(Boolean).map((m) => { const g = (z.gradeMoves || []).find((x) => x.topicId === m.topicId); return { name: V.tname(m.topicId), after: Math.round(m.after), d: Math.round(m.delta), say: g && /^(bar|due|still|held)$/.test(g.kind) && g.why ? g.why : '' }; })
  };
})();
