/* What to revise today: the topics Areté picks for each subject, apart from the cards in Today. Rules: docs/revise.md.
   A.revise.pick(input) is a plain function (checked by tools/checks/revise.cjs). The rest reads the app's data and keeps
   the day's list in state.revise, so it does not change under you while you work. The pages are v4/revise.js. */
(function (root) {
  const DAY = 86400000;
  const CFG = {
    READY_BY: { cs: 28, econ: 14, maths: 10 }, // days before a mock that every topic should be done: Comp Sci is learnt from cards, which need a month of reviews
    READY_BY_OTHER: 10, TEST_READY_BY: 4,      // a school test needs less
    FULL_DAY: 2,                               // a weekend or holiday holds twice what a school day does
    // Newham's 2026 to 2027 dates (half term, Easter, May Day), then exam season, when there are no lessons. One that is wrong
    // is put right by hand with "Day off today" on the Revise page (state.revise.days)
    HOLIDAYS: [['2026-12-19', '2027-01-03'], ['2027-02-13', '2027-02-21'], ['2027-03-26', '2027-04-11'], ['2027-05-03', '2027-05-03'], ['2027-05-08', '2027-06-16']],
    LAST: 7,                                   // days: this close to an exam, only its own topics come back
    FREE: 40,                                  // minutes a subject gets on a school day once everything on its next exam is revised. A full day is twice that
    LEAST: 30,                                 // minutes: a topic is never cut into pieces smaller than this
    AGAIN_DAYS: 14, AGAIN_READY: 0.5, WEAK_DAYS: 7, // after its looks, a topic short of BACK_READY still comes back this often, and one under AGAIN_READY sooner
    BIG: [40, 50, 110],                        // minutes: a topic this big comes back once, twice, three times after it is revised
    BACK_AFTER: [4, 9, 14],                    // days from the last time to each of those
    BACK_READY: 0.8,                           // no need, if your questions on it already say this
    CATCH: 7,                                  // school days' worth of days to get back on plan after falling behind
    DAY: [120, 180],                           // the most minutes on a school day: normally, and when that would not fit before the exams. A full day is twice that. Leaves room for cards and Qualifying
    WEAK: 0.25,                                // the day before a test is all that test's when this much of it (by worth) is under BACK_READY
    LONGER: 1.5,                               // a test with few topics gets up to this much longer on each, the day before
    NEXT: 3,                                   // days: an exam this close may share the day before another one, and its cards do not wait
    PUT_OFF: 21,                               // days: the longest Claude can put a topic off when asked
    REST_DAYS: 3,                              // the shortest wait before a revised topic is repeated because it is one of the weakest
    SOON: 60                                   // days: an exam this close has a plan you can fall behind on, and nothing that is not on one this close is listed
  };
  const at = (k) => { const p = k.split('-').map(Number); return Date.UTC(p[0], p[1] - 1, p[2]); };
  const add = (k, n) => new Date(at(k) + n * DAY).toISOString().slice(0, 10), gap = (a, b) => Math.round((at(b) - at(a)) / DAY);
  const mine = (k) => { const A = root.A, d = A && A.state && A.state.revise && A.state.revise.days; return d && d[k]; }; // a day set by hand: 1 school day, 2 day off
  const load = (k) => mine(k) || ([0, 6].includes(new Date(at(k)).getUTCDay()) || CFG.HOLIDAYS.some((h) => k >= h[0] && k <= h[1]) ? CFG.FULL_DAY : 1);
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
      .sort((a, b) => a.i - b.i || !!b.first - !!a.first || (a.band || 0) - (b.band || 0) || b.value - a.value || (a.id < b.id ? -1 : 1));
    let sum = 0, rate = 0;
    exams.forEach((e, i) => { const w = list.filter((t) => t.i === i).reduce((a, t) => a + t.left, 0); if (!w) return; sum += w; rate = Math.max(rate, sum / room(x.today, daysFor(e, x.sid, x.today))); });
    return { list, quota: rate * load(x.today) };
  };
  // the part of a topic to do today: all of it, unless it is much bigger than the time there is
  const part = (t, mins) => { const m = Math.max(CFG.LEAST, mins), all = t.left <= m * 1.35 || t.left - m < CFG.LEAST * 0.7; return { id: t.id, m: round5(all ? t.left : m), all }; };
  // x.quota: the minutes to fill, when share has worked them out
  const pick = (x) => {
    if (x.exams.some((e) => e.date === x.today)) return [];
    const o = order(x), list = o.list, quota = x.quota == null ? o.quota : x.quota, out = []; let used = 0;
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
    if (t.rated && t.ready >= CFG.BACK_READY) return -1;
    if (t.n < visits(t.size)) return Math.max(-1, t.days - CFG.BACK_AFTER[t.n]);
    return t.rated ? Math.max(-1, t.days - (t.ready < CFG.AGAIN_READY ? CFG.WEAK_DAYS : CFG.AGAIN_DAYS)) : -1;
  };

  /* Behind: more left than an even plan would have by this morning. plan: { from, days, left } is kept from the first day an
     exam is planned for, so missed days are not forgotten by spreading them out again. Up to a school day's work is not behind. */
  const rateOf = (plan) => plan.left / Math.max(1, room(plan.from, plan.days));
  const behindBy = (plan, left, today) => {
    const gone = Math.min(plan.days, Math.max(0, gap(plan.from, today))), m = left - plan.left * (1 - room(plan.from, gone) / Math.max(1, room(plan.from, plan.days)));
    return m > Math.max(30, rateOf(plan)) ? Math.round(m) : 0;
  };
  // what each subject should do today. subs: [{ sid, quota (from order), rate and behind (minutes), must: [minutes left, days to the exam] }]
  // Behind means the plan's own pace and a share of what was missed. Then all of it is fitted into a day that can be finished.
  const share = (subs, today) => {
    const l = load(today), want = subs.map((s) => (s.behind ? Math.max(s.quota, s.rate * l + s.behind * l / CFG.CATCH) : s.quota)), sum = want.reduce((a, b) => a + b, 0);
    const must = subs.map((s) => (s.must ? s.must[0] / Math.max(1, room(today, s.must[1])) : 0)), need = must.reduce((a, b) => a + b, 0);
    const most = Math.min(CFG.DAY[1], Math.max(CFG.DAY[0], need + 25)), cap = (most - 25) * l; // 25 is kept for a topic that is back
    // too much for one day: what each exam cannot do without comes first, so the soonest exam is not squeezed, then the rest by share
    const over = want.map((w, i) => Math.max(0, w - must[i] * l)), extra = over.reduce((a, b) => a + b, 0), spare = cap - need * l;
    const fit = (i) => (spare <= 0 ? must[i] * l * cap / (need * l) : must[i] * l + (extra ? over[i] * Math.min(1, spare / extra) : 0));
    return { quota: want.map((w, i) => (sum > cap ? fit(i) : w)), fits: need + 25 <= CFG.DAY[1] };
  };
  // which of the due ones to do today. They come on top of the new topics, so they never push one past its date: one on a
  // school day and two on a full day across the subjects (one more when some have waited 5 days), and one for each subject in free (its mock topics are all revised).
  // list: [{ id, sid, i (0 is the soonest exam), n, late }], has: how many of each subject today already holds
  const backs = (list, today, free, has) => {
    const l = list.slice().sort((a, b) => a.i - b.i || a.n - b.n || b.late - a.late || (a.id < b.id ? -1 : 1)), out = [], took = Object.assign({}, has);
    let spare = load(today) + (l.some((t) => t.late >= 5) ? 1 : 0) - Object.keys(took).filter((s) => !free.includes(s)).reduce((n, s) => n + took[s], 0);
    l.forEach((t) => { if (took[t.sid]) return; if (!free.includes(t.sid)) { if (spare < 1) return; spare--; } took[t.sid] = 1; out.push(t); });
    return out;
  };
  // which revised topic to go over again: how far it is from an A*, times how long it has been left, times what it is worth. Weak
  // ones come round every week or two and strong ones about monthly, so none is forgotten and no few of them take every day
  const pull = (t) => Math.max(0.25, 1 - t.ready) * Math.sqrt(t.days) * Math.sqrt(Math.max(0.5, t.value || 1));
  const weakest = (list) => list.filter((t) => t.days >= CFG.REST_DAYS).sort((a, b) => pull(b) - pull(a) || b.size - a.size || (a.id < b.id ? -1 : 1));
  /* A close exam with weak topics takes over the day. subs: [{ sid, d (days to its next exam), usual (minutes it would get anyway),
     items: [{ m (minutes to put it right), ready, value, days (since the last time), fresh (never revised) }] }], one for each subject
     that is not sitting an exam today. The day before, everything goes to that exam, unless it has so few topics that they cannot fill it. Before that, its work is spread over the days it has
     left and it takes that much, and never less than its weak part of a share that grows each day (20% to 70%), up to 90% two days before down to 40% a week before. Exams a day apart (the February mocks)
     share the days, and none counts on the day before another one. Returns null when the usual day already holds enough, or
     { mins: { sid: minutes }, total, whole: [the subjects the day is all for], close: [subjects with an exam this week] } */
  const focus = (subs, today, half) => {
    const l = load(today), weak = (s) => { let n = 0, all = 0; s.items.forEach((t) => { const v = Math.max(0.5, t.value || 1); all += v; if (t.fresh || t.ready < CFG.BACK_READY) n += v; }); return all ? n / all : 0; };
    const close = subs.filter((s) => s.d >= 1 && s.d <= CFG.LAST && s.items.length).map((s) => Object.assign({ weak: weak(s) }, s)); if (!close.length) return null;
    const work = (s, eve) => s.items.reduce((n, t) => n + (t.fresh ? t.m : t.ready < CFG.BACK_READY ? t.m * (eve ? 1 : Math.min(1, 0.5 + t.days / 6)) : 0), 0);
    const base = CFG.DAY[0] * (half ? 1 : l), most = half ? base : CFG.DAY[1] * l, fit = (n) => Math.min(most, Math.max(base, n)), mins = {};
    // what is left goes to the other subjects in turn, in pieces big enough to be worth sitting down for
    const hand = (others, left) => { const n = others.length, turn = gap('2026-01-01', today); others.map((_, i) => others[(i + turn) % n]).forEach((s) => { const m = Math.min(s.usual, left); if (m >= 20) { mins[s.sid] = m; left -= m; } }); };
    const eves = close.filter((s) => s.d === 1 && s.weak >= CFG.WEAK);
    const want = (s) => { let r = 0; for (let i = 0; i < s.d; i++) if (!close.some((o) => o !== s && o.d < s.d && o.d === i + 1 && o.weak >= CFG.WEAK)) r += load(add(today, i)); return Math.max(work(s) * l / Math.max(l, r), Math.min(can(s), s.weak * (0.9 - 0.1 * s.d) * base)); };
    const can = (s) => s.items.reduce((a, t) => a + t.m * CFG.LONGER, 0); // the most its topics can fill
    if (eves.length) {
      const need = eves.map((s) => Math.max(1, work(s, true))), sum = need.reduce((a, b) => a + b, 0), total = fit(sum), near = close.filter((s) => !eves.includes(s) && s.d <= CFG.NEXT);
      const got = Math.min(total, near.length ? sum : eves.reduce((n, s) => n + can(s), 0)), wants = near.map((s) => Math.max(1, want(s))), w = wants.reduce((a, b) => a + b, 0);
      eves.forEach((s, i) => { mins[s.sid] = got * need[i] / sum; }); near.forEach((s, i) => { mins[s.sid] = (total - got) * wants[i] / w; });
      if (!near.length) hand(subs.filter((s) => !eves.includes(s)), total - got);
      return { mins, total, whole: eves.map((s) => s.sid), close: close.map((s) => s.sid) };
    }
    const w = close.map(want); if (!close.some((s, i) => w[i] > s.usual)) return null;
    const get = close.map((s, i) => Math.max(s.usual, w[i])), sum = get.reduce((a, b) => a + b, 0), others = subs.filter((s) => !close.some((c) => c.sid === s.sid)), rest = others.reduce((n, s) => n + s.usual, 0);
    const total = fit(sum + rest), top = others.length ? total * (1 - 0.1 * (Math.min(...close.map((s) => s.d)) - 1)) : total, k = Math.min(1, top / sum);
    close.forEach((s, i) => { mins[s.sid] = Math.max(20, get[i] * k); });
    hand(others, total - sum * k);
    return { mins, total, whole: [], close: close.map((s) => s.sid) };
  };
  const API = { CFG, takeover: focus, weakest, pick, order, part, daysFor, load, gap, visits, backMins, due, backs, behindBy, rateOf, share };
  if (typeof module !== 'undefined' && module.exports) { module.exports = API; return; }

  const A = root.A, R = (A.revise = API), F = A.fc, PC = A.playCards;
  // Component 2 marks per paper, from the plan agreed with ChatGPT (22 Dec 2026). Files are with operating systems, assembly with architecture
  const CS = { 'Databases and SQL': 23, 'Operating systems': 19, 'Computer architecture': 17, 'Data representation': 14, Networks: 10, 'Cyber security': 10, 'Hash tables': 4 };
  const CARD = 2.5; // minutes to learn one new Comp Sci card, with its repeats
  R.today = () => A.dayKey(F.dayStart()); // from 4am, like the cards
  const S = () => { const r = (A.state.revise = A.state.revise || {}); ['worked', 'off', 'ticked', 'back', 'plan', 'days', 'later'].forEach((k) => { r[k] = r[k] || {}; }); r.picks = r.picks || []; return r; };

  /* ---------- the app's data, in the planner's shape ---------- */
  const exams = (sid, today) => (A.state.exams || []).filter((e) => e.subjectId === sid && e.date && e.date >= today && !e.result).map((e) => {
    const ids = (e.topicIds || []).length ? e.topicIds : e.test ? [] : A.subject(sid).topics.map((t) => t.id); // a final covers the whole subject
    return { id: e.id, name: e.name, date: e.date, ids, target: e.target, test: !!e.test, bands: e.bands, big: !e.test || (e.marks || 0) >= 80 };
  });
  const fresh = (id) => { const wait = PC.waiting(); return F.topicCards(id).filter((c) => c.queue === 'new' && !wait(c)); };
  R.learntByCards = (sid) => sid === 'cs';
  const worth = (sid, t) => (sid === 'cs' ? CS[t.n] || 3 : t.w);
  const sizeOf = (sid, t, n = F.topicCards(t.id).length) => sid === 'maths' ? 15 + 8 * worth(sid, t) + 2 * n : sid === 'econ' ? 40 + 3 * n : 15 + CARD * n;
  R.size = (id) => { const sid = A.topic(id).subject.id, t = A.v4.topicsOf(sid).find((x) => x.id === id); return t ? sizeOf(sid, t) : 0; };
  const input = (sid, today) => {
    const s = A.subject(sid), r = S(), ex = exams(sid, today), rows = A.v4.topicsOf(sid);
    const soon = ex.filter((e) => e.date > today).sort((a, b) => (a.date < b.date ? -1 : 1)), back = [], rest = [];
    const close = soon.filter((e) => e.ids.length && gap(today, e.date) <= CFG.SOON); // with a mock or test coming, only what is on one (Leith, 25 Dec 2026)
    const only = close.some((e) => e.test) ? close : soon; // before the real exams every paper counts: Paper 3 is not left until Paper 1 is over
    const topics = rows.map((t) => {
      const i = soon.findIndex((x) => x.ids.includes(t.id)), e = soon[i]; if (!e || !only.includes(e)) return null;
      const ready = A.readiness(t.id, (A.state.exams.find((x) => x.id === e.id) || {}).target || s.target || 'A'), n = F.topicCards(t.id).length;
      const w = worth(sid, t), all = sizeOf(sid, t);
      if (PC.topicOn(sid, t.id)) {
        const b = { id: t.id, sid, i, e, ready, say: t.say, size: all, value: w, n: r.back[t.id] || 0, days: gap(A.dayKey(PC.revisedAt(t.id)), today), rated: (A.state.ratings[t.id] || {}).n > 0 };
        b.late = due(b); (b.late >= 0 ? back : rest).push(b); return null;
      }
      // half revised: the parts that are left. Comp Sci counts its cards instead, below
      const some = A.parts.partly(t.id) && !(R.learntByCards(sid) && n);
      // the minutes left if the whole topic takes size
      const leftAt = (size) => {
        const l = size * (1 - 0.6 * ready) * (some ? A.parts.left(t.id) : 1) - (some ? 0 : r.worked[t.id] || 0);
        return Math.max(15, R.learntByCards(sid) && n ? Math.min(l, 15 + (size - 15) * fresh(t.id).length / n) : l);
      };
      return { id: t.id, left: leftAt(all), leftAt, size: all, band: (e.bands || {})[t.id] || 0, value: w * (1 - Math.min(1, t.at / 5)), worth: w, first: !!r.worked[t.id] || A.parts.partly(t.id) || (r.over || []).includes(t.id), missed: (r.over || []).includes(t.id) && !A.parts.partly(t.id), ready, e, say: t.say };
    }).filter(Boolean);
    return { sid, today, exams: ex, topics, back, rest, next: soon.find((e) => e.ids.length), soon: close };
  };
  const open = (x, r) => Object.assign({}, x, ['topics', 'back', 'rest'].reduce((o, k) => { o[k] = x[k].filter((t) => r.off[t.id] !== x.today && !(r.later[t.id] > x.today) && !r.picks.some((p) => p.id === t.id)); return o; }, {}));

  /* ---------- behind ---------- */
  const leftOn = (x, e) => x.topics.reduce((n, t) => n + (e.ids.includes(t.id) ? t.left : 0), 0);
  /* How big each topic was when the plan was made. Work that arrives later (new cards) is done as well, in the same bigger days
     as missed work, but it is not called being behind. Plans from 25 Dec 2026 or before have no sizes: they were made before the
     Economics definition cards (ec-word-…) came that night, so their sizes are the ones without those. */
  const sizes = (x, e) => x.topics.reduce((o, t) => { if (e.ids.includes(t.id)) o[t.id] = Math.round(t.size); return o; }, {});
  const before = (x, e) => A.v4.topicsOf(x.sid).reduce((o, t) => { if (e.ids.includes(t.id)) o[t.id] = Math.round(sizeOf(x.sid, t, F.topicCards(t.id).filter((c) => !/^ec-word-/.test(c.pid || '')).length)); return o; }, {});
  const leftThen = (x, e, p) => x.topics.reduce((n, t) => n + (e.ids.includes(t.id) ? t.leftAt(p.size[t.id] || t.size) : 0), 0);
  const mark = (ids) => { let h = 7; for (const c of ids.slice().sort().join()) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h.toString(36); }; // changes when any topic does, not only how many there are
  // each exam's plan starts the day it is first planned for, and again if its date or topics change
  const plans = (x) => {
    const P = S().plan; let made = false;
    x.soon.forEach((e) => { const k = e.date + ':' + e.ids.length, h = k + ':' + mark(e.ids); if (P[e.id] && P[e.id].k === k) P[e.id].k = h; /* saved before 26 Dec 2026 */ if (!P[e.id] || P[e.id].k !== h) { P[e.id] = { k: h, from: x.today, days: daysFor(e, x.sid, x.today), left: Math.round(leftOn(x, e)), size: sizes(x, e) }; made = true; } });
    return made;
  };
  // m: all the minutes over the plan, which is what the days are made bigger for. missed: the part from missed days. added: the part from new cards
  const over = (x, e) => {
    const p = S().plan[e.id]; if (!p) return { m: 0 };
    if (!p.size) p.size = p.from <= '2026-12-25' ? before(x, e) : sizes(x, e);
    const now = leftOn(x, e), held = Object.keys(p.put || {}).reduce((a, k) => a + (k < x.today ? p.put[k] : 0), 0), then = leftThen(x, e, p) - held, // held: put off for a test in another subject, so not missed
      m = behindBy(p, now, x.today), missed = Math.min(m, behindBy(p, then, x.today));
    return { m, missed, added: Math.max(0, Math.min(m - missed, Math.round(now - then))), e, rate: rateOf(p) };
  };
  const worst = (x) => x.soon.reduce((w, e) => { const o = over(x, e); return o.m > w.m ? o : w; }, { m: 0, missed: 0, added: 0, e: null, rate: 0 });
  // subjects with more to do than their plan: [{ sid, m (minutes), missed, added, days (school days' worth missed), e (the exam) }]. Ticking today's list brings it down
  R.behind = () => { R.list(); const t = R.today(); return A.state.subjects.map((s) => { const w = worst(input(s.id, t)); return { sid: s.id, m: w.m, missed: w.missed, added: w.added, days: Math.round(w.missed / Math.max(1, w.rate)), e: w.e }; }).filter((b) => b.m); };
  const shares = (xs, today) => {
    const ws = xs.map(worst), quota = xs.map((x) => order(x).quota);
    return share(xs.map((x, i) => { const e = x.soon[x.soon.length - 1]; return { sid: x.sid, quota: quota[i], rate: ws[i].rate, behind: ws[i].m, must: e && [leftOn(x, e), gap(today, e.date)] }; }), today);
  };
  // false when what is left cannot all be done before the exams, even on long days
  R.fits = () => { const t = R.today(); return shares(A.state.subjects.map((s) => input(s.id, t)), t).fits; };

  /* ---------- today's list: made once a day, or when the exams change ---------- */
  const sig = (today) => A.state.subjects.map((s) => exams(s.id, today).map((e) => e.date + ':' + mark(e.ids) + (e.target || '')).join()).join('|');
  R.done = (p) => !!S().ticked[p.id] || (!p.again && PC.topicOn(p.sid, p.id));
  const make = () => {
    const today = R.today(), r = S(), g = sig(today);
    if (r.day === today && r.sig === g) return r;
    const kept = r.day === today ? r.picks.filter((p) => r.ticked[p.id]) : []; // a test added at lunchtime does not undo the morning
    if (r.day !== today) {
      // what was not done comes first until it is: left unticked, put off with Not today, or still waiting from days before.
      // One you added yourself was never due, so it is not missed. A list from before skip was kept (26 Dec 2026) has no mark on those: they are the ones after a cut topic
      const added = (p, i) => p.added || (!r.skip && r.picks.slice(0, i).some((q) => q.sid === p.sid && !q.again && q.rest));
      const undone = r.picks.filter((p, i) => !p.again && !added(p, i)).map((p) => p.id);
      r.over = [...new Set((r.over || []).concat(undone, Object.keys(r.skip || {})))].filter((id) => !r.ticked[id] && A.topic(id) && !PC.topicOn(A.topic(id).subject.id, id));
      r.ticked = {}; r.off = {}; r.skip = {};
      Object.keys(r.later).forEach((id) => { if (!(r.later[id] > today)) delete r.later[id]; }); // its day has come
    }
    r.day = today; r.sig = g; r.picks = kept;
    const all = A.state.subjects.map((s) => input(s.id, today)); all.forEach(plans);
    const sh = shares(all, today), ask = (half) => focus(all.filter((x) => !x.exams.some((e) => e.date === today)).map((x) => {
      const e = x.next, on = e ? e.ids : [];
      return { sid: x.sid, d: e ? gap(today, e.date) : 99, usual: Math.max(sh.quota[all.indexOf(x)], x.next ? CFG.FREE * load(today) : 0),
        items: x.topics.filter((t) => on.includes(t.id)).map((t) => ({ m: t.left, ready: t.ready, value: t.worth, days: 99, fresh: 1 })).concat(x.back.concat(x.rest).filter((t) => on.includes(t.id)).map((t) => ({ m: again(t), ready: t.ready, value: t.value, days: t.days }))) };
    }), today, half);
    let f = ask(false); const only = onlyOf(f), whole = A.unseen && A.unseen.today && A.unseen.today(today, only); if (f && whole) f = ask(true) || f;
    r.focus = null;
    if (f) { fill(all, f, r); r.focus.only = only; putOff(all, r, today); A.save(); return r; }
    all.forEach((full, i) => {
      const x = open(full, r); if (kept.some((p) => p.sid === x.sid) && !x.topics.length) return;
      x.quota = sh.quota[i]; pick(x).forEach((p) => r.picks.push(stamp(p, x)));
    });
    putOff(all, r, today, (i) => sh.quota[i] < order(all[i]).quota - 5); // a day too full for its even share
    const xs = all.filter((x) => !x.exams.some((e) => e.date === today)), has = {};
    r.picks.forEach((p) => { if (p.again) has[p.sid] = (has[p.sid] || 0) + 1; });
    const free = xs.filter((x) => x.next && !x.topics.some((t) => t.e === x.next)).map((x) => x.sid);
    const on = (x) => (t) => !x.next || gap(today, x.next.date) > CFG.LAST || x.next.ids.includes(t.id); // the last week is for what is on that exam
    backs(xs.flatMap((x) => open(x, r).back.filter(on(x))), today, free, has).forEach((t) => r.picks.push(bring(t)));
    // everything on its next exam is revised: the subject still gets its time every day, on what is due and then on what most
    // needs it. A whole unseen paper today takes the place of the second half. The nearer a subject's exam, the bigger its part of
    // the day, and in the last week only what is on that exam comes back
    const near = {}, far = {}, out = xs.filter((x) => x.next && (free.includes(x.sid) || !x.topics.length));
    out.forEach((x) => { near[x.sid] = 1 / (3 + gap(today, x.next.date)); });
    // far: the work between a subject and an A*, so the subject furthest away gets more
    out.forEach((x) => { far[x.sid] = 1 + x.back.concat(x.rest).reduce((n, t) => n + t.size * (1 - t.ready), 0); });
    const sum = out.reduce((n, x) => n + near[x.sid], 0), work = out.reduce((n, x) => n + far[x.sid], 0), full = CFG.FREE * (whole ? 1 : load(today)) * out.length;
    out.forEach((x) => {
      const o = open(x, r), l = o.back.filter(on(x)).concat(weakest(o.rest.filter(on(x))));
      // half of the time is shared by how far each subject is from an A* and half by how near its exam is
      const mins = full * (0.5 * far[x.sid] / work + 0.5 * near[x.sid] / sum); let m = r.picks.reduce((n, p) => n + (p.sid === x.sid ? p.m : 0), 0);
      while (l.length && m < mins - 10) { const t = l.shift(), p = bring(t, t.late < 0); r.picks.push(p); m += p.m; }
    });
    A.save(); return r;
  };
  /* ---------- a day taken over by a close exam (focus above) ---------- */
  const again = (t) => round5(Math.min(60, Math.max(20, t.size * (1 - t.ready))));
  const fill = (all, f, r) => {
    const eve = (sid) => f.whole.includes(sid), e = (sid) => (all.find((x) => x.sid === sid).next || {}).id;
    r.focus = { day: r.day, whole: f.whole, close: f.close, exam: e(f.whole[0] || f.close[0]), ids: f.whole.flatMap((s) => all.find((x) => x.sid === s).next.ids), share: {} };
    Object.keys(f.mins).forEach((s) => { r.focus.share[s] = Math.round(100 * f.mins[s] / f.total) / 100; });
    Object.keys(f.mins).sort((a, b) => f.mins[b] - f.mins[a]).forEach((sid) => {
      const x = open(all.find((z) => z.sid === sid), r), M = f.mins[sid], mine = f.close.includes(sid), on = (t) => !mine || x.next.ids.includes(t.id), had = () => r.picks.reduce((n, p) => n + (p.sid === sid ? p.m : 0), 0);
      if (M - had() < 10) return;
      x.topics = x.topics.filter(on); x.quota = M - had(); const put = []; pick(x).forEach((p) => { r.picks.push(stamp(p, x)); if (p.all) put.push(p); });
      // then the revised ones: on a close exam the weakest, each long enough to put right, and again the next day if need be
      const l = mine ? x.back.concat(x.rest).filter((t) => on(t) && t.days >= 1).sort((a, b) => (b.ready < CFG.BACK_READY) - (a.ready < CFG.BACK_READY) || pull(b) - pull(a) || (a.id < b.id ? -1 : 1)) : x.back.concat(weakest(x.rest));
      // the evening before, every weak topic gets a turn, so each is shorter when there are many
      const weak = mine ? l.filter((t) => t.ready < CFG.BACK_READY).reduce((n, t) => n + again(t), 0) : 0, k0 = eve(sid) && weak ? Math.min(1, (M - had()) / weak) * 0.97 : 1;
      while (l.length && had() < M - (k0 < 1 ? 5 : 10)) { const t = l.shift(), p = bring(t, t.late < 0); if (mine && t.ready < CFG.BACK_READY) p.m = k0 < 1 ? Math.max(20, round5(again(t) * k0)) : Math.max(p.m, Math.min(again(t), round5(Math.max(20, M - had())))); r.picks.push(p); put.push(p); }
      // a short test still fills the evening: longer on each topic
      if (eve(sid) && put.length && had() < M - 10) { const k = Math.min(CFG.LONGER, (put.reduce((n, p) => n + p.m, 0) + M - had()) / put.reduce((n, p) => n + p.m, 0)); put.forEach((p) => { p.m = round5(p.m * k); }); }
    });
  };
  // the work other exams would have had today is written down, so it is caught up afterwards without being called missed days
  const putOff = (all, r, today, full) => all.forEach((x, i) => x.soon.forEach((e) => {
    const p = r.plan[e.id]; if (!p) return; const given = r.picks.reduce((n, z) => n + (z.sid === x.sid && !z.again && e.ids.includes(z.id) ? z.m : 0), 0), m = (full && !full(i)) || !x.topics.some((t) => e.ids.includes(t.id)) ? 0 : Math.round(rateOf(p) * load(today) - given);
    if (m > 0) (p.put = p.put || {})[today] = m; else if (p.put) delete p.put[today];
  }));
  // today's takeover, or null: { whole: [sid], close: [sid], share: { sid: 0 to 1 }, exam, ids (on the exams tomorrow) }
  R.focus = () => { const r = make(); return r.focus || null; };
  // the subjects today's paper may be in, or null for any of them
  const onlyOf = (f) => (!f ? null : f.whole.length ? f.whole : f.close.reduce((n, s) => n + (f.mins[s] || 0), 0) >= 0.6 * f.total ? f.close : null);
  R.only = () => (R.focus() || {}).only || null;
  // the day before a test with weak topics, the cards of other subjects wait until tomorrow, unless they have an exam in the next 3 days too
  R.rests = (sid) => { const f = R.focus(); return !!f && f.whole.length > 0 && f.whole.reduce((n, s) => n + f.share[s], 0) > 0.9 && !f.whole.includes(sid) && !(A.state.exams || []).some((e) => e.subjectId === sid && !e.result && (e.topicIds || []).length && e.date > f.day && gap(f.day, e.date) <= CFG.NEXT); };
  const why = (t) => {
    const g = A.topicGrade(t.id), w = A.v4.worth(t.say), s = [t.late >= 0 ? (t.n < visits(t.size) ? `Big topic, so it’s back: look ${t.n + 2} of ${visits(t.size) + 1}` : 'Not at A* yet, so it’s back') : g && g.g ? 'Grade ' + g.g : g ? 'Working towards ' + (g.next || 'B') : 'Not started', w >= 1 ? `about ${A.plural(Math.round(w), 'mark')} a paper` : ''].filter(Boolean).join(', ');
    return (t.missed ? 'Not done last time, so it comes first. ' : '') + s + '.';
  };
  const stamp = (p, x) => { const t = x.topics.find((z) => z.id === p.id); return Object.assign(p, { sid: x.sid, why: why(t), exam: t.e.id, rest: p.all ? 0 : round5(t.left - p.m) }); };
  const weakWhy = (t) => { const g = A.topicGrade(t.id); return t.days >= 21 ? `Not looked at for ${t.days} days, so go over it again.` : (g ? (g.g ? 'Grade ' + g.g : 'Working towards ' + (g.next || 'B')) + ', one of your weakest' : 'Not started') + ', so go over it again.'; };
  // a topic that is back. extra: here only because it is weak, so it is not one of its looks. was: when it was last revised, in case the tick is taken back
  const bring = (t, extra) => Object.assign(extra ? { extra: 1 } : {}, { id: t.id, m: backMins(t.size), all: true, sid: t.sid, why: extra ? weakWhy(t) : why(t), exam: t.e.id, rest: 0, again: 1, was: PC.revisedAt(t.id) });

  // a Comp Sci topic with every card met is revised
  const settle = (r) => {
    let hit = false;
    r.picks.forEach((p) => { if (!R.learntByCards(p.sid) || R.done(p)) return; const e = (A.state.cardTopics || {})[p.id]; if (e && !e.parts) return; const l = F.topicCards(p.id); if (l.length && !fresh(p.id).length && !l.some((c) => c.queue === 'learn')) { PC.setTopic(p.id, true); r.ticked[p.id] = 'on'; hit = true; } });
    if (hit) A.save();
  };
  // today set by hand as a day off or a school day. The list is made again for it, and what is ticked stays
  R.dayOff = () => load(R.today()) > 1;
  R.setDay = (off) => { const r = S(), k = R.today(); r.days[k] = off ? CFG.FULL_DAY : 1; Object.keys(r.days).forEach((d) => { if (gap(d, k) > 7) delete r.days[d]; }); r.sig = ''; A.save(); };
  R.list = () => { const r = make(); settle(r); return r.picks; };
  R.next = (sid) => { const p = R.list().find((x) => (!sid || x.sid === sid) && !R.done(x)); if (p) return p.id; const t = sid && R.after(sid, 1)[0]; return t ? t.id : ''; };
  // days until a revised topic comes back, or 0 when it does not
  R.backIn = (id) => {
    const sid = (A.topic(id) || {}).subject.id, t = A.v4.topicsOf(sid).find((x) => x.id === id), k = S().back[id] || 0; if (!t) return 0;
    return k < visits(sizeOf(sid, t)) ? CFG.BACK_AFTER[k] : 0;
  };
  // what comes after today, in order
  R.after = (sid, n) => { const x = open(input(sid, R.today()), S()), l = order(x).list; return (l.length ? l : x.back.concat(weakest(x.rest))).slice(0, n); };
  R.left = (sid) => { const x = input(sid, R.today()), e = x.exams.find((z) => z.date > x.today && x.topics.some((t) => z.ids.includes(t.id))); return e ? { e, n: x.topics.filter((t) => e.ids.includes(t.id)).length } : null; };
  // tests close by that do not say what is on them, so the plan cannot aim at them
  R.blank = (sid) => (A.state.exams || []).find((e) => e.subjectId === sid && e.test && !e.result && !(e.topicIds || []).length && e.date > R.today() && gap(R.today(), e.date) <= 35);

  /* ---------- what you can do with a topic on the list ---------- */
  const find = (id) => R.list().find((p) => p.id === id);
  R.finish = (id) => { const p = find(id), r = S(); if (!p) return; if (r.ticked[id] === 'part') r.worked[id] -= p.m; p.had = A.parts.partly(id) ? A.parts.done(id) : undefined; PC.setTopic(id, true); r.ticked[id] = 'on'; delete r.worked[id]; if (p.again) r.back[id] = (r.back[id] || 0) + (p.extra ? 0 : 1); else delete r.back[id]; };
  R.tick = (id) => {
    const p = find(id), r = S(); if (!p) return '';
    if (R.done(p)) {
      if (r.ticked[id] === 'part') r.worked[id] = Math.max(0, r.worked[id] - p.m); else if (p.again) { r.back[id] = Math.max(0, (r.back[id] || 0) - (p.extra ? 0 : 1)); if (p.was) A.state.cardTopics[id].t = p.was; } else if (p.had) A.parts.set(id, p.had); else PC.setTopic(id, false);
      delete r.ticked[id]; return 'open';
    }
    if (p.all && !A.parts.partly(id)) { R.finish(id); return 'on'; } // with parts still to do, a tick is only today's share
    r.worked[id] = (r.worked[id] || 0) + p.m; r.ticked[id] = 'part'; return 'part';
  };
  // one part done, or not done after all. The last one finishes the topic. Returns 'on', 'some' or 'none'
  R.part = (id, name) => {
    const r = S(), p = find(id), d = A.parts.done(id), now = d.includes(name) ? d.filter((n) => n !== name) : d.concat(name);
    if (now.length === A.parts.of(id).length) { if (p) { R.finish(id); p.had = d; } else { PC.setTopic(id, true); delete r.worked[id]; } return 'on'; }
    if (p && r.ticked[id] === 'on') { delete r.ticked[id]; if (p.again) r.back[id] = Math.max(0, (r.back[id] || 0) - (p.extra ? 0 : 1)); }
    if (p && p.again) { delete p.again; delete p.extra; delete p.was; } // it was revised, and now it is not
    return A.parts.set(id, now) ? 'some' : 'none';
  };
  R.more = (sid) => { const r = make(), x = open(input(sid, R.today()), r), t = order(x).list[0], b = x.back[0], k = weakest(x.rest)[0]; if (t) r.picks.push(Object.assign(stamp(part(t, 60), x), { added: 1 })); else if (b) r.picks.push(bring(b)); else if (k) r.picks.push(bring(k, 1)); return !!(t || b || k); };
  // the coming mock or test whose topics are all revised, or null
  R.covered = (sid) => { const x = input(sid, R.today()); return x.soon.length && !x.topics.length ? x.soon[x.soon[0].test ? x.soon.length - 1 : 0] : null; };
  R.notToday = (id) => { const p = find(id), r = S(); if (!p) return; if (!p.again && !p.added) (r.skip = r.skip || {})[id] = 1; const i = r.picks.indexOf(p), x = (r.off[id] = R.today(), open(input(p.sid, R.today()), r)), t = order(x).list[0], b = p.again && backs(x.back, x.today, [p.sid], {})[0], k = p.again && !b && !t && weakest(x.rest)[0]; r.picks.splice(i, 1, ...(b ? [bring(b)] : k ? [bring(k, 1)] : t && !p.again ? [Object.assign(stamp(part(t, p.m), x), p.added ? { added: 1 } : {})] : [])); };
  /* Leith asks Claude to change today's list (claude-actions.js). off: a topic to put off, until a day (YYYY-MM-DD) or only today.
     on: the topic to do instead. With no on, the next topic takes its place, as with Not today. A topic put off comes first on its day.
     Everything is checked before anything changes, and it throws what is wrong */
  R.change = (m) => {
    const today = R.today(), r = (R.list(), S()), name = (id) => A.topic(id).topic.name, sidOf = (id) => A.topic(id).subject.id;
    [m.off, m.on].forEach((id) => { if (id !== undefined && !A.topic(id)) throw new Error('There is no topic ' + id); });
    if (m.off === undefined && m.on === undefined) throw new Error('Say which topic to put off or to add');
    if (m.off === m.on) throw new Error('That is the same topic twice');
    if (m.until !== undefined && m.off === undefined) throw new Error('A date needs a topic to put off');
    const p = m.off !== undefined && find(m.off), had = m.on !== undefined && find(m.on);
    if (m.off !== undefined) {
      if (p ? R.done(p) : PC.topicOn(sidOf(m.off), m.off)) throw new Error(name(m.off) + ' is already done');
      if (!p && m.until === undefined) throw new Error(name(m.off) + ' is not on today’s list');
    }
    if (m.until !== undefined) {
      const ok = /^\d{4}-\d\d-\d\d$/.test(m.until) && !isNaN(at(m.until)) && add(m.until, 0) === m.until; if (!ok) throw new Error('The date must be YYYY-MM-DD');
      if (m.until <= today || gap(today, m.until) > CFG.PUT_OFF) throw new Error('The date must be from tomorrow to ' + add(today, CFG.PUT_OFF));
      const e = exams(sidOf(m.off), today).filter((x) => x.ids.includes(m.off) && x.date > today).sort((a, b) => (a.date < b.date ? -1 : 1))[0];
      if (e && m.until >= e.date) throw new Error(name(m.off) + ' is on the ' + e.name + ' on ' + e.date + ', so it cannot wait that long');
    }
    let pick = null;
    if (m.on !== undefined && had && R.done(had)) throw new Error(name(m.on) + ' is already done today');
    if (m.on !== undefined && !had) {
      const x = input(sidOf(m.on), today), t = x.topics.find((z) => z.id === m.on), b = x.back.concat(x.rest).find((z) => z.id === m.on);
      if (!t && !b) throw new Error(name(m.on) + ' is not on a coming exam or test');
      pick = t ? Object.assign(stamp(part(t, p ? p.m : 60), x), { added: 1 }) : bring(b, b.late < 0);
    }
    if (m.off !== undefined) {
      if (m.until !== undefined) r.later[m.off] = m.until;
      if (p && m.on === undefined) R.notToday(m.off);
      else if (p) { if (!p.again && !p.added) (r.skip = r.skip || {})[m.off] = 1; r.off[m.off] = today; r.picks.splice(r.picks.indexOf(p), 1, ...(pick ? [pick] : [])); }
    }
    if (m.on !== undefined) { delete r.later[m.on]; delete r.off[m.on]; if (r.skip) delete r.skip[m.on]; if (pick && !r.picks.includes(pick)) r.picks.push(pick); }
    A.save();
    return [m.off !== undefined && name(m.off) + (m.until ? ' is put off until ' + m.until : ' is off today’s list'), m.on !== undefined && name(m.on) + ' is on today’s list'].filter(Boolean).join(', and ');
  };
  // today's cards of a topic you learn from cards: the ones due again, then today's share of new ones
  R.cards = (p, again, from) => {
    const l = F.topicCards(p.id), end = F.dayAdd(Date.now(), 1), t0 = F.dayStart(), mine = new Set(l.map((c) => c.id));
    const met = again ? 0 : (A.state.revlog || []).filter((g) => g.t >= t0 && g.q === 'new' && mine.has(g.c)).length, nw = F.newOrder(from || fresh(p.id)), n = p.all ? nw.length : Math.max(0, Math.round(p.m / CARD) - met);
    return l.filter((c) => c.queue !== 'new' && c.queue !== 'suspended' && c.due < end).sort((a, b) => a.due - b.due).concat(nw.slice(0, n)).map((c) => c.id);
  };
  // the same set for any topic you press on Cards: today's share if it is on the list, otherwise what "Add one to today" would give it.
  // Once that is done, pressing it again gives the next share. Cards that wait for the end of the mocks come when nothing else is left
  R.cardsFor = (id) => {
    const t0 = F.dayStart(), l = F.topicCards(id), mine = new Set(l.map((c) => c.id)), met = (A.state.revlog || []).filter((g) => g.t >= t0 && g.q === 'new' && mine.has(g.c)).length;
    const p = find(id), now = fresh(id), nw = now.length ? now : l.filter((c) => c.queue === 'new'), share = (n) => part({ id, left: CARD * n }, 60);
    const set = R.cards(p && !R.done(p) ? p : share(nw.length + met), false, nw);
    return set.length ? set : R.cards(share(nw.length), true, nw);
  };
})(typeof window !== 'undefined' ? window : this);
