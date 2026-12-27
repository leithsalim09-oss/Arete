/* Today as one run: cards, Qualifying, then a paper, in the bar at the bottom of every page. Each day is graded and kept.
   A.state.days['2026-12-23'] = { c, q, p, n }: percent for cards, Qualifying and the paper, and the paper's name.
   Your first go at each part counts. c is -1 on a day with no cards to do. Rules: docs/v4.md. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc;
  const FIRST = '2026-12-23', SHARE = { c: 20, q: 40, p: 40 }, PARTS = ['c', 'q', 'p'];
  const CUTS = V.CUTS = [['S', 95], ['A*', 85], ['A', 75], ['B', 65], ['', 0]]; // under 65 there is no grade, only the score;
  const letter = V.letter = (p) => CUTS.find((c) => p >= c[1])[0];
  const keyOf = (ts) => A.dayKey(A.fc.dayStart(ts)); // a day runs from 4am, like the cards
  V.now = () => keyOf(Date.now());
  const pct = (got, of) => Math.round(100 * A.clamp(of ? got / of : 0, 0, 1));
  const due = () => { const c = A.fc.readyCounts(''); return c.new + c.learn + c.review; };
  V.paperName = (z) => {
    const sp = z.sprintId && A.sprint.byId(z.sprintId), s = A.subject(z.subjectId), ids = z.topicIds && z.topicIds.length ? z.topicIds : [z.topicId];
    if (z.title) return z.title; // an unseen paper (unseen.js)
    if (sp) return A.sprint.title(sp).replace(/\. .*/, '') + ', ' + (s ? s.name : '');
    if (/^mock/.test(z.shape || '')) return (s ? s.name : '') + ' mock';
    return ids.length === 1 ? V.tname(ids[0]) : (s ? s.name : '') + ', ' + ids.length + ' topics';
  };

  // fills in what has been finished since the last look. Saves only when something is new.
  const collect = () => {
    const D = A.state.days || {}; let fresh = false;
    const put = (k, f, v) => { if (k < FIRST || (D[k] && D[k][f] != null && !(f === 'c' && D[k].c < 0 && v >= 0))) return false; D[k] = Object.assign({}, D[k], { [f]: v }); fresh = true; return true; };
    (A.state.matches || []).forEach((m) => { if (m.source === 'ranked' && m.n > 0) put(keyOf(m.ts), 'q', pct(m.sessionScore != null ? m.sessionScore : m.correct / m.n, 1)); });
    (A.state.papers || []).forEach((z) => { if (z.marks && z.shape !== 'round' && put(keyOf(z.ts), 'p', pct(z.got, z.marks))) D[keyOf(z.ts)].n = V.paperName(z); });
    const k = V.now();
    if (!D[k] || D[k].c == null || D[k].c < 0) {
      const t0 = A.fc.dayStart(), first = {};
      (A.state.revlog || []).forEach((r) => { if (r.t >= t0 && r.q !== 'cram' && first[r.c] == null) first[r.c] = r.g; });
      const seen = Object.values(first);
      if (!due()) put(k, 'c', seen.length ? pct(seen.filter((g) => g > 0).length, seen.length) : -1);
    }
    if (fresh) { A.state.days = D; A.save(); }
  };
  const dayOf = V.dayOf = (k) => {
    const d = (A.state.days || {})[k] || {}, v = PARTS.map((f) => (d[f] == null ? null : d[f])), need = v.filter((x) => x !== -1).length, did = v.filter((x) => x !== null && x !== -1).length;
    const w = PARTS.reduce((a, f, i) => a + (v[i] === -1 ? 0 : SHARE[f]), 0), full = !v.includes(null) && did > 0;
    const p = full ? Math.round(v.reduce((a, x, i) => a + (x < 0 ? 0 : x * SHARE[PARTS[i]]), 0) / w) : null;
    return { k, v, need, did, p, g: p === null ? '' : letter(p), out: PARTS.map((f, i) => (v[i] === -1 ? 0 : SHARE[f] * 100 / w)), names: ['Cards', 'Qualifying', d.n || 'Paper'] };
  };

  /* ---------- what today's three parts are ---------- */
  const pace = (sid) => (A.PAPER_PACE[sid] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100);
  const cardMins = (n) => { const l = (A.state.revlog || []).slice(-300).map((r) => A.clamp((r.ms || 20000) / 1000, 5, 60)), avg = l.length > 20 ? l.reduce((a, x) => a + x, 0) / l.length : 25; return Math.max(1, Math.round(n * avg / 60)); };
  V.cardMins = cardMins;
  // the weakest topics of an exam with enough questions for a drill, priority topics first
  V.weakest = (e, marks) => {
    const tgt = e.target || (A.subject(e.subjectId) || {}).target || 'A', pri = e.priorityIds || [];
    return (e.topicIds || []).map((id) => ({ id, s: A.readiness(id, tgt) + (pri.length && pri.indexOf(id) < 0 ? 0.35 : 0) })).sort((a, b) => a.s - b.s)
      .filter((z) => !A.parts.unsaid(z.id) && A.paperPool({ subjectId: e.subjectId, topicIds: [z.id], done: true }).reduce((a, q) => a + A.qMarks(q), 0) >= marks).map((z) => z.id);
  };
  // Today's short paper. The subjects take turns: the one that has waited longest for a paper, sooner when its exam is close. It
  // goes on a topic you are revising today when it can, then on the weakest one you have already revised
  const paperToday = (q) => {
    const today = A.revise.today(), only = A.revise.only(), rev = A.revise.list().map((x) => x.id), last = {};
    (A.state.papers || []).filter((z) => z.shape !== 'round').forEach((z) => { last[z.subjectId] = Math.max(last[z.subjectId] || 0, z.ts); });
    const l = V.subjects().filter((s) => !only || only.includes(s.id)).map((s) => {
      const e = V.examsOf(s.id).find((x) => !x.result && x.date > today); if (!e || V.examsOf(s.id).some((x) => x.date === today)) return null;
      const d = A.daysBetweenKeys(today, e.date), wait = last[s.id] ? A.clamp((Date.now() - last[s.id]) / A.DAY, 0, 14) : 14;
      return { s, e, pull: (wait + 0.5) * (1 + 14 / (14 + d)) * (d <= 3 ? 4 : 1) };
    }).filter(Boolean).sort((a, b) => b.pull - a.pull);
    // when a close exam has the day, a topic with few questions still gets a shorter paper before another subject does
    for (const small of only ? [0, 1] : [0]) for (const { s, e } of l) {
      const m = s.id === 'econ' ? (small ? 9 : 25) : small ? 8 : 20, W = V.weakest(e, m), on = W.filter((x) => A.playCards.topicOn(s.id, x) || A.parts.partly(x)), two = (a) => a.find((x) => !q || x !== q.topicId);
      const id = W.find((x) => rev.includes(x)) || two(on) || two(W); if (id) return { sid: s.id, id, marks: m };
    }
    return null;
  };
  let memo = {};
  const plan = () => {
    const st = A.state, sig = [V.now(), st.questions.length, st.matches.length, (st.papers || []).length, (st.ranked || []).length, JSON.stringify((st.exams || []).map((e) => [e.date, e.topicIds, e.result])), (st.sprints || []).length, A.revise.list().map((x) => x.id), JSON.stringify(A.state.cardTopics || {}), JSON.stringify([(A.state.revise || {}).worked, (A.state.revise || {}).days])].join();
    if (memo.sig === sig) return memo;
    memo = { sig };
    memo.left = 0;
    try { const x = A.qtodayInput(); memo.q = A.qplan.plan(x).sessions[0] || null; const all = A.qplan.plan(Object.assign(x, { cardsDone: true })); memo.left = all.sessions.length; memo.why = all.notes.find((n) => /not at A\*/.test(n)) || ''; } catch (e) { memo.q = null; }
    const exam = A.focusExams()[0];
    if (!memo.q) { const id = exam && V.weakest(exam, 15)[0]; if (id) memo.q = { topicId: id, subjectId: exam.subjectId, name: A.topic(id).topic.name, size: 'quick', minutes: 20 }; }
    if (!memo.q) { const l = V.qualiPicks(), only = A.revise.only(); memo.q = (only && l.find((q) => only.includes(q.subjectId))) || l[0] || null; }
    memo.whole = A.unseen.today('', A.revise.only());
    memo.p = paperToday(memo.q);
    return memo;
  };
  V.plan = plan;
  // how many qualis today: the ones done, and the ones the scheduler still wants. It thinks again after each one
  V.qualiDay = () => { const done = A.qualisToday(), left = Math.max(plan().left, done ? 0 : 1); return { done, left, all: done + left, why: plan().why || '' }; };
  // the best topic to qualify on in each subject. Every subject always has one, whatever else is on today
  V.qualiPicks = () => {
    const x = A.qtodayInput(), subs = V.subjects(), done = new Set(x.sessionsToday.map((s) => s.topicId));
    return subs.map((s) => {
      const q = A.qplan.plan(Object.assign({}, x, { dayMode: 'school', cardsDone: true, focus: null, sessionsToday: [], exams: [], papersToday: [{ subjectId: '', topicIds: [...done] }], subjectsOff: subs.filter((z) => z !== s).map((z) => z.id) })).sessions[0];
      if (q) return q;
      const t = x.topics.filter((z) => z.subjectId === s.id && z.bank >= A.qplan.CFG.READY).sort((a, b) => done.has(a.id) - done.has(b.id) || (b.ready >= 3) - (a.ready >= 3) || (a.examDays == null) - (b.examDays == null) || (a.readiness || 0) - (b.readiness || 0))[0];
      return t ? { topicId: t.id, subjectId: s.id, name: t.name, size: 'quick', minutes: A.qplan.CFG.MINUTES } : null;
    }).filter(Boolean);
  };
  const legs = () => {
    const d = dayOf(V.now()), m = plan(), n = due(), out = [];
    if (d.v[0] !== -1 || n) out.push({ k: 'c', name: 'Cards', long: V.plural(n, 'card'), min: cardMins(n), score: d.v[0] >= 0 ? d.v[0] : null });
    const Q = V.qualiDay();
    out.push({ k: 'q', name: 'Qualify', long: d.v[1] != null ? (Q.left ? V.plural(Q.left, 'more quali') : 'Qualifying done') : m.q ? 'Qualify on ' + V.bare(m.q.name) : 'Qualify', min: m.q ? m.q.minutes : 20, score: d.v[1], tally: d.v[1] != null ? `${Q.done}/${Q.all}` : '' });
    const run = A.paperInProgress(), un = m.whole, fo = A.revise.focus(), sp = A.sprint.all().find((s) => A.sprint.isOpen(s) && !(fo && fo.whole.length && !fo.whole.includes(s.subjectId)) && ((A.state.exams || []).find((e) => e.id === s.examId) || { topicIds: [] }).topicIds.length); // a sprint with no topics picked cannot be sat
    const p = d.v[2] != null ? { name: d.names[2], min: 0 } : run ? { name: 'Carry on your paper', min: run.phase === 'mark' ? 5 : Math.max(1, Math.round((run.start + run.limit - Date.now()) / 60000)), run }
      : un ? { name: un.name, sub: 'Unseen paper', min: Math.ceil(A.unseen.limit(un)), unseen: un }
      : sp ? { name: A.sprint.title(sp).replace(/\. .*/, ''), sub: (A.subject(sp.subjectId) || {}).name, min: Math.round(sp.marks * pace(sp.subjectId)), sp } : m.p ? { name: V.tname(m.p.id), min: Math.round(m.p.marks * pace(m.p.sid)), drill: m.p } : { name: 'Sit a paper', min: 30 };
    out.push(Object.assign({ k: 'p', long: p.sp ? p.name + ', ' + p.sub : p.run || p.unseen || !p.drill ? p.name : p.name + ' paper', score: d.v[2] }, p));
    return out;
  };
  V.legs = () => { collect(); return legs(); };
  const START = {
    c: () => { if (V.$('#spreads') && V.deal) V.deal(); else A.fc.start('', false); },
    q: () => { const q = plan().q; if (A.ui.rk && !A.ui.rk.done) location.hash = '#/quali/ranked'; else if (q) A.acts.qtStart({ dataset: { t: q.topicId, z: q.size } }); else location.hash = '#/quali'; },
    p: () => {
      const l = legs().find((x) => x.k === 'p');
      if (l.run) location.hash = l.run.phase === 'mark' ? '#/papers/mark' : '#/papers/sit';
      else if (l.unseen) A.acts.unStart({ dataset: { id: l.unseen.id } });
      else if (l.sp) A.acts.spSit({ dataset: { id: l.sp.id } });
      else if (l.drill && l.score == null) V.drill(l.drill.sid, l.drill.id, l.drill.marks, 'next');
      else location.hash = '#/papers';
    }
  };
  // a short paper on one topic, opened straight away
  // Economics is practised by kind of question (V.marksFor): 'mcq' is a set of multiple choice, 9, 15 or 25 one question of that size
  V.drillPlan = (sid, id, marks, grade, sub) => {
    let kind = sid === 'econ' ? marks : '', noMcq = false; const n = kind === 'mcq' ? V.MCQ_SET : +marks;
    // half revised: only the parts that are done. An S paper is the whole topic, so it is only given when it is asked for
    const half = !sub && A.parts.partly(id), done = half && grade !== 'S';
    if (half && grade === 'next' && A.nextPaperGrade([id]) === 'S') grade = 'A*';
    // 40 marks of Economics is one whole data context, but only one really at the grade and not sat in the last fortnight. No
    // context is a B, so otherwise it is a mixed paper at the grade, without multiple choice when the next exam has none
    if (kind === 40) {
      const g = grade === 'next' ? A.nextPaperGrade([id]) : grade, at = g === 'S' ? 'A*' : g;
      if (!A.paperPool({ subjectId: sid, topicIds: [id], kind, done }).some((q) => A.gradeFor(A.qRating(q)) === at && !(Date.now() - (q.paperAt || 0) < 14 * A.DAY))) { kind = ''; noMcq = !!(V.examFor(sid) || {}).noMcq; }
    }
    const pl = A.paperPlan({ subjectId: sid, topicIds: [id], sub: sub || '', marks: n, grade, kind, noMcq, done });
    pl.qs.sort((a, b) => A.qRating(a) - A.qRating(b));
    return { pl, grade, done };
  };
  V.drill = (sid, id, marks, asked, sub) => {
    if (A.paperInProgress() && !confirm('A paper is already running. Throw it away and start this one?')) return;
    const { pl, grade, done } = V.drillPlan(sid, id, marks, asked, sub);
    if (!pl.qs.length) { A.toast(done ? 'No questions like that on the parts you’ve done yet' : 'No questions for this topic yet'); return; }
    A.startPaper(pl, { subjectId: sid, topicIds: [id], sub: sub || '', shape: 'drill', grade });
  };
  A.acts.v4leg = (el) => START[el.dataset.k]();
  V.bar = () => {
    collect();
    const L = legs(), left = L.filter((x) => x.score == null), nx = left[0], y = dayOf(A.dayKey(A.fromKey(V.now()) - A.DAY)), here = V.key() === 'days', min = left.reduce((a, x) => a + x.min, 0);
    return `${here || y.p === null ? '' : `<a class="yday" href="#/days" aria-label="Yesterday was ${y.g ? 'grade ' + y.g : y.p + ' out of 100'}. See every day">Yesterday${V.rk(y.g)}</a>`}
      <div class="legs">${L.map((x) => `<button data-act="v4leg" data-k="${x.k}" class="${x.score != null ? 'done' : x === nx ? 'on' : ''}" style="flex:${A.clamp(x.min || 12, 12, 30)}"><span>${esc(x.name)}${x.tally ? ` <em>${x.tally}</em>` : ''}</span>${x.score != null ? V.rk(letter(x.score)) : `<small>${x.min} min</small>`}</button>`).join('')}</div>
      ${nx ? `<button class="go" data-act="v4leg" data-k="${nx.k}">${left.length < L.length ? 'Next: ' + esc(nx.k === 'p' && nx.drill ? 'a paper' : nx.name) : 'Start today'}<small>${min} min</small></button>` : `<a class="go" href="#/days">Today's grade${V.rk(dayOf(V.now()).g)}</a>`}`;
  };

  /* ---------- the page with every day on it ---------- */
  let shown = null, seenGrade = '';
  const YS = (p) => A.clamp((p - 40) / 62 * 100, 2, 100);
  const long = (k) => V.date(k);
  const short = (d) => (d.v[2] == null ? '' : d.names[2]);
  const one = () => {
    const now = V.now(), d = dayOf(shown), low = d.out.map((x, i) => (d.v[i] == null ? 0 : x - x * Math.max(0, d.v[i]) / 100)).reduce((b, v, i, a) => (v > a[b] ? i : b), 0), up = d.p === null ? null : CUTS[CUTS.findIndex((c) => c[0] === d.g) - 1], nx = legs().find((x) => x.score == null);
    const r1 = (x) => Math.round(x * 10) / 10;
    return `<p class="mono">${shown === now ? 'Today, ' : ''}${long(shown)}</p>${d.p === null ? `<p class="nog">${d.did} of ${d.need} done</p><p class="soft">${shown === now ? 'Finish them all to get your grade.' : 'No grade, because the day was not finished.'}</p>` : `<div class="dg"><b data-g="${d.g}">${d.g || '–'}</b><p>${d.p}<small>out of 100</small></p></div>`}
      <div>${d.names.map((x, i) => (d.v[i] === -1 ? '' : `<div class="meter" style="--c:#f7d6cf"><span>${esc(x)}</span><span>${d.v[i] == null ? 'Not done' : r1(d.v[i] * d.out[i] / 100) + ' / ' + r1(d.out[i])}</span><i><b style="width:${d.v[i] || 0}%"></b></i></div>`)).join('')}</div>
      ${d.p === null ? (shown === now && nx ? `<p class="acts"><button class="go" data-act="v4leg" data-k="${nx.k}">${d.did ? 'Next: ' + esc(nx.name) : 'Start today'}</button></p>` : '') : `<p class="soft">${up ? `${up[1] - d.p} more for ${V.an(up[0])}. ${esc(d.names[low])} cost you the most.` : 'The top grade.'}</p>`}`;
  };
  A.routes.days = {
    render() {
      collect();
      const now = V.now(), n = A.daysBetweenKeys(FIRST, now), keyAt = (i) => A.dayKey(A.fromKey(FIRST) + i * A.DAY), all = Array.from({ length: n + 1 }, (_, i) => dayOf(keyAt(i))), G = all.filter((d) => d.p !== null), T = all[n];
      if (!shown || shown < FIRST || shown > now) shown = now;
      const avg = (f) => (G.length ? Math.round(G.reduce((a, d) => a + f(d), 0) / G.length) : null), part = [0, 1, 2].map((i) => { const l = all.map((d) => d.v[i]).filter((x) => x != null && x >= 0); return l.length ? Math.round(l.reduce((a, x) => a + x, 0) / l.length) : null; });
      const low = part.reduce((b, v, i) => (v != null && (b < 0 || v < part[b]) ? i : b), -1), best = G.length ? Math.max(...G.map((d) => d.p)) : null;
      let run = 0; for (let i = T.p === null ? n - 1 : n; i >= 0 && all[i].p !== null; i--) run++;
      const from = Math.max(0, Math.floor(n / 7) * 7 - 28), len = Math.max(14, Math.ceil((n - from + 1) / 7) * 7), fresh = T.p !== null && seenGrade !== now ? now : ''; if (T.p !== null) seenGrade = now;
      const stat = (a, b) => `<div><dt>${a}</dt><dd>${b}</dd></div>`, gr = (p) => (p === null ? '–' : V.rk(letter(p)) + p);
      return `<div class="dhead"><h1>Every <i>today.</i></h1><dl>${stat('Average', gr(avg((d) => d.p)))}${stat('Best', gr(best))}${stat('In a row', V.plural(run, 'day'))}</dl></div>
      <div class="dtop"><section class="panel trace" aria-label="Your grade each day"><div class="plot">${CUTS.slice(0, 4).map(([g, c]) => `<div class="cutline" style="bottom:${YS(c)}%"><span>${g}</span></div>`).join('')}<div class="cols" style="--n:${len}">${Array.from({ length: len }, (_, j) => { const i = from + j, d = all[i], day = new Date(A.fromKey(keyAt(i))), lab = day.getDate() + (j % 7 && day.getDate() !== 1 ? '' : `<u>${day.toLocaleDateString('en-GB', { month: 'short' })}</u>`); if (!d) return `<div class="col soon"><small>${lab}</small></div>`; return `<button class="col${d.k === now ? ' now' : ''}${d.p === null ? ' open' : ''}${d.k === fresh ? ' fresh' : ''}" data-act="v4day" data-k="${d.k}" aria-pressed="${d.k === shown}" style="--h:${d.p === null ? 0 : YS(d.p)}%;--i:${j}" aria-label="${long(d.k)}, ${d.p === null ? `${d.did} of ${d.need} done` : `${d.g ? 'grade ' + d.g + ', ' : ''}${d.p} out of 100`}"><i data-g="${d.g}"></i>${d.p === null ? `<b class="part">${d.did}/${d.need}</b>` : `<b class="lt" data-g="${d.g}">${d.g}</b>`}<small>${lab}</small></button>`; }).join('')}</div></div></section><aside class="panel dsel" id="dsel" aria-live="polite">${one()}</aside></div>
      <div class="dlow"><section class="panel dlist"><div class="phead"><h2>Every grade</h2></div><div class="drow dh"><span>Day</span><span>Grade</span><span>Score</span><span>Cards</span><span>Qualifying</span><span>Paper</span></div>${all.slice().reverse().map((d) => `<button class="drow" data-act="v4day" data-k="${d.k}" aria-pressed="${d.k === shown}"><span>${d.k === now ? 'Today' : V.date(d.k, { weekday: 'short', day: 'numeric', month: 'short' })}</span><span>${V.rk(d.g)}</span><span class="sc">${d.p === null ? `${d.did} of ${d.need} done` : d.p}</span>${d.v.map((x, i) => `<span>${i === 2 ? `<em>${esc(short(d))}</em>` : ''}${x == null ? '–' : x < 0 ? 'None due' : letter(x) || x + '%'}</span>`).join('')}</button>`).join('')}</section>
      <div class="dstat"><section class="panel"><h2>How often you get each</h2>${CUTS.map(([g]) => { const c = G.filter((d) => d.g === g).length; return `<div class="often"><span>${V.rk(g)}</span><i><b data-g="${g}" style="width:${G.length ? c / G.length * 100 : 0}%"></b></i><em>${c}</em></div>`; }).join('')}</section>
      ${low < 0 ? '' : `<section class="panel"><h2>What holds your grade back</h2>${['Cards', 'Qualifying', 'Papers'].map((x, i) => (part[i] == null ? '' : `<div class="meter" style="--c:${i === low ? '#f7d6cf' : '#8a8780'}"><span>${x}</span><span>${letter(part[i]) ? letter(part[i]) + ', ' : ''}${part[i]}%</span><i><b style="width:${part[i]}%"></b></i></div>`)).join('')}</section>`}</div></div>`;
    },
    mount() { // on a phone the chart scrolls: start at today
      const c = V.$('.plot'), n = A.daysBetweenKeys(FIRST, V.now()), i = n - Math.max(0, Math.floor(n / 7) * 7 - 28);
      if (c) c.scrollLeft = (i + 1) * 42 - c.clientWidth * 0.7;
    }
  };
  A.acts.v4day = (el) => { shown = el.dataset.k; V.$$('[data-act=v4day]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.k === shown)); V.$('#dsel').innerHTML = one(); };
})();
