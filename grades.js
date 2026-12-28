/* Topic grades: B, A, A* and S. See docs/topic-grades.md.
   - A topic starts out working towards B. Short rounds fill the bar to the next grade, and pole on the claim lap wins it (climb.js).
   - A grade left alone for 4 weeks has to be defended. Two defend laps missed and it drops one.
   - There is no C, D or E (Leith, 26 Dec 2026). A topic with no grade yet has g: ''.
   The rating (Glicko, elo.js) still moves with every question. It picks questions and says how ready you are; it never gives a grade. */
(function () {
  const A = window.A;
  const L = A.TOPIC_LADDER = ['B', 'A', 'A*', 'S'];
  // the rating at the bottom of each grade (A.GRADES in data.js, plus S, the same as the S paper in papers.js). The ones under B are only for sums
  A.GRADE_FLOOR = { E: 1100, D: 1250, C: 1400, B: 1550, A: 1700, 'A*': 1900, S: 2050 };
  const gi = A.gradeIdx = (g) => L.indexOf(g);
  /* Top grade per topic (Leith, 17 Dec 2026: "if a topic doesn't need A* or S, remove those levels").
     Maths pure topics whose real Edexcel questions never go above A stop at A. The rest keep A* and S.
     Evidence: ten real 9MA0 papers and the examiner reports, see docs/difficulty-calibration.md section 4.
     Statistics and Mechanics: every real Paper 3 from 2018 to 2025, see docs/paper3-guide.md. Economics is not capped (no evidence). */
  const TO_A_STAR = ['1.1.0', '1.2.6', '1.3.1', '1.3.2', '1.4.4', '1.5.5', '1.5.6', '1.5.7', '1.5.8', '1.6.6', '1.7.0', '1.7.2', '1.7.3',
    '1.7.4', '1.7.5', '1.8.2', '1.8.4', '1.8.7', '1.8.5', '1.8.6', '1.9.1', '1.10.4'];
  A.TOPIC_CAP = {};
  ['1.2.2', '1.2.3', '1.2.4', '1.2.5', '1.2.7', '1.2.8', '1.2.9', '1.2.10', '1.3.3',
    '1.4.0', '1.4.1', '1.4.2', '1.4.3', '1.4.5', '1.4.6', '1.5.0', '1.5.1', '1.5.2', '1.5.3', '1.5.4', '1.6.1',
    '1.6.3', '1.6.4', '1.6.5', '1.7.1', '1.8.0', '1.8.1', '1.9.0', '1.9.2', '1.9.3', '1.9.4',
    '1.10.1', '1.10.2', '1.10.3'].forEach((c) => { A.TOPIC_CAP[c] = 'A'; });
  // 26 Dec 2026: these stop at B. No real 9MA0 question mainly on them has gone above B (indices, surds, lines and logs earn
  // their A marks inside other topics, which have those questions), so there is nothing honest to test at A.
  ['1.2.0', '1.2.1', '1.3.0', '1.6.0', '1.6.2', '1.8.3', '1.10.0'].forEach((c) => { A.TOPIC_CAP[c] = 'B'; });
  // 26 Dec 2026, from the real Paper 3s: how high a question mainly on each Statistics or Mechanics topic has gone
  ['2.2.0', '2.2.1', '2.2.2', '2.2.3', '2.3.0', '2.4.0', '2.4.2', '2.5.1', '2.5.2', '3.7.1', '3.7.2', '3.8.1', '3.8.4'].forEach((c) => { A.TOPIC_CAP[c] = 'A'; });
  ['2.1.0', '2.5.0', '3.6.0', '3.7.0', '3.8.0', '3.8.2'].forEach((c) => { A.TOPIC_CAP[c] = 'B'; });
  A.TOPIC_CAP_FULL = TO_A_STAR; // listed for the docs: these keep A* and S
  // Comp Sci (docs/cs-bank.md, "How high the real exam goes"): Boolean logic has never been a hard item, 52 to 82% every year
  A.TOPIC_CAP_CS = { 'Boolean logic': 'A' };
  // the top grade a topic can reach: 'A' or 'B' for the capped Maths topics, otherwise 'S'
  A.topicCap = (id) => {
    const t = A.state && A.state.subjects && A.topic(id);
    if (t && t.subject.id === 'cs') return A.TOPIC_CAP_CS[t.topic.name] || 'S';
    if (!t || t.subject.id !== 'maths') return 'S';
    return A.TOPIC_CAP[String(t.topic.name).split(' ')[0]] || 'S';
  };
  const capG = (id, g) => { const c = A.topicCap(id); return gi(g) > gi(c) ? c : g; };
  A.capGrade = capG;
  // a grade as it is shown: anything under B is no grade
  A.shownGrade = (g) => (gi(g) < 0 ? '' : g);
  // the grade a rating reads as. Never S: S is only earned by passing an S paper.
  A.ratingGrade = (r) => { const g = A.gradeFor(r); return g === 'U' ? 'E' : g; };
  // where a topic is from 0 to 5 for sums (what to revise next, marks still to win): 3 is B, 4 is A, 5 is A*. Under B it goes by the rating
  A.topicLevel = (t) => {
    if (!t) return 0;
    const F = [1100, 1250, 1400, 1550, 1700, 1900]; let i = 0; while (i < 5 && t.r >= F[i + 1]) i++;
    const byRating = i < 5 ? i + A.clamp((t.r - F[i]) / (F[i + 1] - F[i]), 0, 1) : 5;
    return Math.max(byRating, t.g ? 3 + gi(t.g) + t.prog * 0.99 : 0);
  };
  // how sure the rating is, 0 to 1, from its uncertainty: a brand new topic is 0, a well played one near 1
  A.confidence = (rd) => A.clamp(1 - (rd - A.MIN_RD) / (A.START_RD - A.MIN_RD), 0, 1);

  /* ---------- a topic's grade right now ---------- */
  // g: the grade it holds, or '' while it is working towards its first. next: the grade being climbed. prog: how full its bar is.
  // ready: it can be claimed now. due: it has to be defended. climb: the details (climb.js C.look)
  A.topicGrade = (id, now) => {
    now = now || Date.now(); A.climb.migrate();
    const s = A.tstate(id), e = A.topicNow(id, now), rec = A.climb.rec(id); // e: with the topic's flashcards counted (card-ratings.js)
    if (!e.rated && !s.g && !rec) return null;
    if (!s.n) e.rd = A.START_RD * 0.8; // known from cards alone
    const mem = A.cardMemory ? A.cardMemory(id) : null, cap = A.topicCap(id), g = A.shownGrade(capG(id, s.g || '')), c = A.climb.look(id, g, e.days);
    return {
      g, next: c.next, cap, r: e.r, rd: e.rd, days: e.days, conf: A.confidence(e.rd), prog: c.p / 100, ready: c.ready, due: c.due, climb: c,
      slipIn: !g || c.due ? null : Math.max(0, Math.ceil(A.climb.SET.IDLE - e.days)), // days until it has to be defended
      fails: ((rec || {}).df || {}).n || 0, cards: mem ? mem.g : '', src: s.gSrc || (s.n ? 'rating' : 'cards'), hist: s.gHist || []
    };
  };
  A.setGrade = (id, g, src, ts, why) => {
    const s = A.state.ratings[id] = A.state.ratings[id] || A.tstate(id);
    s.gHist = (s.gHist || []).concat([[ts, g, why]]).slice(-30);
    s.g = g; s.gSrc = src; s.gAt = ts;
  };
  // called before any work on a topic is saved: a defend lap that was already owed stays owed
  A.settleGrade = (id, ts) => { A.climb.migrate(); A.climb.settle(id, ts); };

  // the grade of paper to sit next on these topics: the lowest one being climbed among them. A paper on topics at different
  // grades sets each topic at its own (A.paperPlan)
  A.nextPaperGrade = (ids) => {
    let best = null;
    (ids || []).forEach((id) => { const t = A.topicGrade(id), n = t ? t.next || t.g || 'B' : 'B'; if (best == null || gi(n) < gi(best)) best = n; });
    return best || 'B';
  };

  /* ---------- readiness for an exam: how likely you are to do well on these topics at the target grade ---------- */
  // chance of a question in the middle of the target grade, against the 75% a paper pass needs, shrunk when the rating is unsure
  A.readiness = (id, target) => {
    const t = A.topicGrade(id);
    if (!t) return 0;
    const e = A.expected(t.r, (A.GRADE_FLOOR[capG(id, target)] || A.GRADE_FLOOR.B) + 75);
    return A.clamp(Math.min(1, e / 0.75) * (0.7 + 0.3 * t.conf), 0, 1);
  };

  /* ---------- the weakest topics ---------- */
  // rated topics of a subject, weakest first: lowest grade, then lowest rating inside it
  A.weakest = (subjectId, n, withPapers) => {
    const s = A.subject(subjectId); if (!s) return [];
    const have = {};
    if (withPapers && A.paperPool) A.paperPool({ subjectId }).forEach((q) => { have[q.topicId] = 1; });
    return s.topics.map((t) => ({ t, g: A.topicGrade(t.id) })).filter((z) => z.g && (!withPapers || have[z.t.id]))
      .sort((a, b) => gi(a.g.g) - gi(b.g.g) || a.g.r - b.g.r).slice(0, n || 3);
  };

  // open Papers with these topics picked: grade "next" (one above the lowest), or a grade letter, or "mine"
  A.acts.gPaper = (el) => {
    const ids = String(el.dataset.ids || '').split(',').filter(Boolean);
    if (!ids.length) return;
    const pick = { subject: el.dataset.s, topics: ids, sub: '', source: '', marks: Number(el.dataset.m) || 50, grade: el.dataset.g || 'next' };
    A.ui.psel = pick;
    try { localStorage.setItem('arete.paperPick', JSON.stringify(pick)); } catch (e) { /* blocked */ }
    location.hash = '#/papers/list';
  };

  /* ---------- sub-topic strength, from the last score on every question you have done ---------- */
  A.subStats = (topicId) => {
    const t = A.topic(topicId), names = (t && A.subtopicsFor && A.subtopicsFor(t.topic.name)) || [];
    const g = {};
    A.state.questions.filter((q) => q.topicId === topicId && !q.partOf).forEach((q) => {
      const k = q.subtopic || 'Other', x = g[k] = g[k] || { name: k, total: 0, seen: 0, got: 0, marks: 0 };
      x.total++;
      if (q.lastSeen && q.lastScore != null) { const m = A.qMarks ? A.qMarks(q) : 1; x.seen++; x.got += q.lastScore * m; x.marks += m; }
    });
    const order = names.concat(Object.keys(g).filter((k) => names.indexOf(k) < 0).sort());
    return order.filter((k) => g[k]).map((k) => Object.assign(g[k], { pct: g[k].marks ? g[k].got / g[k].marks : null }));
  };

  /* ---------- drawing ---------- */
  // the grade badge inside a ring that fills with confidence
  A.gradeRing = (t, big) => {
    if (!t) return `<span class="gring${big ? ' big' : ''} none" title="No grade yet"><svg viewBox="0 0 40 40" aria-hidden="true"><circle class="bg" cx="20" cy="20" r="17" pathLength="100"/></svg><span class="rk" data-g="">--</span></span>`;
    const c = Math.round(t.conf * 100);
    return `<span class="gring${big ? ' big' : ''}" data-g="${A.esc(t.g)}" title="${t.g ? 'Grade ' + A.esc(t.g) : 'Working towards ' + A.esc(t.next || 'B')}" role="img" aria-label="${t.g ? 'Grade ' + A.esc(t.g) : 'Working towards ' + A.esc(t.next || 'B')}"><svg viewBox="0 0 40 40" aria-hidden="true"><circle class="bg" cx="20" cy="20" r="17" pathLength="100"/><circle class="fg" cx="20" cy="20" r="17" pathLength="100" stroke-dasharray="${Math.max(2, c)} 100"/></svg><span class="rk" data-g="${A.esc(t.g)}">${A.esc(t.g) || '--'}</span></span>`;
  };
  // progress to the next grade
  A.gradeBar = (t) => {
    if (!t) return '';
    const pct = Math.round(t.prog * 100);
    const label = t.next ? (t.due ? 'Defend ' + t.g : t.ready ? 'Claim ' + t.next : pct + '% to ' + t.next) : 'Top grade';
    return `<span class="gbar" title="${A.esc(label)}"><span class="bar"><i data-g="${A.esc(t.next || t.g)}" style="width:${pct}%"></i></span><span class="mono">${A.esc(label.toUpperCase())}</span></span>`;
  };
  // one line on what to do with a topic
  A.gradeTip = (t) => (t ? (t.g ? '' : `Working towards ${t.next || 'B'}. `) + A.climb.say(t) : 'Not started. A round on it starts the bar to B.');

  /* ---------- upgrades to saved data (run once each, see docs/data-format.md) ---------- */
  // Dec 2026: the December assessment on 10 Dec 2026, with its topics, so its countdown works from the start.
  const DEC_TEST = '2026-12-10';
  const DEC_CODES = ['1.7.3', '1.7.4', '1.4.0', '1.4.6', '1.4.1', '1.4.2', '1.4.3', '1.4.4', '1.4.5', '1.8.4', '2.4.1'];
  A.upgradeGrades = (st) => {
    let changed = false;
    // every topic you have started gets a grade: the highest paper you passed on it, otherwise the grade its rating reads as
    if (!st.gradeSeed1) {
      st.gradeSeed1 = 1; changed = true;
      const passed = {}, setG = (s, g, src, ts, why) => { s.gHist = (s.gHist || []).concat([[ts, g, why]]).slice(-30); s.g = g; s.gSrc = src; s.gAt = ts; };
      (st.papers || []).forEach((p) => { if (!p.passed || gi(p.rank) < 0) return; (p.topicIds && p.topicIds.length ? p.topicIds : [p.topicId]).forEach((id) => { if (!passed[id] || gi(p.rank) > gi(passed[id])) passed[id] = p.rank; }); });
      Object.keys(st.ratings || {}).forEach((id) => {
        const s = st.ratings[id];
        if (!s || s.g || !(s.n > 0)) return;
        const g = capG(id, passed[id] ? (passed[id] === 'S' ? 'A*' : passed[id]) : A.ratingGrade(A.eff(s, Date.now()).r));
        setG(s, g, passed[id] ? 'paper' : 'rating', Date.now(), passed[id] ? 'From the papers you have passed' : 'From your rating when grades started');
      });
    }
    if (!st.decTest1) {
      st.decTest1 = 1; changed = true;
      const maths = (st.subjects || []).find((s) => s.id === 'maths');
      if (maths && A.dayKey(Date.now()) <= DEC_TEST) {
        const ids = DEC_CODES.map((c) => maths.topics.find((t) => t.name.split(' ')[0] === c)).filter(Boolean).map((t) => t.id);
        st.exams = st.exams || [];
        const ex = st.exams.find((e) => e.subjectId === 'maths' && e.date === DEC_TEST);
        if (ex) { if (!ex.topicIds || !ex.topicIds.length) ex.topicIds = ids; ex.test = true; }
        else st.exams.push({ id: A.uid(), subjectId: 'maths', name: 'December assessment', date: DEC_TEST, test: true, topicIds: ids });
      }
    }
    return changed;
  };
})();
