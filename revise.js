/* What to revise today: the topics Areté picks for each subject, apart from the cards in Today. Rules: docs/revise.md.
   A.revise.pick(input) is a plain function (checked by tools/checks/revise.cjs). The rest reads the app's data and keeps
   the day's list in state.revise, so it does not change under you while you work. The pages are v4/revise.js. */
(function (root) {
  const DAY = 86400000;
  const CFG = {
    READY_BY: { cs: 28, econ: 14, maths: 10 }, // days before a mock that every topic should be done: Comp Sci is learnt from cards, which need a month of reviews
    READY_BY_OTHER: 10, TEST_READY_BY: 4,      // a school test needs less
    FULL_DAY: 2,                               // a weekend or holiday holds twice what a school day does
    HOLIDAYS: [['2026-12-19', '2027-01-03']],
    LEAST: 30,                                 // minutes: a topic is never cut into pieces smaller than this
    AGAIN_DAYS: 14, AGAIN_READY: 0.5,          // a revised topic comes back after this long, if your questions on it say it has gone
    BIG: [40, 50, 110],                        // minutes: a topic this big comes back once, twice, three times after it is revised
    BACK_AFTER: [4, 9, 14],                    // days from the last time to each of those
    BACK_READY: 0.8                            // no need, if your questions on it already say this
  };
  const at = (k) => { const p = k.split('-').map(Number); return Date.UTC(p[0], p[1] - 1, p[2]); };
  const add = (k, n) => new Date(at(k) + n * DAY).toISOString().slice(0, 10), gap = (a, b) => Math.round((at(b) - at(a)) / DAY);
  const load = (k) => ([0, 6].includes(new Date(at(k)).getUTCDay()) || CFG.HOLIDAYS.some((h) => k >= h[0] && k <= h[1]) ? CFG.FULL_DAY : 1);
  const room = (from, days) => { let n = 0; for (let i = 0; i < days; i++) n += load(add(from, i)); return n; }; // today counts
  const round5 = (m) => Math.max(5, Math.round(m / 5) * 5);

  // how many days there are to get an exam's topics done, counting today
  const daysFor = (e, sid, today) => {
    const d = gap(today, e.date), early = e.big ? CFG.READY_BY[sid] || CFG.READY_BY_OTHER : CFG.TEST_READY_BY;
    return d - early >= 3 ? d - early : Math.max(1, d - Math.min(early, Math.floor(d / 4))); // behind: use the days that are left
  };

  // One subject, one day. input: { sid, today, exams: [{ id, name, date, big, ids }], topics: [{ id, left (minutes), value, first }] }
  // topics holds only what still needs revising. first: started or left over from the last list. Returns every topic in order,
  // and how many minutes today has to hold for all of them to be done in time.
  const order = (x) => {
    const exams = x.exams.filter((e) => e.date > x.today).sort((a, b) => (a.date < b.date ? -1 : 1)), when = {};
    exams.forEach((e, i) => e.ids.forEach((id) => { if (when[id] == null) when[id] = i; }));
    const list = x.topics.filter((t) => when[t.id] != null).map((t) => Object.assign({ e: exams[when[t.id]], i: when[t.id] }, t))
      .sort((a, b) => a.i - b.i || !!b.first - !!a.first || b.value - a.value || (a.id < b.id ? -1 : 1));
    let sum = 0, rate = 0;
    exams.forEach((e, i) => { const w = list.filter((t) => t.i === i).reduce((a, t) => a + t.left, 0); if (!w) return; sum += w; rate = Math.max(rate, sum / room(x.today, daysFor(e, x.sid, x.today))); });
    return { list, quota: rate * load(x.today) };
  };
  // the part of a topic to do today: all of it, unless it is much bigger than the time there is
  const part = (t, mins) => { const m = Math.max(CFG.LEAST, mins), all = t.left <= m * 1.35 || t.left - m < CFG.LEAST * 0.7; return { id: t.id, m: round5(all ? t.left : m), all }; };
  const pick = (x) => {
    if (x.exams.some((e) => e.date === x.today)) return [];
    const { list, quota } = order(x), out = []; let used = 0;
    for (const t of list) {
      const free = quota - used;
      if (out.length && free < 8) break;
      if (out.length && t.left > free * 2 && free < CFG.LEAST) continue; // too big for what is left of today: a small one may fit
      const p = part(t, free); out.push(p); used += p.m;
    }
    return out;
  };
  // Bigger topics come back on later days. size: minutes the whole topic takes. n: times it has come back since it was revised
  const visits = (size) => CFG.BIG.filter((m) => size >= m).length;
  const backMins = (size) => round5(Math.min(40, Math.max(20, size * 0.3)));
  // days it is overdue (0 is today), or -1 when it is not due. t: { size, n, days (since the last time), ready, rated }
  const due = (t) => {
    if (t.n < visits(t.size) && !(t.rated && t.ready >= CFG.BACK_READY)) return Math.max(-1, t.days - CFG.BACK_AFTER[t.n]);
    return t.rated && t.ready < CFG.AGAIN_READY ? Math.max(-1, t.days - CFG.AGAIN_DAYS) : -1;
  };
  // which of the due ones to do today. They come on top of the new topics, so they never push one past its date: one on a
  // school day and two on a full day across the subjects, and one for each subject in free (its mock topics are all revised).
  // list: [{ id, sid, i (0 is the soonest exam), n, late }], has: how many of each subject today already holds
  const backs = (list, today, free, has) => {
    const l = list.slice().sort((a, b) => a.i - b.i || a.n - b.n || b.late - a.late || (a.id < b.id ? -1 : 1)), out = [], took = Object.assign({}, has);
    let room = load(today) - Object.keys(took).filter((s) => !free.includes(s)).reduce((n, s) => n + took[s], 0);
    l.forEach((t) => { if (took[t.sid]) return; if (!free.includes(t.sid)) { if (room < 1) return; room--; } took[t.sid] = 1; out.push(t); });
    return out;
  };
  const API = { CFG, pick, order, part, daysFor, load, gap, visits, backMins, due, backs };
  if (typeof module !== 'undefined' && module.exports) { module.exports = API; return; }

  const A = root.A, R = (A.revise = API), F = A.fc, PC = A.playCards;
  // Component 2 marks per paper, from the plan agreed with ChatGPT (22 Dec 2026). Files are with operating systems, assembly with architecture
  const CS = { 'Databases and SQL': 23, 'Operating systems': 19, 'Computer architecture': 17, 'Data representation': 14, Networks: 10, 'Cyber security': 10, 'Hash tables': 4 };
  const CARD = 2.5; // minutes to learn one new Comp Sci card, with its repeats
  R.today = () => A.dayKey(F.dayStart()); // from 4am, like the cards
  const S = () => { const r = (A.state.revise = A.state.revise || {}); ['worked', 'off', 'ticked', 'back'].forEach((k) => { r[k] = r[k] || {}; }); r.picks = r.picks || []; return r; };

  /* ---------- the app's data, in the planner's shape ---------- */
  const exams = (sid, today) => (A.state.exams || []).filter((e) => e.subjectId === sid && e.date && e.date >= today && !e.result).map((e) => {
    const ids = (e.topicIds || []).length ? e.topicIds : e.test ? [] : A.subject(sid).topics.map((t) => t.id); // a final covers the whole subject
    return { id: e.id, name: e.name, date: e.date, ids, big: !e.test || (e.marks || 0) >= 80 };
  });
  const fresh = (id) => { const wait = PC.waiting(); return F.topicCards(id).filter((c) => c.queue === 'new' && !wait(c)); };
  R.learntByCards = (sid) => sid === 'cs';
  const worth = (sid, t) => (sid === 'cs' ? CS[t.n] || 3 : t.w);
  const sizeOf = (sid, t) => { const n = F.topicCards(t.id).length; return sid === 'maths' ? 15 + 8 * worth(sid, t) + 2 * n : sid === 'econ' ? 40 + 3 * n : 15 + CARD * n; };
  const input = (sid, today) => {
    const s = A.subject(sid), r = S(), ex = exams(sid, today), rows = A.v4.topicsOf(sid);
    const soon = ex.filter((e) => e.date > today).sort((a, b) => (a.date < b.date ? -1 : 1)), back = [];
    const topics = rows.map((t) => {
      const i = soon.findIndex((x) => x.ids.includes(t.id)), e = soon[i]; if (!e) return null;
      const ready = A.readiness(t.id, (A.state.exams.find((x) => x.id === e.id) || {}).target || s.target || 'A'), n = F.topicCards(t.id).length;
      const w = worth(sid, t), all = sizeOf(sid, t);
      if (PC.topicOn(sid, t.id)) {
        const b = { id: t.id, sid, i, e, ready, say: t.say, size: all, n: r.back[t.id] || 0, days: gap(A.dayKey(PC.revisedAt(t.id)), today), rated: (A.state.ratings[t.id] || {}).n > 0 };
        b.late = due(b); if (b.late >= 0) back.push(b); return null;
      }
      let left = all * (1 - 0.6 * ready) - (r.worked[t.id] || 0);
      if (R.learntByCards(sid) && n) left = Math.min(left, 15 + CARD * fresh(t.id).length);
      return { id: t.id, left: Math.max(15, left), value: w * (1 - Math.min(1, t.at / 5)), first: !!r.worked[t.id] || (r.over || []).includes(t.id), ready, e, say: t.say };
    }).filter(Boolean);
    return { sid, today, exams: ex, topics, back, next: soon.find((e) => e.ids.length) };
  };
  const open = (x, r) => Object.assign({}, x, ['topics', 'back'].reduce((o, k) => { o[k] = x[k].filter((t) => r.off[t.id] !== x.today && !r.picks.some((p) => p.id === t.id)); return o; }, {}));

  /* ---------- today's list: made once a day, or when the exams change ---------- */
  const sig = (today) => A.state.subjects.map((s) => exams(s.id, today).map((e) => e.date + ':' + e.ids.length).join()).join('|');
  R.done = (p) => !!S().ticked[p.id] || (!p.again && PC.topicOn(p.sid, p.id));
  const make = () => {
    const today = R.today(), r = S(), g = sig(today);
    if (r.day === today && r.sig === g) return r;
    const kept = r.day === today ? r.picks.filter((p) => r.ticked[p.id]) : []; // a test added at lunchtime does not undo the morning
    if (r.day !== today) { r.over = r.picks.filter((p) => !p.again && !r.ticked[p.id] && r.off[p.id] !== r.day).map((p) => p.id); r.ticked = {}; r.off = {}; }
    r.day = today; r.sig = g; r.picks = kept;
    A.state.subjects.forEach((s) => { const x = open(input(s.id, today), r); if (kept.some((p) => p.sid === s.id) && !x.topics.length) return; pick(x).forEach((p) => r.picks.push(stamp(p, x))); });
    const xs = A.state.subjects.map((s) => input(s.id, today)).filter((x) => !x.exams.some((e) => e.date === today)), has = {};
    r.picks.forEach((p) => { if (p.again) has[p.sid] = (has[p.sid] || 0) + 1; });
    const free = xs.filter((x) => x.next && !x.topics.some((t) => t.e === x.next)).map((x) => x.sid);
    backs(xs.flatMap((x) => open(x, r).back), today, free, has).forEach((t) => r.picks.push(bring(t)));
    A.save(); return r;
  };
  const why = (t) => {
    const g = A.topicGrade(t.id), w = A.v4.worth(t.say), s = [t.size ? (t.n < visits(t.size) ? `Big topic, so it’s back: look ${t.n + 2} of ${visits(t.size) + 1}` : 'Slipped since you revised it') : g ? 'Grade ' + g.g : 'No grade yet', w >= 1 ? `about ${A.plural(Math.round(w), 'mark')} a paper` : ''].filter(Boolean).join(', ');
    return s + '.';
  };
  const stamp = (p, x) => { const t = x.topics.find((z) => z.id === p.id); return Object.assign(p, { sid: x.sid, why: why(t), exam: t.e.id, rest: p.all ? 0 : round5(t.left - p.m) }); };
  // a topic that is back. was: when it was last revised, in case the tick is taken back
  const bring = (t) => ({ id: t.id, m: backMins(t.size), all: true, sid: t.sid, why: why(t), exam: t.e.id, rest: 0, again: 1, was: PC.revisedAt(t.id) });

  // a Comp Sci topic with every card met is revised
  const settle = (r) => {
    let hit = false;
    r.picks.forEach((p) => { if (!R.learntByCards(p.sid) || R.done(p) || (A.state.cardTopics || {})[p.id]) return; const l = F.topicCards(p.id); if (l.length && !fresh(p.id).length && !l.some((c) => c.queue === 'learn')) { PC.setTopic(p.id, true); r.ticked[p.id] = 'on'; hit = true; } });
    if (hit) A.save();
  };
  R.list = () => { const r = make(); settle(r); return r.picks; };
  R.next = (sid) => { const p = R.list().find((x) => (!sid || x.sid === sid) && !R.done(x)); return p ? p.id : ''; };
  // days until a revised topic comes back, or 0 when it does not
  R.backIn = (id) => {
    const sid = (A.topic(id) || {}).subject.id, t = A.v4.topicsOf(sid).find((x) => x.id === id), k = S().back[id] || 0; if (!t) return 0;
    return k < visits(sizeOf(sid, t)) ? CFG.BACK_AFTER[k] : 0;
  };
  // what comes after today, in order
  R.after = (sid, n) => order(open(input(sid, R.today()), S())).list.slice(0, n);
  R.left = (sid) => { const x = input(sid, R.today()), e = x.exams.find((z) => z.date > x.today && x.topics.some((t) => z.ids.includes(t.id))); return e ? { e, n: x.topics.filter((t) => e.ids.includes(t.id)).length } : null; };
  // tests close by that do not say what is on them, so the plan cannot aim at them
  R.blank = (sid) => (A.state.exams || []).find((e) => e.subjectId === sid && e.test && !e.result && !(e.topicIds || []).length && e.date > R.today() && gap(R.today(), e.date) <= 35);

  /* ---------- what you can do with a topic on the list ---------- */
  const find = (id) => R.list().find((p) => p.id === id);
  R.finish = (id) => { const p = find(id), r = S(); if (!p) return; if (r.ticked[id] === 'part') r.worked[id] -= p.m; PC.setTopic(id, true); r.ticked[id] = 'on'; delete r.worked[id]; if (p.again) r.back[id] = (r.back[id] || 0) + 1; else delete r.back[id]; };
  R.tick = (id) => {
    const p = find(id), r = S(); if (!p) return '';
    if (R.done(p)) {
      if (r.ticked[id] === 'part') r.worked[id] = Math.max(0, r.worked[id] - p.m); else if (p.again) { r.back[id] = Math.max(0, (r.back[id] || 0) - 1); if (p.was) A.state.cardTopics[id].t = p.was; } else PC.setTopic(id, false);
      delete r.ticked[id]; return 'open';
    }
    if (p.all) { R.finish(id); return 'on'; }
    r.worked[id] = (r.worked[id] || 0) + p.m; r.ticked[id] = 'part'; return 'part';
  };
  R.more = (sid) => { const r = make(), x = open(input(sid, R.today()), r), t = order(x).list[0], b = x.back[0]; if (t) r.picks.push(stamp(part(t, 60), x)); else if (b) r.picks.push(bring(b)); return !!(t || b); };
  R.notToday = (id) => { const p = find(id), r = S(); if (!p) return; const i = r.picks.indexOf(p), x = (r.off[id] = R.today(), open(input(p.sid, R.today()), r)), t = order(x).list[0], b = p.again && backs(x.back, x.today, [p.sid], {})[0]; r.picks.splice(i, 1, ...(b ? [bring(b)] : t && !p.again ? [stamp(part(t, p.m), x)] : [])); };
  // today's cards of a topic you learn from cards: the ones due again, then today's share of new ones
  R.cards = (p) => {
    const l = F.topicCards(p.id), end = F.dayAdd(Date.now(), 1), t0 = F.dayStart(), mine = new Set(l.map((c) => c.id));
    const met = (A.state.revlog || []).filter((g) => g.t >= t0 && g.q === 'new' && mine.has(g.c)).length, nw = F.newOrder(fresh(p.id)), n = p.all ? nw.length : Math.max(0, Math.round(p.m / CARD) - met);
    return l.filter((c) => c.queue !== 'new' && c.queue !== 'suspended' && c.due < end).sort((a, b) => a.due - b.due).concat(nw.slice(0, n)).map((c) => c.id);
  };
})(typeof window !== 'undefined' ? window : this);
