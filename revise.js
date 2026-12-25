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
    AGAIN_DAYS: 14, AGAIN_READY: 0.5           // a revised topic comes back after this long, if your questions on it say it has gone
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
  const API = { CFG, pick, order, part, daysFor, load, gap };
  if (typeof module !== 'undefined' && module.exports) { module.exports = API; return; }

  const A = root.A, R = (A.revise = API), F = A.fc, PC = A.playCards;
  // Component 2 marks per paper, from the plan agreed with ChatGPT (22 Dec 2026). Files are with operating systems, assembly with architecture
  const CS = { 'Databases and SQL': 23, 'Operating systems': 19, 'Computer architecture': 17, 'Data representation': 14, Networks: 10, 'Cyber security': 10, 'Hash tables': 4 };
  const CARD = 2.5; // minutes to learn one new Comp Sci card, with its repeats
  R.today = () => A.dayKey(F.dayStart()); // from 4am, like the cards
  const S = () => { const r = (A.state.revise = A.state.revise || {}); ['worked', 'off', 'ticked'].forEach((k) => { r[k] = r[k] || {}; }); r.picks = r.picks || []; return r; };

  /* ---------- the app's data, in the planner's shape ---------- */
  const exams = (sid, today) => (A.state.exams || []).filter((e) => e.subjectId === sid && e.date && e.date >= today && !e.result).map((e) => {
    const ids = (e.topicIds || []).length ? e.topicIds : e.test ? [] : A.subject(sid).topics.map((t) => t.id); // a final covers the whole subject
    return { id: e.id, name: e.name, date: e.date, ids, big: !e.test || (e.marks || 0) >= 80 };
  });
  const fresh = (id) => { const wait = PC.waiting(); return F.topicCards(id).filter((c) => c.queue === 'new' && !wait(c)); };
  R.learntByCards = (sid) => sid === 'cs';
  const input = (sid, today) => {
    const s = A.subject(sid), r = S(), ex = exams(sid, today), rows = A.v4.topicsOf(sid);
    const topics = rows.map((t) => {
      const e = ex.find((x) => x.ids.includes(t.id) && x.date > today); if (!e) return null;
      const ready = A.readiness(t.id, (A.state.exams.find((x) => x.id === e.id) || {}).target || s.target || 'A'), on = PC.topicOn(sid, t.id), n = F.topicCards(t.id).length;
      const again = on && (A.state.ratings[t.id] || {}).n > 0 && ready < CFG.AGAIN_READY && gap(A.dayKey(PC.revisedAt(t.id)), today) >= CFG.AGAIN_DAYS;
      if (on && !again) return null;
      const w = sid === 'cs' ? CS[t.n] || 3 : t.w, all = sid === 'maths' ? 15 + 8 * w + 2 * n : sid === 'econ' ? 40 + 3 * n : 15 + CARD * n;
      let left = all * (1 - 0.6 * ready) * (again ? 0.5 : 1) - (again ? 0 : r.worked[t.id] || 0);
      if (R.learntByCards(sid) && n) left = Math.min(left, 15 + CARD * fresh(t.id).length);
      return { id: t.id, left: Math.max(15, left), value: w * (1 - Math.min(1, t.at / 5)), first: !again && !!r.worked[t.id] || (r.over || []).includes(t.id), again, ready, e, say: t.say };
    }).filter(Boolean);
    return { sid, today, exams: ex, topics };
  };
  const open = (x, r) => Object.assign({}, x, { topics: x.topics.filter((t) => r.off[t.id] !== x.today && !r.picks.some((p) => p.id === t.id)) });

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
    A.save(); return r;
  };
  const why = (t) => {
    const g = A.topicGrade(t.id), w = A.v4.worth(t.say), s = [t.again ? 'Slipped since you revised it' : g ? 'Grade ' + g.g : 'No grade yet', w >= 1 ? `about ${A.plural(Math.round(w), 'mark')} a paper` : ''].filter(Boolean).join(', ');
    return s + '.';
  };
  const stamp = (p, x) => { const t = x.topics.find((z) => z.id === p.id); return Object.assign(p, { sid: x.sid, why: why(t), exam: t.e.id, rest: p.all ? 0 : round5(t.left - p.m) }, t.again ? { again: 1 } : {}); };

  // a Comp Sci topic with every card met is revised
  const settle = (r) => {
    let hit = false;
    r.picks.forEach((p) => { if (!R.learntByCards(p.sid) || R.done(p) || (A.state.cardTopics || {})[p.id]) return; const l = F.topicCards(p.id); if (l.length && !fresh(p.id).length && !l.some((c) => c.queue === 'learn')) { PC.setTopic(p.id, true); r.ticked[p.id] = 'on'; hit = true; } });
    if (hit) A.save();
  };
  R.list = () => { const r = make(); settle(r); return r.picks; };
  R.next = (sid) => { const p = R.list().find((x) => (!sid || x.sid === sid) && !R.done(x)); return p ? p.id : ''; };
  // what comes after today, in order
  R.after = (sid, n) => order(open(input(sid, R.today()), S())).list.slice(0, n);
  R.left = (sid) => { const x = input(sid, R.today()), e = x.exams.find((z) => z.date > x.today && x.topics.some((t) => z.ids.includes(t.id))); return e ? { e, n: x.topics.filter((t) => e.ids.includes(t.id)).length } : null; };
  // tests close by that do not say what is on them, so the plan cannot aim at them
  R.blank = (sid) => (A.state.exams || []).find((e) => e.subjectId === sid && e.test && !e.result && !(e.topicIds || []).length && e.date > R.today() && gap(R.today(), e.date) <= 35);

  /* ---------- what you can do with a topic on the list ---------- */
  const find = (id) => R.list().find((p) => p.id === id);
  R.finish = (id) => { const p = find(id), r = S(); if (!p) return; if (r.ticked[id] === 'part') r.worked[id] -= p.m; PC.setTopic(id, true); r.ticked[id] = 'on'; delete r.worked[id]; };
  R.tick = (id) => {
    const p = find(id), r = S(); if (!p) return '';
    if (R.done(p)) {
      if (r.ticked[id] === 'part') r.worked[id] = Math.max(0, r.worked[id] - p.m); else if (!p.again) PC.setTopic(id, false);
      delete r.ticked[id]; return 'open';
    }
    if (p.all) { R.finish(id); return 'on'; }
    r.worked[id] = (r.worked[id] || 0) + p.m; r.ticked[id] = 'part'; return 'part';
  };
  R.more = (sid) => { const r = make(), x = open(input(sid, R.today()), r), t = order(x).list[0]; if (t) r.picks.push(stamp(part(t, 60), x)); return !!t; };
  R.notToday = (id) => { const p = find(id), r = S(); if (!p) return; const i = r.picks.indexOf(p), x = (r.off[id] = R.today(), open(input(p.sid, R.today()), r)), t = order(x).list[0]; r.picks.splice(i, 1, ...(t ? [stamp(part(t, p.m), x)] : [])); };
  // today's cards of a topic you learn from cards: the ones due again, then today's share of new ones
  R.cards = (p) => {
    const l = F.topicCards(p.id), end = F.dayAdd(Date.now(), 1), t0 = F.dayStart(), mine = new Set(l.map((c) => c.id));
    const met = (A.state.revlog || []).filter((g) => g.t >= t0 && g.q === 'new' && mine.has(g.c)).length, nw = F.newOrder(fresh(p.id)), n = p.all ? nw.length : Math.max(0, Math.round(p.m / CARD) - met);
    return l.filter((c) => c.queue !== 'new' && c.queue !== 'suspended' && c.due < end).sort((a, b) => a.due - b.due).concat(nw.slice(0, n)).map((c) => c.id);
  };
})(typeof window !== 'undefined' ? window : this);
