/* Qualifying scheduler, step one: a plain function. Data in, a short list of Qualifying sessions out.
   No screens, no booking, no points, no saved state: nothing in the app calls it yet. Rules: docs/qualifying-scheduler.md.
   Plan: plans/qualifying-scheduler.md. Replay tool: tools/qplan/replay.js.

   A.qplan.plan(input) says what Qualifying to do next today. A.qplan.afterSession(sched, score, now) moves a topic's
   due date after a session. Both work on plain objects so they can be replayed in node (module.exports). */
(function (root) {
  const DAY = 86400000;
  const CFG = {
    // the need score is a weighted mix of five parts, each 0 to 1
    W: { exam: 0.35, overdue: 0.25, weak: 0.2, slip: 0.1, info: 0.1 },
    CAP: { school: 3, weekend: 5, light: 1, off: 0 },        // sessions a day (Leith: 3 school day, 5 weekend day or holiday)
    MOST: { school: 5, weekend: 7 },                          // the most the planner asks for when he is behind
    PER_TOPIC: 3,                                             // sessions it takes to get a topic from nothing to an A*
    MINUTES: 20,                                              // a session is three questions, one in each of Q1, Q2 and Q3
    GAPS: [2, 4, 7, 14, 28],                                  // days until a topic is due again: 2 for a first or middling session, then longer as it keeps going well
    MISS_GAPS: [1, 2, 4, 7],                                  // after 1, 2, 3, 4+ poor sessions in a row on a topic
    LESSON_AFTER: 3,                                          // this many poor sessions in a row: suggest a lesson or a Fix-these paper
    SMALL_BANK: [[9, 14], [20, 7]],                           // a topic with fewer than [questions] questions waits at least [days] between sessions
    EXAM_SHOW: 60,                                            // the exam is only given as a reason when it is this close (days)
    GOOD: 0.75, POOR: 0.5,                                    // a good session, and a poor one (share of the marks)
    READY: 3,                                                 // ready (not resting) questions a session needs
    EXAM_HALF: 14,                                            // exam pressure is 1/(1 + days/EXAM_HALF)
    TOP_RATING: 1900,                                         // the rating of an A*, what weakness is measured against
    SLIP_WARN: 7,                                             // days before a grade has to be defended when that starts to count
    SUBJECT_FLOOR_DAYS: 3,                                    // a subject with something to test gets a slot at least this often
    SAME_SUBJECT: 0.8,                                        // each slot already given to a subject multiplies its other topics by this
    YESTERDAY: 0.5,                                           // played yesterday and not due: need halves
    EXAM_NEAR: 14,                                            // an exam this close lifts the weekly limit on its topics
    MAX_PER_WEEK: 2,                                          // sessions on one topic in 7 days, unless its exam is near (then no limit)
    PROBES: { school: 1, weekend: 2, light: 0, off: 0 }       // sessions a day on topics with no grade yet (reserved, or the unmeasured ones never get a turn)
  };

  const key = (t) => { const d = new Date(t); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  const mid = (t) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
  const kd = (k) => { const p = k.split('-').map(Number); return new Date(p[0], p[1] - 1, p[2]).getTime(); };
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const pct = (x) => Math.round(x * 100);

  // a day's kind: school day or weekend day unless the caller says otherwise (off, light, or a holiday as a weekend)
  const dayKind = (now, override) => (override && CFG.CAP[override] != null ? override : [0, 6].indexOf(new Date(now).getDay()) >= 0 ? 'weekend' : 'school');

  /* ---------- how far behind he is ---------- */
  // Leith, 25 Dec 2026: three A*s is a must, so the day gets as many sessions as it takes. Behind means topics on a coming
  // test that are not at A* yet. rate: sessions a school day needs to get them all there in time (a weekend day holds more).
  // bySub: how far each subject is from A*, 0 to 1.
  function pace(topics) {
    const WEEKEND = CFG.CAP.weekend / CFG.CAP.school, DAY_AVG = (5 + 2 * WEEKEND) / 7, sum = {}, n = {}; let work = 0, short = 0;
    (topics || []).forEach((t) => {
      if (t.examDays == null || t.examDays < 1) return;
      const gap = t.grade ? clamp(1 - (t.readiness || 0), 0, 1) : 1;
      if (gap >= 0.1) short++;
      work += gap * CFG.PER_TOPIC / t.examDays; sum[t.subjectId] = (sum[t.subjectId] || 0) + gap; n[t.subjectId] = (n[t.subjectId] || 0) + 1;
    });
    const bySub = {}; Object.keys(sum).forEach((s) => { bySub[s] = sum[s] / n[s]; });
    return { school: work / DAY_AVG, weekend: work / DAY_AVG * WEEKEND, short, bySub };
  }

  /* ---------- how a session went, against what the rating predicted ---------- */
  // A Ranked weekend is built from B, A and A* level questions, so even a well rated student scores about 55%. A flat
  // 75% / 50% line would call half of all sessions poor. So a session is judged against its expected score (the caller
  // works it out from the topic rating and the questions' ratings): good is 10 points above that (or 75%), poor is 15 below
  // (but never judged poor above 50% or below 20%). With no expected score, 60% is used.
  function judge(score, expected) {
    const e = expected == null ? 0.6 : expected;
    if (score >= Math.min(CFG.GOOD, e + 0.1)) return 'good';
    if (score < clamp(e - 0.15, 0.2, CFG.POOR)) return 'poor';
    return 'ok';
  }

  /* ---------- the due date of a topic, after a session ---------- */
  // sched: { gapIdx, missN, due }. score: share of the marks, 0 to 1. expected: the score the rating predicted (optional). Returns a copy.
  // Good: the gap grows 4, 7, 14, 28 days. Middling: 2 days. Poor: back in 1 day, then 2, 4 and 7 days as it keeps going badly.
  function afterSession(sched, score, now, expected) {
    const s = Object.assign({ gapIdx: -1, missN: 0, due: null }, sched || {}), v = judge(score, expected);
    if (v === 'good') { s.gapIdx = Math.min(CFG.GAPS.length - 1, Math.max(s.gapIdx, 0) + 1); s.missN = 0; }
    else if (v !== 'poor') { s.gapIdx = Math.max(0, s.gapIdx); s.missN = 0; }
    else { s.gapIdx = 0; s.missN = (s.missN || 0) + 1; }
    const gap = v === 'poor' ? CFG.MISS_GAPS[Math.min(CFG.MISS_GAPS.length, s.missN) - 1] : CFG.GAPS[s.gapIdx];
    s.gap = gap; s.due = mid(now) + gap * DAY;
    return s;
  }

  /* ---------- the need score of one topic ---------- */
  // t: { id, subjectId, name, grade (B..S, 'under B', or null when never tested), slipped (its grade has to be defended), slipIn (days until it has to be, or null), r, conf (0..1),
  //      last (ts or null), scores (recent session scores, newest last), sched {gapIdx, missN, due, gap}, sessions7 (sessions in the last 7 days), bank (all its questions), order (spec order), ready (questions not resting),
  //      examDays (days to its soonest exam or test, or null), examName, readiness (0..1 for that exam), snoozeUntil, pinned }
  function need(t, now) {
    const P = {};
    const u = t.examDays == null ? 0 : 1 / (1 + Math.max(0, t.examDays) / CFG.EXAM_HALF);
    P.exam = t.grade || t.readiness != null ? clamp(1 - (t.readiness || 0), 0, 1) * u : u * 0.5;
    const s = t.sched || {}, daysLate = s.due != null ? (now - s.due) / DAY : null;
    P.overdue = daysLate != null && daysLate > 0 ? clamp(daysLate / Math.max(2, s.gap || 1), 0, 1) : 0;
    const rw = t.grade ? clamp((CFG.TOP_RATING - t.r) / 700, 0, 1) : 0;
    // recent sessions against what the rating predicted: 0 is as expected, negative is worse. Weak when below.
    const dl = (t.deltas || []).slice(-3), dv = dl.length ? dl.reduce((a, b) => a + b, 0) / dl.length : null;
    P.weak = dv == null ? rw : 0.6 * rw + 0.4 * clamp(0.5 - dv, 0, 1);
    P.slip = !t.grade ? 0 : t.slipped ? 1 : t.slipIn != null && t.slipIn <= CFG.SLIP_WARN ? 1 - t.slipIn / CFG.SLIP_WARN : 0;
    P.info = t.grade ? 1 - clamp(t.conf == null ? 0.5 : t.conf, 0, 1) : 1;
    let n = 0; Object.keys(CFG.W).forEach((k) => { n += CFG.W[k] * P[k]; });
    // not due yet: a topic that went well lately waits, but exam pressure softens that
    const untilDue = s.due != null ? (s.due - now) / DAY : 0;
    let mult = 1;
    if (untilDue > 0) mult = (0.4 + 0.5 * u) + (1 - (0.4 + 0.5 * u)) * (1 - Math.min(1, untilDue / Math.max(1, s.gap || 1)));
    const yday = t.last != null && mid(now) - mid(t.last) === DAY;
    if (yday && untilDue > 0) mult *= CFG.YESTERDAY;
    if (t.pinned) mult *= 1.5;
    return { need: n * mult, P, mult };
  }

  // one plain sentence on why this topic, from its two biggest parts
  function reasonFor(t, P, now) {
    const late = t.sched && t.sched.due != null && now != null ? (now - t.sched.due) / DAY : 0;
    const bits = [];
    const add = (k, text) => bits.push([P[k] * CFG.W[k], text]);
    if (!t.grade) bits.push([9, t.tier === 2 ? 'You have not revised this yet, so it only finds out where you are starting from.' : t.tier != null ? 'You have revised this but not been tested on it yet.' : 'Not measured yet, so the app cannot tell where you stand.']);
    if (t.examDays != null && t.examDays <= CFG.EXAM_SHOW) add('exam', (t.examName || 'An exam') + ' is in ' + t.examDays + ' days and this topic is ' + pct(t.readiness || 0) + '% ready.');
    if (P.overdue > 0) add('overdue', 'It was due ' + Math.max(1, Math.round(late)) + (Math.round(late) <= 1 ? ' day' : ' days') + ' ago' + (t.scores && t.scores.length ? ', and you scored ' + pct(t.scores[t.scores.length - 1]) + '% last time.' : '.'));
    if (P.slip > 0) add('slip', t.slipped ? 'It was left so long that its grade has to be defended.' : 'Its grade has to be defended in ' + t.slipIn + (t.slipIn === 1 ? ' day' : ' days') + ' if you leave it.');
    if (P.weak > 0.3) add('weak', 'One of your weaker topics' + (!t.grade ? '' : t.grade === 'under B' ? ' (working towards B)' : ' (grade ' + t.grade + ')') + '.');
    if (t.grade && P.info > 0.5) add('info', 'The app is not sure of this grade yet.');
    bits.sort((a, b) => b[0] - a[0]);
    return bits.slice(0, 2).map((b) => b[1]).join(' ') || 'Keeps the topic warm.';
  }

  /* ---------- the plan ---------- */
  // input: { now, dayMode ('school'|'weekend'|'light'|'off', optional), topics [], exams [{subjectId, name, date, test}],
  //          sessionsToday [{topicId, subjectId, score, expected, poor, size, probe}], papersToday [{subjectId, topicIds}], cardsDone (false when the
  //          day's cards target is not done), subjectLast {subjectId: ts of the last session}, subjectsOff [subjectId] }
  // focus: { whole (a test tomorrow with weak topics: only its topics), ids, share { subjectId: its part of today, 0 to 1 }, name }, or null
  function plan(input) {
    const F = input.focus, whole = !!(F && F.whole), inTest = {}, now = input.now, notes = [], skipped = [];
    const kind = dayKind(now, input.dayMode), today = key(now);
    const done = input.sessionsToday || [], papers = input.papersToday || [];
    const p = pace(input.topics), behind = CFG.MOST[kind] && p[kind] > CFG.CAP[kind];
    let cap = behind ? Math.min(CFG.MOST[kind], Math.ceil(p[kind])) : CFG.CAP[kind];
    // half the day measures topics with no grade when he is behind, because they are the furthest from A*
    const PROBES = behind ? Math.max(CFG.PROBES[kind], Math.ceil(cap / 2)) : CFG.PROBES[kind];
    if (behind) notes.push(p.short + ' topics on your next tests are not at A* yet, so today has ' + cap + '.');
    if (whole) { F.ids.forEach((id) => { inTest[id] = 1; }); notes.push('Your ' + F.name + ' is tomorrow and parts of it are weak, so every session is on it.'); }
    let dayBefore = false;
    const blocked = {}; (input.subjectsOff || []).forEach((s) => { blocked[s] = 'switched off'; });
    papers.forEach((p) => { if (p.subjectId) blocked[p.subjectId] = 'a paper is booked today'; });
    (input.exams || []).forEach((e) => {
      const d = Math.round((kd(e.date) - mid(now)) / DAY);
      if (d === 0) blocked[e.subjectId] = 'its test is today';
      if (d === 1 && !whole) { cap = Math.min(cap, 1); dayBefore = true; notes.push('The day before ' + e.name + ': one light session on something strong, nothing new.'); }
    });
    const doneTopics = {}; done.forEach((s) => { doneTopics[s.topicId] = 1; });
    papers.forEach((p) => (p.topicIds || []).forEach((id) => { doneTopics[id] = 1; }));
    let remaining = Math.max(0, cap - done.length);
    if (!remaining) {
      return { date: today, kind, cap, done: done.length, sessions: [], skipped, notes: notes.concat(cap ? ['That is today\'s Qualifying. More is optional.'] : ['Qualifying is off today.']), wantedButThin: [], lessons: [] };
    }
    const isPoor = (x) => (x.poor != null ? x.poor : judge(x.score, x.expected) === 'poor');
    const lastTwoPoor = done.length >= 2 && done.slice(-2).every(isPoor);
    const easyMode = lastTwoPoor || dayBefore;
    const afterCards = input.cardsDone === false;
    if (lastTwoPoor) { remaining = Math.min(remaining, 1); notes.push('Two rough sessions in a row: one easy one on a strong topic, then stop. Tired tests give poor ratings.'); }
    if (afterCards) { remaining = Math.min(remaining, 1); notes.push('After your cards: today\'s cards come first, so just one for now.'); }

    // candidates
    const cands = [], thin = [];
    (input.topics || []).forEach((t) => {
      if (blocked[t.subjectId]) return skipped.push({ topicId: t.id, name: t.name, why: blocked[t.subjectId] });
      if (whole && !inTest[t.id]) return skipped.push({ topicId: t.id, name: t.name, why: 'not on tomorrow\'s test' });
      if (doneTopics[t.id]) return skipped.push({ topicId: t.id, name: t.name, why: 'done today' });
      if (t.snoozeUntil && t.snoozeUntil > now) return skipped.push({ topicId: t.id, name: t.name, why: 'snoozed' });
      if ((t.sessions7 || 0) >= CFG.MAX_PER_WEEK && !(t.examDays != null && t.examDays <= CFG.EXAM_NEAR)) return skipped.push({ topicId: t.id, name: t.name, why: 'already ' + t.sessions7 + ' sessions this week' });
      const wait = (CFG.SMALL_BANK.find((b) => (t.bank || 0) < b[0]) || [0, 0])[1];
      if (!whole && t.last != null && wait && (now - t.last) / DAY < wait) return skipped.push({ topicId: t.id, name: t.name, why: 'small bank, waits ' + wait + ' days between sessions' });
      const n = need(t, now);
      if ((t.ready || 0) < CFG.READY) { thin.push({ topicId: t.id, name: t.name, need: n.need, ready: t.ready || 0, wants: CFG.READY }); return; }
      cands.push({ t, need: n.need, P: n.P });
    });
    thin.sort((a, b) => b.need - a.need);
    const lessons = (input.topics || []).filter((t) => t.sched && (t.sched.missN || 0) >= CFG.LESSON_AFTER).map((t) => ({ topicId: t.id, name: t.name, missN: t.sched.missN }));

    // choose slots one at a time, giving each subject a fair share and a floor
    const picks = [], bySub = {}; done.forEach((s) => { bySub[s.subjectId] = (bySub[s.subjectId] || 0) + 1; });
    let probes = done.filter((s) => s.probe).length;
    // topics revised before today come first, then the ones revised today, and one not revised yet only when those run out
    const tiers = [0, 1, 2].map((k) => cands.filter((c) => (c.t.tier || 0) === k)).filter((l) => l.length);
    let pool = tiers.shift() || [];
    // a probe (a topic with no grade) gets a reserved slot, otherwise graded topics always outrank the unmeasured ones
    // and most of the syllabus is never tested. Exam topics first, then the best need, then spec order.
    // Slots are counted from the start of the day (sessions already done plus this plan's), so re-planning after each
    // session keeps the probe in its place instead of sliding it down the list forever.
    const isProbeSlot = (slot) => !easyMode && probes < PROBES && (done.length + slot) % 2 === 1;
    for (let slot = 0; slot < remaining; slot++) {
      while (!pool.length && tiers.length) pool = tiers.shift();
      if (!pool.length) break;
      let best = null;
      // with nothing graded left to offer, topics with no grade fill the day
      const canMeasure = probes < PROBES || !pool.some((c) => c.t.grade);
      const scored = pool.map((c) => ({ c, adj: c.need * Math.pow(CFG.SAME_SUBJECT, bySub[c.t.subjectId] || 0) * (0.75 + 0.5 * (p.bySub[c.t.subjectId] || 0)) * (F && F.share ? 0.2 + 2 * (F.share[c.t.subjectId] || 0) : 1) }))
        .filter((z) => z.c.t.grade || canMeasure).sort((a, b) => b.adj - a.adj);
      if (easyMode) { // a strong topic, whatever its need
        const rested = pool.filter((c) => c.t.grade && (c.t.last == null || (now - c.t.last) / DAY >= 2));
        best = (rested.length ? rested : pool.filter((c) => c.t.grade)).sort((a, b) => b.t.r - a.t.r)[0] || null;
        if (best) best = { c: best, adj: 0, easy: true };
      } else {
        if (canMeasure && isProbeSlot(slot)) {
          const ps = pool.filter((c) => !c.t.grade).sort((a, b) => ((a.t.examDays == null) - (b.t.examDays == null)) || (F && F.share ? (F.share[b.t.subjectId] || 0) - (F.share[a.t.subjectId] || 0) : 0) || (b.need - a.need) || ((a.t.order || 0) - (b.t.order || 0)));
          if (ps.length) best = { c: ps[0], adj: ps[0].need };
        }
        // the last slot goes to a subject with nothing for too long, if it has anything worth testing
        const lastSlot = !F && slot === remaining - 1 && picks.length > 0;
        if (!best && lastSlot) {
          const lonely = scored.filter((z) => !bySub[z.c.t.subjectId] && z.adj >= 0.1 && (!(input.subjectLast || {})[z.c.t.subjectId] || (now - input.subjectLast[z.c.t.subjectId]) / DAY >= CFG.SUBJECT_FLOOR_DAYS));
          if (lonely.length) best = lonely[0];
        }
        if (!best) best = scored[0];
      }
      if (!best || (!best.easy && best.adj < 0.04)) { if (!tiers.length) break; pool = tiers.shift(); slot--; continue; }
      const t = best.c.t; pool.splice(pool.indexOf(best.c), 1);
      bySub[t.subjectId] = (bySub[t.subjectId] || 0) + 1;
      if (!t.grade) probes++;
      picks.push({ c: best.c, easy: !!best.easy });
    }

    const out = picks.map((p) => {
      const t = p.c.t;
      return { topicId: t.id, subjectId: t.subjectId, name: t.name, size: 'quick', minutes: CFG.MINUTES, need: Math.round(p.c.need * 100) / 100,
        probe: !t.grade, afterCards: afterCards || undefined, why: p.easy ? 'A strong topic, to end on something you can do.' : reasonFor(t, p.c.P, now) };
    });
    // interleave: never three in a row on one subject
    for (let i = 2; i < out.length; i++) {
      if (out[i].subjectId === out[i - 1].subjectId && out[i].subjectId === out[i - 2].subjectId) {
        const j = out.findIndex((z, k) => k > i && z.subjectId !== out[i].subjectId);
        if (j > -1) { const z = out.splice(j, 1)[0]; out.splice(i, 0, z); }
      }
    }
    if (!out.length) notes.push(done.length ? 'That is all the app can usefully recommend today.' : 'Nothing worth testing today: everything is either done, resting, or has too few questions.');
    return { date: today, kind, cap, done: done.length, sessions: out, skipped, notes, wantedButThin: thin.slice(0, 8), lessons };
  }

  const API = { CFG, plan, pace, afterSession, judge, need, reasonFor, dayKind };
  if (typeof module !== 'undefined' && module.exports) module.exports = API;
  else (root.A = root.A || {}).qplan = API;
})(typeof window !== 'undefined' ? window : this);
