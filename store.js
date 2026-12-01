/* All the app's data lives in one object, saved to the browser (localStorage).
   Everything the screens show is worked out from it by the functions below. */
(function () {
  const A = window.A;
  const KEY = 'ascent.v1';

  A.blank = () => ({
    v: 1, created: Date.now(), name: 'You', onboarded: false, theme: { acc: 0, surf: 0 },
    subjects: A.defaultSubjects(), ratings: {}, matches: [], qualis: [], cards: [], snaps: [], activity: [], questions: [], studies: [],
    active: null, activeQ: null, exams: [], resultsDate: '', notes: [], prefs: { extra: 0, pen: 90 }, ranked: []
  });

  A.load = () => {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw) A.state = Object.assign(A.blank(), JSON.parse(raw));
    } catch (e) { /* ignore a broken save */ }
    if (!A.state) A.state = A.blank();
  };
  A.save = () => { try { localStorage.setItem(KEY, JSON.stringify(A.state)); } catch (e) { /* storage full or blocked */ } };
  A.reset = (next) => { A.state = next || A.blank(); A.save(); };

  /* ---------- lookups ---------- */
  A.subject = (id) => A.state.subjects.find((s) => s.id === id);
  A.topic = (id) => {
    for (const s of A.state.subjects) { const t = s.topics.find((x) => x.id === id); if (t) return { subject: s, topic: t }; }
    return null;
  };
  A.tstate = (id) => A.state.ratings[id] || { r: A.START_R, rd: A.START_RD, last: null, n: 0, hist: [] };

  /* ---------- ratings ---------- */
  A.topicNow = (id, t) => { const s = A.tstate(id); return Object.assign({ n: s.n, last: s.last }, A.eff(s, t || Date.now())); };

  A.subjectRating = (subj, t) => {
    const vals = subj.topics.map((tp) => A.tstate(tp.id)).filter((s) => s.n > 0).map((s) => A.eff(s, t || Date.now()).r);
    return vals.length ? vals.reduce((a, b) => a + b, 0) / vals.length : null;
  };
  A.overall = (t) => {
    const v = A.state.subjects.map((s) => A.subjectRating(s, t)).filter((x) => x != null);
    return v.length ? v.reduce((a, b) => a + b, 0) / v.length : null;
  };
  A.hasData = () => A.overall() != null;
  // average rating points currently lost to rust, across the topics you have started in a subject
  A.subjectRust = (subj, t) => {
    const v = subj.topics.map((tp) => A.tstate(tp.id)).filter((s) => s.n > 0).map((s) => A.eff(s, t || Date.now()).rust);
    return v.length ? v.reduce((a, b) => a + b, 0) / v.length : 0;
  };

  // play some questions on a topic. games: [{opp, score}]
  A.play = (topicId, games, ts) => {
    const cur = A.tstate(topicId);
    const e = A.eff(cur, ts);
    const out = A.glicko(e.r, e.rd, games);
    const key = A.dayKey(ts);
    const hist = (cur.hist || []).filter((h) => h[0] !== key);
    hist.push([key, Math.round(out.r * 10) / 10]);
    A.state.ratings[topicId] = { r: out.r, rd: out.rd, last: ts, n: cur.n + games.length, hist: hist.slice(-150) };
    A.markActive(ts);
    return { before: e.r, after: out.r };
  };
  A.markActive = (ts) => {
    const k = A.dayKey(ts);
    if (A.state.activity.indexOf(k) < 0) { A.state.activity.push(k); A.state.activity.sort(); }
  };

  A.streak = () => {
    const set = new Set(A.state.activity);
    let d = Date.now();
    if (!set.has(A.dayKey(d))) d -= A.DAY;
    let n = 0;
    while (set.has(A.dayKey(d))) { n++; d -= A.DAY; }
    return n;
  };

  /* ---------- daily snapshots of your rating (these are the "past you" versions) ---------- */
  A.snapshot = (ts) => {
    ts = ts || Date.now();
    const o = A.overall(ts);
    if (o == null) return;
    const s = {};
    A.state.subjects.forEach((sub) => { const r = A.subjectRating(sub, ts); if (r != null) s[sub.id] = Math.round(r * 10) / 10; });
    const key = A.dayKey(ts);
    A.state.snaps = A.state.snaps.filter((x) => x.d !== key);
    A.state.snaps.push({ d: key, o: Math.round(o * 10) / 10, s });
    A.state.snaps.sort((a, b) => (a.d < b.d ? -1 : 1));
  };

  const snapVal = (snap, scope) => (scope === 'all' ? snap.o : snap.s[scope]);
  A.series = (scope) => A.state.snaps.map((x) => ({ d: x.d, v: snapVal(x, scope) })).filter((x) => x.v != null);
  A.current = (scope) => (scope === 'all' ? A.overall() : A.subjectRating(A.subject(scope)));

  // value of the series `days` ago (latest snapshot on or before that day), or null
  A.valueAgo = (scope, days) => {
    const key = A.dayKey(Date.now() - days * A.DAY);
    let hit = null;
    A.series(scope).forEach((p) => { if (p.d <= key) hit = p; });
    return hit ? hit.v : null;
  };

  // the earliest exam you have for a subject: from the Telos exam list, or the single date in Settings
  A.examDateOf = (subj) => {
    const dates = (A.state.exams || []).filter((e) => e.subjectId === subj.id && e.date).map((e) => e.date);
    if (subj.examDate) dates.push(subj.examDate);
    return dates.length ? dates.sort()[0] : '';
  };
  A.exam = (subj) => {
    const d = A.examDateOf(subj);
    if (!d) return null;
    return Math.round((A.fromKey(d) - Date.now()) / A.DAY);
  };

  // straight line from your first rating to the rating your target grade needs on exam day
  A.paceFor = (subj) => {
    const ser = A.series(subj.id);
    const exd = A.examDateOf(subj);
    if (!ser.length || !exd) return null;
    const start = ser[0], total = A.daysBetweenKeys(start.d, exd);
    if (total <= 0) return A.gradeMin(subj.target);
    const done = A.clamp(A.daysBetweenKeys(start.d, A.dayKey()), 0, total);
    return start.v + (A.gradeMin(subj.target) - start.v) * (done / total);
  };
  A.pace = (scope) => {
    if (scope !== 'all') return A.paceFor(A.subject(scope));
    const v = A.state.subjects.map(A.paceFor).filter((x) => x != null);
    return v.length ? v.reduce((a, b) => a + b, 0) / v.length : null;
  };

  // where the current trend takes you by exam day, as a grade
  A.projected = (subj) => {
    const cur = A.subjectRating(subj);
    if (cur == null) return null;
    const ser = A.series(subj.id).slice(-30);
    let slope = 0;
    if (ser.length >= 4) {
      const x0 = A.fromKey(ser[0].d), pts = ser.map((p) => [(A.fromKey(p.d) - x0) / A.DAY, p.v]);
      const n = pts.length, sx = pts.reduce((a, p) => a + p[0], 0), sy = pts.reduce((a, p) => a + p[1], 0);
      const sxy = pts.reduce((a, p) => a + p[0] * p[1], 0), sxx = pts.reduce((a, p) => a + p[0] * p[0], 0);
      slope = (n * sxy - sx * sy) / (n * sxx - sx * sx || 1);
    }
    const days = A.exam(subj) != null ? Math.max(0, A.exam(subj)) : 90;
    const proj = cur + A.clamp(slope * days, -300, 400);
    return { rating: proj, grade: A.gradeFor(proj), slope, days };
  };

  /* ---------- driver standings: you against past versions of you ---------- */
  A.standings = (scope) => {
    const cur = A.current(scope);
    const ser = A.series(scope);
    const list = [];
    if (cur == null) return { rows: [], you: null };
    const pace = A.pace(scope);
    if (pace != null) list.push({ key: 'pace', name: 'Pace Car', sub: 'The rating you need today to stay on course for your target grade', tag: '#FF3B3B', r: pace });
    list.push({ key: 'you', name: 'You today', sub: 'Your rating right now', tag: 'var(--accent)', r: cur });
    const wk = A.valueAgo(scope, 7), mo = A.valueAgo(scope, 28);
    if (wk != null) list.push({ key: 'wk', name: 'You last week', sub: 'Your rating 7 days ago', tag: '#8A93A6', r: wk });
    if (mo != null) list.push({ key: 'mo', name: 'You last month', sub: 'Your rating 4 weeks ago', tag: '#6B7385', r: mo });
    if (ser.length > 1) list.push({ key: 'd1', name: 'You on day one', sub: 'Where you started', tag: '#4A5160', r: ser[0].v });
    const peak = Math.max(cur, ...ser.map((p) => p.v));
    if (peak > cur + 0.5) list.push({ key: 'peak', name: 'Peak You', sub: 'Your best rating so far', tag: '#FFB020', r: peak });
    list.sort((a, b) => b.r - a.r);
    return { rows: list, you: list.findIndex((x) => x.key === 'you') + 1, cur, peak, pace };
  };

  // every week you race: this week's gain against the gain of every earlier week
  A.championship = () => {
    const ser = A.series('all');
    if (ser.length < 2) return { total: 0, weeks: [], pos: null };
    const monday = (k) => { const d = new Date(A.fromKey(k)); const dow = (d.getDay() + 6) % 7; return A.dayKey(d.getTime() - dow * A.DAY); };
    const ends = {};
    ser.forEach((p) => { ends[monday(p.d)] = p.v; });
    const keys = Object.keys(ends).sort();
    const gains = [];
    for (let i = 1; i < keys.length; i++) gains.push(ends[keys[i]] - ends[keys[i - 1]]);
    const weeks = gains.map((gn, i) => {
      const sorted = gains.slice(0, i + 1).slice().sort((a, b) => b - a);
      const pos = sorted.indexOf(gn) + 1;
      return { pos, pts: A.FP[pos - 1] || 0, label: 'W' + (i + 1), provisional: i === gains.length - 1 };
    });
    return { total: weeks.reduce((a, w) => a + w.pts, 0), weeks: weeks.slice(-6), pos: weeks.length ? weeks[weeks.length - 1].pos : null };
  };

  // topic rating now against about 4 weeks ago
  A.headToHead = () => {
    const out = [];
    const key = A.dayKey(Date.now() - 28 * A.DAY);
    A.state.subjects.forEach((sub) => sub.topics.forEach((tp) => {
      const s = A.tstate(tp.id);
      if (!s.n || !s.hist.length) return;
      let past = null;
      s.hist.forEach((h) => { if (h[0] <= key) past = h[1]; });
      if (past == null) past = s.hist[0][1];
      const now = A.eff(s, Date.now()).r;
      out.push({ name: tp.name, subject: sub, delta: now - past });
    }));
    out.sort((a, b) => b.delta - a.delta);
    return out;
  };

  // what to revise next: low rating or long idle
  A.suggest = () => {
    const now = Date.now();
    let best = null;
    A.state.subjects.forEach((sub) => sub.topics.forEach((tp) => {
      const s = A.tstate(tp.id);
      if (!s.n) return;
      const e = A.eff(s, now);
      const score = e.r - 0.9 * (e.rd - A.MIN_RD);
      if (!best || score < best.score) best = { score, subject: sub, topic: tp, e };
    }));
    if (best) return best;
    const sub = A.state.subjects[0];
    return sub && sub.topics[0] ? { subject: sub, topic: sub.topics[0], e: null, score: 0 } : null;
  };

  /* ---------- flashcards (spaced repetition, SM-2 style) ---------- */
  A.sched = (c, grade) => {
    const now = Date.now();
    const ease0 = c.ease || 2.5, ivl0 = c.ivl || 0, reps0 = c.reps || 0, lapses0 = c.lapses || 0;
    if (grade === 0) return { ivl: 0, ease: Math.max(1.3, ease0 - 0.2), reps: 0, lapses: lapses0 + 1, due: now + 60000 };
    let n;
    if (reps0 === 0) n = grade === 1 ? 0.5 : grade === 2 ? 1 : 3;
    else if (reps0 === 1) n = grade === 1 ? 3 : grade === 2 ? 6 : 8;
    else n = Math.max(ivl0 + 1, ivl0 * (grade === 1 ? 1.2 : grade === 2 ? ease0 : ease0 * 1.3));
    const ease = grade === 1 ? Math.max(1.3, ease0 - 0.15) : grade === 3 ? ease0 + 0.15 : ease0;
    return { ivl: n, ease, reps: reps0 + 1, lapses: lapses0, due: now + n * A.DAY };
  };
  A.ivlLabel = (c, grade) => {
    if (grade === 0) return '1 min';
    const n = A.sched(c, grade).ivl;
    if (n < 1) return '12 hr';
    if (n < 30) return Math.round(n) + ' d';
    return Math.round(n / 30) + ' mo';
  };
  A.dueCards = (filter) => A.state.cards.filter((c) => c.due <= Date.now() && (!filter || filter(c))).sort((a, b) => a.due - b.due);

  // a card answered right is a small win on its topic, answered wrong a small loss
  A.cardPlay = (card, grade) => {
    A.markActive(Date.now());
    if (!card.topicId || !A.topic(card.topicId)) return;
    const cur = A.tstate(card.topicId);
    if (!cur.n) return; // sessions create a rating, cards only nudge an existing one
    const e = A.eff(cur, Date.now());
    const score = grade === 0 ? 0 : grade === 1 ? 0.5 : 1;
    const r = e.r + (score - 0.5) * 8; // about +4 for a good answer, -4 for a miss
    const key = A.dayKey(Date.now());
    const hist = (cur.hist || []).filter((h) => h[0] !== key);
    hist.push([key, Math.round(r * 10) / 10]);
    A.state.ratings[card.topicId] = { r, rd: Math.min(cur.rd, e.rd), last: Date.now(), n: cur.n + 1, hist: hist.slice(-150) };
  };

  /* ---------- qualifying ---------- */
  A.qualiKey = (q) => q.mode + ':' + (q.topicId || q.label || '') + (q.n ? ':' + q.n : '');
  A.qualiGrid = (key) => A.state.qualis.filter((q) => A.qualiKey(q) === key).sort((a, b) => a.total - b.total);
})();
