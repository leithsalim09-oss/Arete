/* The simulator's line to the app around it. window.A here is the app's own A, so covers, pages, questions and marking are the real ones.
   window.APP gives race.js its papers and keeps what you do: a race is a normal paper (papers.js) with p.sim holding what only the
   simulator needs, so a reload carries on, and the ordinary paper page can open it too. */
(function () {
  let app = null; try { app = window.parent !== window && window.parent.A; } catch (e) { /* not ours */ }
  if (!app || !app.state) { location.replace('../index.html#/papers'); return; }
  const V = app.v4, DAY = 86400000, REST = 14 * DAY;
  const A = (window.A = Object.create(app));
  A.loadKatex = () => app.loadKatex().then((ok) => { window.katex = window.parent.katex; return ok; });
  const store = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } }, put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* storage full or blocked */ } };
  const bare = (n) => V.bare(n), factor = () => 1 + (Number((A.state.prefs || {}).extra) || 0) / 100;
  const APP = (window.APP = {});
  APP.pace = (sid) => (A.PAPER_PACE[sid] || 1.2) * factor();

  /* ---------- what there is to race ---------- */
  APP.subjects = () => ['maths', 'cs', 'econ'].map(A.subject).filter(Boolean).map((s) => { const has = new Set(A.paperPool({ subjectId: s.id }).map((q) => q.topicId)); return { id: s.id, name: s.name, topics: s.topics.filter((t) => has.has(t.id)).map((t) => ({ id: t.id, name: t.name, group: t.group || 'Topics' })) }; }).filter((s) => s.topics.length);
  // one race for each subject: the topic holding you back the most in its next exam, one grade up, as on the Race sim page
  APP.offers = () => ['econ', 'maths', 'cs'].map((sid) => {
    const e = A.subject(sid) && V.examFor(sid); if (!e) return null; const m = [40, 25, 20].find((k) => V.weakest(e, k).length); if (!m) return null; const id = V.weakest(e, m)[0], half = A.parts.partly(id); let g = A.nextPaperGrade([id]); if (g === 'S' && half) g = 'A*';
    return { sid, name: V.tname(id), topics: [id], marks: m, rank: g, done: half && g !== 'S', noMcq: !!e.noMcq, exam: e.name + (e.date ? ', ' + V.date(e.date, { day: 'numeric', month: 'long' }) : '') };
  }).filter(Boolean);

  // a race keeps its questions for a day, so it is the same race when you come back from qualifying
  const RACES = 'arete.simRaces2', keyOf = (o) => [o.sid, o.rank, o.marks, o.done ? 'half' : '', ...o.topics].join();
  APP.plan = (o) => {
    const all = store(RACES, {}), k = keyOf(o), old = all[k], q = (id) => A.paperQById(id);
    if (old && Date.now() - old.at < DAY && old.ids.every((id) => q(id) && !((q(id).paperAt || 0) > old.at))) return old;
    const pl = A.paperPlan({ subjectId: o.sid, topicIds: o.topics, sub: '', source: '', marks: o.marks, grade: o.rank, done: o.done, noMcq: o.noMcq }); if (!pl.qs.length) return null;
    const qs = o.sid === 'econ' ? A.aqa.order(pl.qs) : pl.qs, r = { ids: qs.map((z) => z.id), marks: pl.marks, mins: pl.minutes, rank: pl.rank, on: pl.R ? pl.on : null, at: Date.now() };
    Object.keys(all).forEach((z) => { if (Date.now() - all[z].at > DAY) delete all[z]; }); all[k] = r; put(RACES, all); return r;
  };

  /* ---------- qualifying: it is today's quali. One done here is rated and counts for the day, and one done on the Qualify page sets the grid here ---------- */
  // the cars in order for a race in this subject, with -1 for you, from today's quali. null until there is one
  APP.grid = (sid, cars) => {
    const z = A.qualiToday(sid); if (!z) return null; const k = (n) => (n === 'You' ? -1 : cars.findIndex((c) => c.name === n)), best = cars.slice().sort((a, b) => b.r - a.r).map((c) => c.k);
    if (!z.grid) { best.splice((z.finalPos || A.CARS) - 1, 0, -1); return best; } // from before the whole grid was kept
    const l = z.grid.filter((n) => n === 'You' || k(n) >= 0).map(k); return l.concat(best.filter((x) => !l.includes(x)));
  };
  // the topic today's plan has for this subject, and a question for each of Q1, Q2 and Q3, never one that is in the paper
  APP.quali = (sid, skip) => {
    const t = V.plan().q, x = t && t.subjectId === sid ? t : V.qualiPicks().find((q) => q.subjectId === sid); if (!x) return null;
    const p = A.rankedPlan(A.qualiPool({ subject: sid, topic: x.topicId, sub: '', fmt: 'exam' }).filter((q) => !skip.includes(q.id)), A.examShare(x.topicId));
    return p.error ? null : { topic: x.topicId, name: V.tname(x.topicId), ids: p.segs.map((s) => s.qs[0].id) };
  };
  // laps: { id, got } for each session you drove. order: every car from pole to last
  APP.keepQuali = (P, laps, order) => {
    const n = laps.length - 1, pos = order.indexOf(-1) + 1, out = n < 2 || pos > A.SEG_CARS[2];
    app.qualiKeep({ subjectId: P.sid, topicId: P.topics[0], sub: '', fmt: 'exam', size: 'quick', seg: n, res: [{ pos, adv: !out }], answers: laps.map((l) => { const q = A.paperQById(l.id); return [{ q, score: l.got / A.qMarks(q), got: l.got }]; }), order: order.map((k) => (k < 0 ? 'You' : P.cars[k].name)) }, out ? n + 1 : 0);
  };

  /* ---------- the questions, set as the real page has them. apart: each stands on its own, for qualifying ---------- */
  APP.pack = async (sid, ids, apart) => {
    const qs = ids.map(A.paperQById).filter(Boolean), infos = sid === 'econ' ? (apart ? qs.map((q) => A.aqa.plan([q])[0]) : A.aqa.plan(qs)) : [], alt = (r) => /^ALT\b/i.test(r[0] || ''), out = [];
    for (const [i, q] of qs.entries()) {
      const info = infos[i], fix = info && A.aqa.schemeFix(info), d = document.createElement('div'), rows = document.createElement('div');
      d.innerHTML = sid === 'cs' ? A.eduqas.question(q, i + 1) : A.paperQ(q, i + 1, info); d.querySelectorAll('.ed-lines').forEach((x) => x.remove());
      rows.innerHTML = A.qRows(q).map((r) => `<div>${A.questionMath(fix ? fix.text(r[1]) : r[1], q.subjectId)}</div>`).join(''); await A.typesetNow(d); await A.typesetNow(rows);
      out.push({ id: q.id, t: q.topicId, m: A.qMarks(q), r: Math.round(A.qRating(q)), k: q.type, sub: q.subtopic || '', a: q.answer, h: d.innerHTML,
        g: (q.parts || []).length ? q.parts.map((x) => ({ l: x.label, n: (x.scheme || []).length, w: (x.scheme || []).filter((r) => !alt(r)).reduce((a, r) => a + A.qx.rowMarks(r), 0) })) : null,
        s: A.qRows(q).map((r, k) => ({ c: String(r[0] || ''), m: A.qx.rowMarks(r), l: r[2] || '', alt: alt(r), h: rows.children[k].innerHTML })) });
    }
    return out;
  };

  /* ---------- the paper itself ---------- */
  APP.running = () => A.paperInProgress();
  // one paper at a time: true if the way is clear
  APP.clear = () => { const p = APP.running(); if (!p) return true; if (!window.confirm(`Your paper on ${V.paperName(p)} is still running. Throw it away and start this race?`)) return false; app.ui.paper = null; A.paperKeep(); V.dropBook('paper:' + p.start); return true; };
  APP.start = (P) => {
    app.startPaper({ qs: P.qs.map((q) => A.paperQById(q.id)).filter(Boolean), marks: P.marks, minutes: P.mins, rank: P.rank, R: P.on != null, on: P.on }, { subjectId: P.sid, topicIds: P.topics.slice(), grade: P.rank, sim: { key: P.key, grid: P.start } });
    const p = APP.running(); p.picks = {}; attach(P, p, V.book('paper:' + p.start)); APP.keep(P);
  };
  const attach = (P, p, book) => { p.picks = p.picks || {}; Object.assign(P, { p, book, t0: p.start, picks: p.picks, ticks: p.ticks, ink: book.pads, over: book.over }); };
  APP.resume = async (P, p) => { attach(P, p, await V.loadBook('paper:' + p.start)); const s = p.sim; Object.assign(P, { spent: s.spent && s.spent.length === P.qs.length ? s.spent : P.spent, seen: s.seen || {}, flags: s.flags || {}, tall: s.tall || {}, ai: s.ai || {}, used: p.end ? (p.end - p.start) / 1000 : 0 }); };
  const mine = (P) => !!P && !!P.p && !P.quali && app.ui.paper === P.p;
  APP.keep = (P) => { if (!mine(P)) return; Object.assign(P.p.sim, { spent: P.spent.map((x) => Math.round(x * 10) / 10), seen: P.seen, flags: P.flags, tall: P.tall, ai: P.ai || {}, pg: P.pg, u: P.u }); A.paperKeep(); };
  APP.inked = (P) => { if (mine(P)) V.saveBook(P.book); };
  APP.finish = (P) => { if (!mine(P)) return; P.p.end = Date.now(); P.p.phase = 'mark'; APP.keep(P); };
  // hands it in: ratings, grades and history. all: the writing of one question as one page, the way Space and the marking page keep it
  APP.submit = (P, all) => {
    if (!mine(P)) return null; const pads = {}; P.qs.forEach((q) => { const l = all(q); if (l.length) pads[q.id] = l; }); P.book.pads = pads; P.book.tall = {}; V.saveBook(P.book);
    P.p.stay = true; const n = (A.state.papers || []).length; app.acts.pSubmit(); return (A.state.papers || [])[n] || null;
  };
  /* ---------- papers already handed in (results.js) ---------- */
  APP.results = () => (A.state.papers || []).filter((z) => z.shape !== 'round' && z.marks).sort((a, b) => b.ts - a.ts);
  APP.earned = (z) => z.earned || (z.rank ? A.paperEarned(z.rank, Math.round(z.got / z.marks * 100)) : '');
  // the number each question had on its page: an Economics paper counts one for each part
  APP.numbers = (z) => { const qs = z.qres.map((x) => A.paperQById(x.id)), pl = qs.every(Boolean) && A.paperPlanInfo(z, qs); return z.qres.map((x, i) => (pl && pl[i] ? A.aqa.numLabel(pl[i]).replace(/\b0/g, '') : String(i + 1))); };
  APP.moves = (z) => (z.matchIds || [z.matchId]).map((id) => A.state.matches.find((m) => m.id === id)).filter(Boolean).map((m) => { const g = (z.gradeMoves || []).find((v) => v.topicId === m.topicId); return { name: V.tname(m.topicId), after: A.fmt(m.after), d: Math.round(m.delta), say: g ? V.moved(g) : '' }; });
  APP.canRace = (id) => APP.subjects().some((s) => s.topics.some((t) => t.id === id));
  // where the race finished, kept with the paper so the results page can say it
  APP.raced = (z, race) => { if (!z) return; z.race = race; app.save(); };
  // one picture of these questions with their writing. l: [{ id, picked, pad }]
  APP.copy = (l) => V.copyOf(l.map((z) => ({ q: A.paperQById(z.id), picked: z.picked, pad: z.pad, over: z.over })));
  APP.drop = () => app.acts.v4drop();
  APP.at = () => app.parseRoute();
  APP.go = (hash) => { window.parent.location.hash = hash; };
})();
