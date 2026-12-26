/* Home "Today's Qualifying" card: advice only. Builds the input for A.qplan (qscheduler.js) from the app's data, shows what
   it suggests with a reason, and records Leith's "Smart? Yes / No" on each suggestion in state.qfeedback for tuning later.
   Nothing is booked and no points are scored. Rules: docs/qualifying-scheduler.md. */
(function () {
  const A = window.A, Q = A.qplan, esc = A.esc;
  if (!Q) return;
  const DAY = A.DAY;
  const today = () => A.dayKey(Date.now());
  const fb = () => (A.state.qfeedback = A.state.qfeedback || []);

  /* ---------- the history of Ranked weekends, per topic: score, what the rating predicted, and the due date they leave ---------- */
  const history = () => {
    const by = {};
    (A.state.matches || []).filter((m) => m.source === 'ranked' && m.n > 0 && m.topicId).sort((a, b) => a.ts - b.ts).forEach((m) => {
      const score = A.clamp(m.sessionScore ?? m.correct / m.n, 0, 1), expected = m.before != null && m.opp ? A.expected(m.before, m.opp) : null;
      (by[m.topicId] = by[m.topicId] || []).push({ ts: m.ts, subjectId: m.subjectId, score, expected, size: m.size, n: m.n });
    });
    Object.keys(by).forEach((id) => {
      let sched = null; by[id].forEach((h) => { sched = Q.afterSession(sched, h.score, h.ts, h.expected); });
      by[id].sched = sched;
    });
    return by;
  };

  // the soonest upcoming exam or test that lists this topic
  const examMap = () => {
    const m = {}, all = A.focusExams ? A.focusExams() : [], soon = {}, SOON = A.revise ? A.revise.CFG.SOON : 60;
    all.forEach((e) => { if (e.test && A.daysBetweenKeys(today(), e.date) <= SOON) soon[e.subjectId] = 1; });
    // with a mock or school test close, only what is on one counts, the same rule as Revise
    all.filter((e) => !soon[e.subjectId] || A.daysBetweenKeys(today(), e.date) <= SOON).forEach((e) => {
      const d = A.daysBetweenKeys(today(), e.date), target = 'A*'; // three A*s is a must (Leith, 25 Dec 2026)
      (e.topicIds || []).forEach((id) => { if (!m[id] || d < m[id].d) m[id] = { d, name: e.name, target }; });
    });
    return m;
  };

  A.qtodayInput = (now) => {
    now = now || Date.now();
    const hist = history(), ex = examMap(), key = A.dayKey(now), t0 = new Date(now).setHours(0, 0, 0, 0);
    const topics = [], subjectLast = {}, sessionsToday = [];
    // One pass over the bank, even with hundreds of topics.
    const pools = new Map();
    for (const q of A.state.questions) {
      if (q.type === 'trace' || A.fmtOf(q) !== 'exam' || !A.qualiFits(q) || !A.parts.ok(q) || A.parts.unsaid(q.topicId)) continue;
      if (!pools.has(q.topicId)) pools.set(q.topicId, []);
      pools.get(q.topicId).push(q);
    }
    // Qualifying is a test of what is already revised (Leith, 25 Dec 2026). 0: revised before today, 1: revised today, 2: not yet
    const PC = A.playCards, day0 = A.fc ? A.fc.dayStart(now) : t0, tier = (sid, id) => (!PC || A.parts.partly(id) ? 0 : !PC.topicOn(sid, id) ? 2 : PC.revisedAt(id) >= day0 ? 1 : 0);
    A.state.subjects.forEach((s) => s.topics.forEach((t, i) => {
      const g = A.topicGrade(t.id, now), h = hist[t.id] || [], e = ex[t.id];
      const pool = pools.get(t.id) || [];
      h.forEach((x) => { if (!subjectLast[s.id] || x.ts > subjectLast[s.id]) subjectLast[s.id] = x.ts; });
      topics.push({ id: t.id, tier: tier(s.id, t.id), subjectId: s.id, name: t.name, order: i, grade: g ? g.g || 'under B' : null, slipped: g ? g.due : false, slipIn: g ? g.slipIn : null,
        r: g ? g.r : A.START_R, conf: g ? g.conf : 0, last: A.tstate(t.id).last, scores: h.map((x) => x.score), deltas: h.filter((x) => x.expected != null).map((x) => x.score - x.expected),
        sched: h.sched || null, sessions7: h.filter((x) => now - x.ts < 7 * DAY).length, bank: pool.length, ready: pool.filter((q) => A.qx.notReady(q) === 0).length,
        examDays: e ? e.d : null, examName: e ? e.name : null, readiness: e ? A.readiness(t.id, e.target) : null });
      h.forEach((x, k) => { if (x.ts >= t0 && x.ts <= now) sessionsToday.push({ ts: x.ts, topicId: t.id, subjectId: s.id, score: x.score, expected: x.expected, size: x.size || (x.n <= 3 ? 'quick' : 'standard'), probe: k === 0 }); });
    }));
    sessionsToday.sort((a, b) => a.ts - b.ts);
    // papers: a sprint booked for today blocks its subject; a paper done today marks its topics as done
    const papersToday = [];
    ((A.sprint && A.sprint.all && A.sprint.all()) || []).forEach((sp) => {
      if (sp.status !== 'booked' || sp.day !== key) return;
      const f = A.revise && A.revise.focus ? A.revise.focus() : null; if (f && (f.whole.length || f.close.includes(sp.subjectId))) return; // with a weak test this close, a booked paper does not hold its Qualifying up
      const e = (A.state.exams || []).find((z) => z.id === sp.examId);
      if (!e || !(e.topicIds || []).length) return; // it cannot be sat until its topics are picked, so it holds nothing up
      papersToday.push({ subjectId: sp.subjectId, topicIds: e.topicIds });
    });
    // only the subject is blocked for a booked sprint; topics of a paper already sat today are done
    const donePapers = (A.state.papers || []).filter((p) => p.ts >= t0).map((p) => ({ subjectId: '', topicIds: p.topicIds || [p.topicId] }));
    const c = A.fc ? A.fc.readyCounts('', now) : { new: 0, learn: 0, review: 0 }, due = c.new + c.learn + c.review;
    // a school holiday counts as a weekend day (the dates are in revise.js)
    const dayMode = A.revise && A.revise.load(key) > 1 ? 'weekend' : undefined;
    // a close test with weak topics takes over Qualifying too (R.focus in revise.js)
    const f = A.revise && A.revise.focus ? A.revise.focus() : null, fe = f && (A.state.exams || []).find((e) => e.id === f.exam);
    return { now, dayMode, focus: f && { whole: f.whole.length > 0, ids: f.ids, share: f.share, name: fe ? fe.name : 'exam' }, topics, sessionsToday, papersToday: papersToday.concat(donePapers), cardsDone: due === 0, cardsDue: due, subjectLast,
      exams: (A.state.exams || []).filter((e) => e.date).map((e) => ({ subjectId: e.subjectId, name: e.name, date: e.date })) };
  };

  /* ---------- Smart? answers ---------- */
  const answerFor = (topicId) => fb().find((f) => f.day === today() && f.topicId === topicId);
  A.acts.qtSmart = (el) => {
    const id = el.dataset.t, a = el.dataset.a, cur = answerFor(id);
    if (cur && cur.answer === a) { A.state.qfeedback = fb().filter((f) => f !== cur); }
    else if (cur) cur.answer = a;
    else {
      const p = A.ui.qtoday && A.ui.qtoday.sessions.find((s) => s.topicId === id);
      if (!p) return;
      fb().push({ id: A.uid(), ts: Date.now(), day: today(), topicId: id, subjectId: p.subjectId, size: p.size, need: p.need, why: p.why, slot: A.ui.qtoday.sessions.indexOf(p) + 1, kind: A.ui.qtoday.kind, answer: a });
    }
    if (A.state.qfeedback.length > 600) A.state.qfeedback = A.state.qfeedback.slice(-600);
    A.save(); A.render();
  };

  /* ---------- the card ---------- */
  const KIND = { school: 'school day', weekend: 'weekend day', light: 'light day', off: 'day off' };
  A.qtodayHtml = () => {
    let input, p;
    try { input = A.qtodayInput(); p = Q.plan(input); } catch (e) { return ''; }
    A.ui.qtoday = p;
    let more = 0;
    if (!input.cardsDone) { const q2 = Q.plan(Object.assign({}, input, { cardsDone: true })); more = Math.max(0, q2.sessions.length - p.sessions.length); }
    const mins = p.sessions.reduce((a, s) => a + s.minutes, 0);
    const rows = p.sessions.map((s, i) => {
      const sub = A.subject(s.subjectId) || { name: '', color: 'var(--muted)' }, ans = answerFor(s.topicId), a = ans ? ans.answer : '';
      return `<div class="qt-row"><span class="qt-dot" style="background:${sub.color}" aria-hidden="true"></span>
        <div class="qt-main"><div class="qt-top"><span class="qt-name">${esc(s.name)}</span><span class="tag2">ABOUT ${s.minutes} MIN</span></div>
          <div class="qt-sub" style="color:${sub.color}">${esc(sub.name)}</div>
          <p class="qt-why">${esc(s.why)}</p>
          <div class="qt-act"><button class="btn ghost sm" data-act="qtStart" data-t="${s.topicId}" data-z="${s.size}">Start</button>
            <span class="qt-smart" role="group" aria-label="Is this a smart suggestion?"><span class="label">Smart?</span>
              <button class="chip ${a === 'yes' ? 'on' : ''}" data-act="qtSmart" data-t="${s.topicId}" data-a="yes" aria-pressed="${a === 'yes'}">Yes</button>
              <button class="chip ${a === 'no' ? 'on' : ''}" data-act="qtSmart" data-t="${s.topicId}" data-a="no" aria-pressed="${a === 'no'}">No</button></span></div></div></div>`;
    }).join('');
    const head = p.sessions.length ? `${p.done ? p.done + ' done. ' : ''}${p.sessions.length} suggested, about ${mins} minutes` : (p.done ? p.done + ' done today' : 'Nothing today');
    const notes = p.notes.filter((n) => !/^After your cards/.test(n)).slice(0, 2).map((n) => `<p class="note" style="margin:0">${esc(n)}</p>`).join('');
    const lesson = p.lessons && p.lessons.length ? `<p class="note" style="margin:0"><b style="color:var(--text);font-weight:500">Worth a lesson with Claude:</b> ${esc(p.lessons.slice(0, 2).map((l) => l.name).join(' and '))}. Qualifying keeps scoring low there.</p>` : '';
    const thin = p.wantedButThin && p.wantedButThin.length ? `<p class="note" style="margin:0;font-size:13px">Waiting for questions: ${esc(p.wantedButThin.slice(0, 3).map((t) => t.name).join(', '))}${p.wantedButThin.length > 3 ? ' and more' : ''}.</p>` : '';
    const cards = !input.cardsDone ? `<p class="note" style="margin:0">Cards first: ${input.cardsDue} due today.${more ? ' Finish them and ' + more + ' more ' + (more === 1 ? 'session appears' : 'sessions appear') + ' here.' : ''}</p>` : '';
    return `<section class="panel col qt" id="qtoday" aria-label="Today's Qualifying" style="gap:6px">
      <div class="qt-head"><div><span class="label">Today's Qualifying</span><span class="mono qt-meta">${new Date().toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' }).toUpperCase()} · ${KIND[p.kind].toUpperCase()}</span></div><span class="tag2 am">ADVICE ONLY</span></div>
      <h2 class="h3 qt-title">${esc(head)}</h2>
      ${rows || '<p class="note" style="margin:6px 0">' + esc(p.notes[0] || 'No Qualifying suggested today.') + '</p>'}
      <div class="qt-foot">${cards}${notes}${lesson}${thin}<p class="note" style="margin:0;font-size:13px">Nothing is booked and no points yet. Tap Smart? Yes or No on each suggestion: your answers are how this gets better.</p></div></section>`;
  };
})();
