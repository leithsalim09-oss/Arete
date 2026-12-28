/* How a topic moves up (Leith, 26 Dec 2026). See docs/topic-grades.md.
   Four grades: B, A, A*, S. Each one has a bar, filled by short rounds that are marked straight away. A full bar unlocks a claim lap,
   and pole on it is the grade. A grade left alone for four weeks has to be defended.
   state.climbs[topicId] = { t, b: { A: { p, parts, days, bad, rest, miss, n, was } }, cur, drill, due, df, last }
     p: the bar, 0 to 100. In Economics it is the average of two, and both have to be full: w for written answers, and mc, the last ten
     multiple choice answers at this level (1 right, 0 wrong). parts: the sub-topics tried. days: days with a good round. bad: bad rounds in a row. rest: the day the grade
     opens again. miss: the day a claim lap was missed. cur: the round or lap being sat. due: when a defend lap was first owed.
     drill: the drills being done, kept apart from cur so a round left half way stays saved.
     df: { n, day } defend laps failed. The newest t wins when two devices meet. */
(function () {
  const A = window.A, C = (A.climb = {}), L = ['B', 'A', 'A*', 'S'], gi = (g) => L.indexOf(g);
  const S = C.SET = {
    FULL: { maths: 20, cs: 20, econ: 14 },   // marks of perfect answers that fill a bar (in Economics, the written one)
    LINE: 25,                                // how far under pole an answer stops filling the bar and starts to drain it
    MC: { B: 6, A: 7, 'A*': 8, S: 9 },       // Economics: multiple choice right out of ten, on the bar and in Q1 of the claim lap
    MISS: 0.5,                               // a mark lost below the line costs this much of a mark gained
    BAD: 0.5, REST: 3,                       // a round under half marks is a bad one. Two in a row rest the grade for 3 days
    KEEP: 70,                                // the bar after a missed claim lap
    LOST: 50,                                // the bar of a grade you have just lost
    IDLE: 28,                                // days without work before a grade has to be defended
    LAP: 22, SAME: 14                        // marks in a claim lap; days before a question counts in full again
  };
  const today = () => A.dayKey(A.fc.dayStart()), plus = (k, n) => A.dayKey(A.fromKey(k) + n * A.DAY), sidOf = (id) => { const t = A.topic(id); return t ? t.subject.id : ''; };
  // the share of the marks that is pole. An Economics essay with 70% of its marks is already an A* answer, so its lines are lower
  C.pole = (sid, g) => (g === 'S' ? 85 : sid === 'econ' ? { B: 65, A: 70, 'A*': 75 }[g] || 70 : 75);
  // the share of a question's marks that leaves the bar where it is. Above it fills, below it drains
  C.line = (sid, g) => C.pole(sid, g) - S.LINE;
  C.mcNeed = (g, n) => Math.ceil(n * S.MC[g] / 10 - 1e-9);

  /* ---------- the questions behind each grade, worked out from whatever is in the bank ---------- */
  const LAST = 2250; // harder than any real paper: never used here
  let memo = { sig: '' };
  const index = () => {
    const Q = A.state.questions, sig = Q.length + '|' + (Q.length ? Q[Q.length - 1].id : '') + '|' + today(); if (memo.sig === sig && memo.q === Q) return memo;
    memo = { sig, q: Q, by: {}, rungs: {} };
    A.state.subjects.forEach((s) => {
      const all = s.id === 'econ' ? ['mcq', 6, 9, 15, 25].flatMap((kind) => A.paperPool({ subjectId: s.id, kind })) : A.paperPool({ subjectId: s.id });
      all.forEach((q) => { if (A.qRating(q) < LAST) (memo.by[q.topicId] = memo.by[q.topicId] || []).push(q); });
    });
    return memo;
  };
  const fam = (q) => A.paperFamily(q), fams = (l) => new Set(l.map(fam)).size, marks = (l) => l.reduce((a, q) => a + A.qMarks(q), 0);
  const long = (q) => q.subjectId === 'econ' && A.qMarks(q) > 9; // 15 and 25-markers are for the claim lap
  // [{ g, pool }], lowest first. A level needs enough questions to be a grade of its own. A thin one joins the next level up
  C.rungs = (id) => {
    const m = index(); if (m.rungs[id]) return m.rungs[id];
    const all = m.by[id] || [], cap = A.topicCap(id), at = (lo, hi) => all.filter((q) => { const r = A.qRating(q); return r >= lo && r < hi; });
    const bands = [['B', at(-1e9, 1700)], ['A', at(1700, 1900)], ['A*', at(1900, LAST)]], enough = (l) => (l.length >= 8 || (l.length >= 5 && fams(l) >= 2)) && marks(l) >= 15;
    let out = [], wait = [];
    bands.forEach(([g, l]) => { if (gi(g) > gi(cap)) return; wait = wait.concat(l); if (enough(l)) { out.push({ g, pool: wait }); wait = []; } });
    if (!out.length && all.length >= 3) { const big = bands.filter((b) => gi(b[0]) <= gi(cap)).sort((a, b) => b[1].length - a[1].length)[0]; if (big && big[1].length) out = [{ g: big[0], pool: all }]; }
    const top = bands[2][1];
    if (cap === 'S' && top.length >= 6 && fams(top) >= 2 && out.some((r) => r.g === 'A*')) {
      // S: the hardest half of the A* questions, of every kind
      const kinds = {}; top.forEach((q) => { const k = q.subjectId !== 'econ' ? '' : q.type === 'mcq' ? 'mcq' : A.qMarks(q); (kinds[k] = kinds[k] || []).push(q); });
      out.push({ g: 'S', pool: Object.values(kinds).flatMap((l) => l.slice().sort((a, b) => A.qRating(b) - A.qRating(a)).slice(0, Math.max(Math.min(6, l.length), Math.ceil(l.length / 2)))) });
    }
    return (m.rungs[id] = out);
  };
  // drills: short skill questions, marked straight away. They are never in a grade's pool, so they cannot fill or drain a bar
  const DRILLS = 5, SHORT = 4; // a 6 or 7 mark question tagged as a skill is not a drill
  C.drills = (id) => A.qPool({ topicId: id, style: 'skill', noTrace: true }).filter((q) => (A.fmtOf(q) === 'exam' || q.type === 'mcq') && A.qMarks(q) <= SHORT && A.parts.ok(q));
  const rung = (id, g) => C.rungs(id).find((r) => r.g === g);
  const open = (l) => l.filter((q) => A.parts.ok(q)); // half a topic revised: only the parts that are done (parts.js)
  const partOf = (q) => q.subtopic || 'The rest';
  // what the bar has to cover before the grade can be claimed: every sub-topic with a question at this level
  C.partsOf = (id, g) => { const r = rung(id, g), l = r ? r.pool.filter((q) => !long(q)) : []; return [...new Set(l.map(partOf))]; };
  // the two halves of an Economics bar. A level with only one kind of question has only that half
  const halves = (id, g) => { const R = rung(id, g), l = R && sidOf(id) === 'econ' ? R.pool.filter((q) => !long(q)) : []; return { mc: l.some((q) => q.type === 'mcq'), wr: !l.length || l.some((q) => q.type !== 'mcq') }; };
  const mcP = (g, b) => Math.min(100, Math.round((b.mc || []).reduce((a, x) => a + x, 0) / S.MC[g] * 100));
  const total = (id, g, b) => { const h = halves(id, g), w = b.w || 0; b.p = h.mc && h.wr ? Math.floor((mcP(g, b) + w) / 2 * 10) / 10 : h.mc ? mcP(g, b) : w; return b.p; };

  /* ---------- the save ---------- */
  const all = () => (A.state.climbs = A.state.climbs || {});
  C.rec = (id) => (A.state.climbs || {})[id] || null;
  const make = (id) => { const o = all(); return (o[id] = o[id] || { t: 0, b: {} }); };
  const bar = (r, g) => (r.b[g] = r.b[g] || { p: 0, w: 0, mc: [], parts: [], days: [], bad: 0 });
  const touch = (r) => { r.t = Date.now(); };
  // two copies of the save (flashcards.js A.mergeCards): the newest record of each topic
  C.merge = (a, b, out) => { const o = Object.assign({}, a.climbs || {}); Object.entries(b.climbs || {}).forEach(([k, r]) => { if (!o[k] || (r.t || 0) > (o[k].t || 0)) o[k] = r; }); out.climbs = o; if (a.grade4 || b.grade4) out.grade4 = 1; };

  /* ---------- where a topic is ---------- */
  // held: the grade it has, or ''. Gives the grade being climbed and what is left before it can be claimed
  C.look = (id, held, idle) => {
    const r = C.rec(id), next = (C.rungs(id).find((x) => gi(x.g) > gi(held)) || {}).g || null, b = (r && next && r.b[next]) || { p: 0, parts: [], days: [], bad: 0 }, now = today();
    const left = next ? C.partsOf(id, next).filter((x) => !b.parts.includes(x)) : [], full = b.p >= 100, days = b.days.length, rest = b.rest && now < b.rest ? b.rest : '';
    const due = !!held && !!(r && r.due || idle >= S.IDLE), wait = b.miss && b.miss >= now;
    return { next, p: next ? Math.min(100, b.p) : 100, left, days, full, rest, due, wait: !!wait, cur: (r && r.cur) || null, ready: !!next && full && !left.length && days >= 2 && !rest && !wait && !due, n: b.n || 0, was: b.was || '', half: next && sidOf(id) === 'econ' && halves(id, next).mc && halves(id, next).wr ? { mc: (b.mc || []).reduce((a, x) => a + x, 0), done: (b.mc || []).length, of: S.MC[next], w: Math.round(b.w || 0) } : null };
  };
  // one line on what is left. Used on the topic page, in the book and at the end of a round
  C.say = (t) => {
    if (!t) return '';
    const pl = (n, w) => n + ' ' + w + (n === 1 ? '' : 's'), c = t.climb;
    if (c.due) return `You left this for a while, so ${t.g} has to be defended. One short lap keeps it.`;
    if (!t.next) return t.g ? (t.g === t.cap ? (t.g === 'S' ? 'S, the top grade.' : `${t.g} is the top grade here. Real papers never ask harder.`) : `The hardest questions Areté has on this are ${t.g}. More will open the next grade.`) : 'No paper questions on this yet.';
    if (c.rest) return `${t.next} is resting until ${new Date(A.fromKey(c.rest)).toLocaleDateString('en-GB', { weekday: 'long' })}. Easier rounds until then.`;
    if (t.ready) return `The bar is full. Take pole and ${t.next} is yours.`;
    if (c.full) return c.wait ? 'The bar is full. You can go for pole again tomorrow.' : c.left.length ? `Nearly there. Still to try: ${c.left.slice(0, 2).join(' and ')}${c.left.length > 2 ? ' and ' + pl(c.left.length - 2, 'more part') : ''}.` : 'The bar is full. One good round on another day unlocks the claim.';
    if (c.was === 'missed') return 'Pole got away. Fill the bar again and have another go on a different day.';
    if (c.half && (c.n || c.p)) return !c.half.done ? `No multiple choice yet, and ${t.next} needs ${c.half.of} of your last ten right. Written answers are ${c.half.w}% there.` : c.half.mc < c.half.of ? `Multiple choice: ${c.half.mc} right of your last ten, and ${t.next} needs ${c.half.of}. ${c.half.w >= 100 ? 'Written answers are there.' : `Written answers are ${c.half.w}% there.`}` : `Multiple choice is there. Written answers are ${c.half.w}% there.`;
    return c.n || c.p ? `${Math.round(c.p)}% of the way to ${t.next}.` : `Short rounds fill the bar. Then you claim ${t.next}.`;
  };
  // the line at the end of a round: what each question did to the bar, then how many more rounds like it would fill the bar.
  // o: what C.finish gave. Multiple choice keeps its own line, right out of the last ten
  C.told = (t, o) => {
    const l = o.did || []; if (!l.length || l.some((x) => x.mc || x.d == null)) return C.say(t);
    const n = (x) => Math.round(Math.abs(x.d)), d = l.reduce((a, x) => a + x.d, 0), c = t.climb, h = c.half;
    const did = l.some(n) ? l.map((x, i) => `Q${i + 1} ${!n(x) ? 'changed nothing' : x.d > 0 ? `added ${n(x)}%` : `took off ${n(x)}%`}`).join(', ') + '.' : 'That left the bar where it was.';
    // an Economics bar is the average of two halves, so written answers move their own half twice as far
    const left = h ? 100 - h.w : 100 - c.p, by = h ? d * 2 : d;
    if (left <= 0 || c.rest || c.due || t.next !== o.g) return `${did} ${C.say(t)}`;
    if (by < 0.5) return did;
    const more = Math.ceil(left / by - 0.05); return `${did} ${more > 10 ? 'More than 10' : 'About ' + more} more ${h ? 'written ' : ''}round${more === 1 ? '' : 's'} like this.`;
  };
  // what the button says
  C.word = (t) => { const c = t ? t.climb : null; return !c ? 'Go for B' : c.cur ? 'Carry on' : c.due ? `Defend your ${t.g}` : t.ready ? 'Claim your ' + t.next : c.rest ? 'Easier round' : t.next ? 'Go for ' + t.next : 'Keep it warm'; };
  C.kind = (t) => { const c = t.climb; return c.due ? 'defend' : t.ready ? 'claim' : c.rest ? 'easy' : t.next ? 'round' : 'warm'; };

  /* ---------- picking questions ---------- */
  // questions kept back for the claim lap, so there are always some you have not seen. The same ones each time
  const hash = (s) => { let h = 7; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; };
  const kept = (l) => { const f = new Set(), out = new Set(), n = Math.min(6, Math.floor(l.length / 3)); l.filter((q) => !q.lastSeen).sort((a, b) => hash(a.id) - hash(b.id)).forEach((q) => { if (out.size < n && !f.has(fam(q))) { f.add(fam(q)); out.add(q); } }); return out; };
  // o: { parts (tried already), back (kept questions), used, lap }
  const best = (l, o) => {
    const now = Date.now(), busy = new Set(o.used.map(fam)), had = new Set(o.used.map(partOf));
    const cost = (q) => {
      const d = q.lastSeen || q.paperAt ? (now - Math.max(q.lastSeen || 0, q.paperAt || 0)) / A.DAY : 1e9;
      return (busy.has(fam(q)) ? 500 : 0) + (o.parts.has(partOf(q)) ? 100 : 0) + (had.has(partOf(q)) ? 60 : 0) + (o.back.has(q) ? 250 : 0) + (d > 1e8 ? 0 : (o.lap ? 400 : q.miss && A.missDue(q) ? 10 : 40) + Math.max(0, 30 - d) * 6) + Math.random() * 12;
    };
    return l.filter((q) => !o.used.includes(q)).map((q) => [cost(q), q]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
  };
  const take = (l, n, o) => { const out = []; while (out.length < n) { const q = best(l, Object.assign({}, o, { used: out.concat(o.used || []) }))[0]; if (!q) break; out.push(q); } return out; };
  const easier = (id, g) => { // the level under this one, or the easiest questions there are
    const R = C.rungs(id), i = R.findIndex((r) => r.g === g); if (i > 0) return R[i - 1].pool;
    const l = A.qPool({ topicId: id, fmt: sidOf(id) === 'econ' ? '' : 'exam', noTrace: true }).filter((q) => A.qMarks(q) <= 9).sort((a, b) => A.qRating(a) - A.qRating(b)); return l.slice(0, Math.max(6, Math.ceil(l.length / 3)));
  };
  // an easier round: up to DRILLS drills no harder than the grade itself, until there are 6 marks. Too few, and the usual easier questions fill it up
  const drillsFirst = (id, R, l, sub, o) => {
    const d = C.drills(id).filter((q) => A.qRating(q) < Math.max(...R.pool.map(A.qRating)) + 1 && (!sub || q.subtopic === sub)), qs = []; if (!d.length) return null;
    [d, l].forEach((from) => { while (qs.length < DRILLS && marks(qs) < 6) { const q = take(from, 1, Object.assign({}, o, { used: qs }))[0]; if (!q) break; qs.push(q); } });
    return qs;
  };
  // three sessions, easiest first. Economics: ten multiple choice, a 9-marker, then a 15 or 25. Short of multiple choice at the grade, the level under fills in
  const lapOf = (id, g, pool, size) => {
    const o = { parts: new Set(), back: new Set(), used: [], lap: true }, econ = sidOf(id) === 'econ';
    if (econ) {
      const m = (f) => pool.filter(f), want = size ? 5 : 10, own = take(m((q) => q.type === 'mcq'), want, o), under = C.rungs(id).filter((x) => gi(x.g) <= gi(g)).flatMap((x) => x.pool).filter((q) => q.type === 'mcq' && !pool.includes(q)), mc = own.concat(take(under, want - own.length, Object.assign({}, o, { used: own }))).sort((a, b) => A.qRating(a) - A.qRating(b)), nine = take(m((q) => q.type !== 'mcq' && !long(q)), 1, o), big = size ? [] : take(m(long), 1, o);
      return [mc, nine, big].filter((x) => x.length);
    }
    const out = []; let n = 0; const want = size || S.LAP, most = size ? 2 : 5, least = size ? 2 : 3;
    while (out.length < most && (n < want - 3 || out.length < least)) { const l = best(pool, Object.assign({}, o, { used: out })), q = l.find((x) => n + A.qMarks(x) <= want + 6) || (out.length < least ? l[0] : null); if (!q) break; out.push(q); n += A.qMarks(q); }
    out.sort((a, b) => A.qRating(a) - A.qRating(b) || A.qMarks(a) - A.qMarks(b));
    if (out.length < 3) return out.map((q) => [q]);
    const k = Math.ceil((out.length - 1) / 2); return [out.slice(0, k), out.slice(k, -1), out.slice(-1)].filter((x) => x.length);
  };
  // builds a round or a lap: { kind, g, qs: [ids], cuts: how many questions in each session, limit }
  C.build = (id, kind, sub) => {
    const t = A.topicGrade(id), held = t ? t.g : '', sid = sidOf(id);
    if (kind === 'drill') { const qs = take(C.drills(id), DRILLS, { parts: new Set(), back: new Set(), used: [] }).sort((a, b) => A.qRating(a) - A.qRating(b)); return qs.length ? { kind, g: '', qs: qs.map((q) => q.id), cuts: [qs.length], limit: 0 } : null; }
    const g = kind === 'defend' || kind === 'warm' ? held : t ? t.next : (C.rungs(id)[0] || {}).g; if (!g) return null;
    const R = rung(id, g) || C.rungs(id).filter((x) => gi(x.g) <= gi(g)).pop() || C.rungs(id)[0]; if (!R) return null;
    if (kind === 'claim' || kind === 'defend') {
      const segs = lapOf(id, g, R.pool, kind === 'defend' ? 12 : 0), qs = segs.flat(); if (!qs.length) return null;
      return { kind, g, qs: qs.map((q) => q.id), cuts: segs.map((x) => x.length), limit: Math.ceil(marks(qs) * (A.PAPER_PACE[sid] || 1.2) * A.qx.factor()) * 60000 };
    }
    const b = (C.rec(id) || { b: {} }).b[g] || { parts: [], mc: [], w: 0 }, src = kind === 'easy' ? easier(id, g) : R.pool, l = open(src).filter((q) => !long(q) && (!sub || q.subtopic === sub)); if (!l.length && (kind !== 'easy' || !C.drills(id).length)) return null;
    const o = { parts: new Set(b.parts), back: kind === 'round' ? kept(R.pool.filter((q) => !long(q))) : new Set(), used: [] };
    let qs = kind === 'easy' ? drillsFirst(id, R, l, sub, o) : null;
    if (qs) { /* drills first */ } else if (sid === 'econ') { const mc = l.filter((q) => q.type === 'mcq'), wr = l.filter((q) => q.type !== 'mcq'); qs = wr.length && (!mc.length || (kind === 'round' ? mcP(g, b) > (b.w || 0) || (b.last === 'mcq' && mcP(g, b) === (b.w || 0)) : Math.random() < 0.4)) ? take(wr, 1, o) : take(mc, 5, o); } // whichever half is behind
    else { qs = take(l, 2, o); if (marks(qs) < 6) qs = qs.concat(take(l, 1, Object.assign({}, o, { used: qs }))); if (qs.length > 1 && marks(qs) > 20) qs.pop(); }
    return { kind, g, qs: qs.map((q) => q.id), cuts: [qs.length], limit: 0 };
  };
  C.start = (id, kind, sub) => {
    const r = C.rec(id), at = kind === 'drill' ? 'drill' : 'cur'; if (r && r[at]) return r[at];
    const x = C.build(id, kind, sub); if (!x || !x.qs.length) return null;
    const m = make(id); m[at] = Object.assign(x, { at: Date.now(), i: 0, ph: 'q', ticks: {}, picks: {}, got: {}, ms: 0, from: (m.b[x.g] || {}).p || 0, sub: sub || '' }); touch(m); A.save(); return m[at];
  };
  C.drop = (id) => { const r = C.rec(id); if (r) { r.cur = null; touch(r); A.save(); } };

  /* ---------- the bar ---------- */
  // what one answer does to the bar, in percent. Above the line (C.line) it fills, below it drains slowly
  C.move = (id, g, q, share) => {
    const sid = sidOf(id), z = C.line(sid, g) / 100, most = S.FULL[sid] || S.FULL.maths, R = rung(id, g), full = Math.max(10, Math.min(most, R ? marks(R.pool.filter((x) => !long(x) && x.type !== 'mcq')) * 0.8 : most)), m = Math.min(12, A.qMarks(q));
    const again = q.lastSeen && Date.now() - q.lastSeen < S.SAME * A.DAY ? 0.5 : 1;
    return 100 * m / full * (share >= z ? (share - z) / (1 - z) * again : -(z - share) / z * S.MISS);
  };
  const fill = (r, id, g, q, share) => {
    const b = bar(r, g), was = b.p; if (q.type === 'mcq') b.mc = (b.mc || []).concat(share >= 1 ? 1 : 0).slice(-10); else b.w = Math.round(A.clamp((b.w || 0) + C.move(id, g, q, share), 0, 100) * 10) / 10;
    const x = partOf(q); if (!b.parts.includes(x) && C.partsOf(id, g).includes(x)) b.parts.push(x); return total(id, g, b) - was;
  };
  // sets a bar to about p, both halves of it
  const setBar = (id, g, b, p) => { b.w = p; const n = Math.round(S.MC[g] * p / 100); b.mc = halves(id, g).mc ? Array(n).fill(1) : []; total(id, g, b); };
  // one question marked. The bar moves now, so nothing is lost if you stop here
  C.mark = (id, at = 'cur') => {
    const r = C.rec(id), c = r && r[at]; if (!c) return null; const q = A.paperQById(c.qs[c.i]); if (!q) return null;
    const got = A.earned(q, c.ticks[q.id] || {}), of = A.qMarks(q), share = of ? got / of : 0; let d = 0;
    if (c.kind === 'round') d = fill(r, id, c.g, q, share);
    c.got[q.id] = { got, of, w: A.retryW(q), d }; A.markQuestion(q, A.topicNow(id).r, share); q.paperAt = Date.now();
    c.i++; c.ph = 'q'; touch(r); return { got, of, d };
  };
  C.score = (c) => Object.values(c.got).reduce((a, x) => [a[0] + x.got, a[1] + x.of], [0, 0]);
  C.whole = (c) => c.qs.reduce((a, x) => { const q = A.paperQById(x); return a + (c.got[x] ? c.got[x].of : q ? A.qMarks(q) : 0); }, 0);
  C.need = (id, c) => Math.ceil(C.whole(c) * C.pole(sidOf(id), c.g) / 100 - 1e-9); // marks for pole
  // multiple choice in an Economics lap has its own standard, so good essays cannot cover for it: { got, of, need, done }
  C.mcq = (c) => { const l = c.qs.map(A.paperQById).filter((q) => q && q.type === 'mcq'), d = l.filter((q) => c.got[q.id]); return l.length && l.length < c.qs.length ? { got: d.reduce((a, q) => a + c.got[q.id].got, 0), of: l.length, need: C.mcNeed(c.g, l.length), done: d.length === l.length } : null; };

  /* ---------- the end of a round or a lap ---------- */
  C.finish = (id, at = 'cur') => {
    const r = C.rec(id), c = r && r[at]; if (!c) return null;
    const now = Date.now(), sid = sidOf(id), lap = c.kind === 'claim' || c.kind === 'defend', list = c.qs.filter((x) => c.got[x]).map((x) => ({ q: A.paperQById(x), id: x, ...c.got[x] })).filter((x) => x.q);
    r[at] = null; touch(r); if (!list.length) { if (lap) { c.dnf = true; } else { A.save(); return null; } }
    const got = list.reduce((a, x) => a + x.got, 0), of = lap ? C.whole(c) : list.reduce((a, x) => a + x.of, 0), share = of ? got / of : 0, pole = C.pole(sid, c.g) / 100, held = (A.topicGrade(id, now) || { g: '' }).g, k = today();
    let before = 0, after = 0, mid = null;
    if (list.length) {
      const games = list.map((x) => ({ opp: A.qRating(x.q), score: x.got / x.of, w: x.w * A.markW(x.of) })), p = A.play(id, games, now); A.lapDone(id); before = p.before; after = p.after;
      mid = A.uid(); A.state.matches.push({ id: mid, ts: now, subjectId: sid, topicId: id, n: games.length, correct: Math.round(games.reduce((a, g) => a + g.score, 0)), band: 'mixed', opp: games.reduce((a, g) => a + g.opp, 0) / games.length, before, after, delta: after - before, minutes: Math.max(1, Math.round(c.ms / 60000)), tyre: '', source: 'paper', laps: '' });
    }
    const out = { kind: c.kind, g: c.g, got, of, need: C.need(id, c), share, good: list.length && list.every((x) => x.q.type === 'mcq') ? got >= C.mcNeed(c.g, of) : share >= pole, from: c.from, before, after, at: now, held, ms: c.ms, limit: c.limit, did: list.map((x) => ({ d: x.d, mc: x.q.type === 'mcq' })) };
    const mq = lap ? C.mcq(c) : null, hit = lap && got >= out.need && (!mq || mq.got >= mq.need); out.mcq = mq;
    if (c.kind === 'round') {
      const b = bar(r, c.g); b.n = (b.n || 0) + 1; b.was = ''; b.last = list[0].q.type === 'mcq' ? 'mcq' : 'long'; if (out.good && !b.days.includes(k)) b.days = b.days.concat(k).slice(-6);
      b.bad = share < S.BAD ? b.bad + 1 : 0; if (b.bad >= 2) { b.bad = 0; b.rest = plus(k, S.REST); out.rest = b.rest; } out.to = b.p;
      if (out.good && r.due && c.g === held) delete r.due;
    } else if (c.kind === 'easy') { const b = bar(r, c.g); if (out.good && b.rest && b.rest > k) { b.rest = plus(b.rest, -1); out.sooner = true; } out.to = b.p; }
    else if (c.kind === 'claim') {
      const b = bar(r, c.g);
      if (hit) { A.setGrade(id, c.g, 'pole', now, 'Pole on the ' + c.g + ' claim lap'); delete r.due; delete r.df; out.won = true; }
      else { setBar(id, c.g, b, S.KEEP); b.miss = k; b.was = 'missed'; }
      out.to = hit ? 100 : b.p;
    } else if (c.kind === 'defend') {
      if (hit) { delete r.due; delete r.df; out.won = true; }
      else {
        const f = r.df || { n: 0, day: '' }; if (f.day !== k) { f.n++; f.day = k; } r.df = f; r.due = r.due || now;
        if (f.n >= 2) { out.lost = true; out.to = C.lose(id, held, now, 'Two defend laps missed'); }
      }
    }
    const spent = Math.max(1000, c.ms), rec = { id: A.uid(), ts: now, subjectId: sid, topicId: id, topicIds: [id], sub: c.sub || '', source: '', shape: lap ? c.kind : 'round', ...(c.kind === 'drill' ? { drill: true } : {}), grade: c.g, rank: c.g, title: `${A.topic(id).topic.name.replace(/^[\d.]+ /, '')}, ${{ claim: c.g + ' claim lap', defend: c.g + ' defend lap' }[c.kind] || (c.kind === 'drill' ? 'drills' : 'round')}`, onGrade: null, earned: '', passed: lap ? !!hit : out.good, marks: of, got, time: spent, limit: c.limit || Math.ceil(of * (A.PAPER_PACE[sid] || 1.2) * A.qx.factor()) * 60000, matchId: mid, matchIds: mid ? [mid] : [], gradeMoves: [], qres: list.map((x) => ({ id: x.id, q: String(x.q.q).slice(0, 220), topicId: id, subtopic: x.q.subtopic || '', got: x.got, marks: x.of, r: Math.round(A.qRating(x.q)) })) };
    if (list.length) { A.state.papers = (A.state.papers || []).concat(rec); out.paper = rec.id; }
    r.last = out; A.snapshot(now); A.save(); return out;
  };
  // down one grade. The one you lost keeps half its bar
  C.lose = (id, held, ts, why) => {
    const R = C.rungs(id).filter((x) => gi(x.g) < gi(held)).pop(), to = R ? R.g : '', r = make(id), b = bar(r, held);
    A.setGrade(id, to, 'defend', ts, why); setBar(id, held, b, S.LOST); b.days = b.days.slice(-1); b.miss = today(); b.was = ''; delete r.due; delete r.df; touch(r); return to;
  };

  /* ---------- a paper with this topic in it: its questions at the level being climbed fill the bar too ---------- */
  // rs: [{ q, score, marks }]. Call before the questions are marked as seen. Gives a line for the result page
  C.paper = (id, rs, now) => {
    const t = A.topicGrade(id, now); if (!t) return null; const c = t.climb, r = make(id), at = (g) => { const R = rung(id, g), s = new Set(R ? R.pool : []); return rs.filter((x) => s.has(x.q)); }, sum = (l) => { const of = l.reduce((a, x) => a + x.marks, 0); return [of ? l.reduce((a, x) => a + x.score * x.marks, 0) / of : 0, of]; };
    const sid = sidOf(id);
    if (c.due) { const [s, of] = sum(at(t.g)); if (of >= 8 && s >= C.pole(sid, t.g) / 100) { delete r.due; delete r.df; touch(r); return { from: t.g, to: t.g, kind: 'held', why: 'Defended ' + t.g }; } if (!r.due) r.due = now; touch(r); return { from: t.g, to: t.g, kind: 'due', why: t.g + ' still has to be defended' }; }
    if (!t.next || c.rest) return t.g ? { from: t.g, to: t.g, kind: 'still', why: 'Still ' + t.g } : null;
    const l = at(t.next); if (!l.length) return { from: t.g, to: t.g, kind: 'still', why: t.g ? 'Still ' + t.g : 'Working towards ' + t.next };
    const b = bar(r, t.next), was = b.p, [s, of] = sum(l); l.forEach((x) => fill(r, id, t.next, x.q, x.score)); if (of >= 6 && s >= C.pole(sid, t.next) / 100 && !b.days.includes(today())) b.days = b.days.concat(today()).slice(-6); b.n = (b.n || 0) + 1; touch(r);
    return { from: t.g, to: t.g, kind: 'bar', next: t.next, was: Math.round(was), now: Math.round(b.p), why: `${Math.round(was)}% to ${Math.round(b.p)}% of the way to ${t.next}` };
  };
  // work on a topic does not wipe out a defend lap that was already owed
  C.settle = (id, ts) => { const s = A.state.ratings[id]; if (!s || gi(s.g) < 0 || !s.last || (ts - s.last) / A.DAY < S.IDLE) return; const r = make(id); if (!r.due) { r.due = ts; touch(r); } };

  /* ---------- the subject: its topics, weighted by the marks they carry ---------- */
  // list: [{ id, w }]. Each topic counts its grade plus its bar: B is 1, S is 4. A topic at the top of what it can reach counts as 4
  C.subject = (list) => {
    let n = 0, w = 0; list.forEach((x) => { if (!A.paperPool || !C.rungs(x.id).length) return; const t = A.topicGrade(x.id), v = !t ? 0 : t.g && !t.next ? (t.g === t.cap ? 4 : gi(t.g) + 1) : gi(t.g) + 1 + t.prog * 0.99; n += v * x.w; w += x.w; });
    if (!w) return null; const v = n / w, i = Math.min(4, Math.floor(v + 1e-9)); return { g: i ? L[i - 1] : '', next: i < 4 ? L[i] : null, p: Math.round((v - i) * 100), v };
  };

  /* ---------- the change from the old grades, once ---------- */
  // Nobody loses a grade: whatever B, A, A* or S a topic showed on the day is held, and the old progress starts the next bar. C, D and E are gone:
  // those topics are working towards B, from about where they were
  C.migrate = () => {
    const st = A.state; if (st.grade4 || !st.ratings) return; st.grade4 = 1;
    const O = ['E', 'D', 'C', 'B', 'A', 'A*', 'S'], F = A.GRADE_FLOOR, now = Date.now();
    st.subjects.forEach((s) => s.topics.forEach((t) => {
      const id = t.id, x = st.ratings[id], e = A.topicNow(id, now); if (!e.rated && !(x && x.g)) return;
      const cap = A.topicCap(id), hold = (g) => (O.indexOf(g) > O.indexOf(cap) ? cap : g), was = hold((x && x.g) || A.ratingGrade(e.r)), i = Math.max(0, O.indexOf(was) - Math.min(e.days < 28 ? 0 : 1 + Math.floor((e.days - 28) / 21), O.indexOf(was))), g = O[i], up = i < O.indexOf(cap) ? O[i + 1] : null;
      const prog = up ? A.clamp((e.r - F[g]) / (F[up] - F[g]), 0, 1) : 0, on = i >= 3, y = st.ratings[id] = Object.assign({}, A.tstate(id));
      if (on) { if (y.g !== g) { y.gHist = (y.gHist || []).concat([[now, g, 'Kept when the new grades started']]).slice(-30); y.g = g; y.gAt = now; y.gSrc = y.gSrc || (y.n ? 'rating' : 'cards'); } } else { y.g = ''; }
      y.fails = 0; const next = (C.rungs(id).find((q) => gi(q.g) > gi(y.g)) || {}).g, p = on ? prog * 50 : (i + prog) / 3 * 70;
      if (next && p >= 1) { const r = make(id); if (!r.b[next]) { const b = bar(r, next), two = halves(id, next); if (two.mc) { b.w = Math.min(90, Math.round(p * 1.5)); total(id, next, b); } else setBar(id, next, b, Math.round(p)); touch(r); } }
    }));
  };
})();
