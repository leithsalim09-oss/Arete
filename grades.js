/* Topic grades: every topic is rated by grade, E to S, on the same ladder as Papers. See docs/topic-grades.md.
   - Passing a paper at a grade makes the topic that grade. A topic moves up by passing the next grade's paper.
   - An unrated topic gets its first grade from its first paper (the grade it earned) or its first lap (from the rating).
   - Two failed papers in a row at or below your grade drop the topic one grade.
   - A topic left alone slips: one grade after 4 weeks without any work on it, then one more every 3 weeks.
   The rating (Glicko, elo.js) still moves with every question. Inside a grade it is the progress bar to the next one,
   and its uncertainty is the confidence ring. */
(function () {
  const A = window.A;
  const L = A.TOPIC_LADDER = ['E', 'D', 'C', 'B', 'A', 'A*', 'S'];
  // the rating at the bottom of each grade (A.GRADES in data.js, plus S, the same as the S paper in papers.js)
  A.GRADE_FLOOR = { E: 1100, D: 1250, C: 1400, B: 1550, A: 1700, 'A*': 1900, S: 2050 };
  const gi = A.gradeIdx = (g) => L.indexOf(g);
  /* Top grade per topic (Leith, 17 Dec 2026: "if a topic doesn't need A* or S, remove those levels").
     Maths pure topics whose real Edexcel questions never go above A stop at A. The rest keep A* and S.
     Evidence: ten real 9MA0 papers and the examiner reports, see docs/difficulty-calibration.md section 4.
     Statistics, Mechanics, Comp Sci and Economics are not capped yet (no evidence). */
  const TO_A_STAR = ['1.1.0', '1.3.1', '1.3.2', '1.4.4', '1.5.5', '1.5.6', '1.5.7', '1.5.8', '1.6.6', '1.7.0', '1.7.2', '1.7.3',
    '1.7.4', '1.7.5', '1.8.2', '1.8.4', '1.8.7', '1.8.5', '1.8.6', '1.9.1', '1.10.4'];
  A.TOPIC_CAP = {};
  ['1.2.2', '1.2.3', '1.2.4', '1.2.5', '1.2.6', '1.2.7', '1.2.8', '1.2.9', '1.2.10', '1.3.3',
    '1.4.0', '1.4.1', '1.4.2', '1.4.3', '1.4.5', '1.4.6', '1.5.0', '1.5.1', '1.5.2', '1.5.3', '1.5.4', '1.6.1',
    '1.6.3', '1.6.4', '1.6.5', '1.7.1', '1.8.0', '1.8.1', '1.9.0', '1.9.2', '1.9.3', '1.9.4',
    '1.10.1', '1.10.2', '1.10.3'].forEach((c) => { A.TOPIC_CAP[c] = 'A'; });
  // 26 Dec 2026: these stop at B. No real 9MA0 question mainly on them has gone above B (indices, surds, lines and logs earn
  // their A marks inside other topics, which have those questions), so there is nothing honest to test at A.
  ['1.2.0', '1.2.1', '1.3.0', '1.6.0', '1.6.2', '1.8.3', '1.10.0'].forEach((c) => { A.TOPIC_CAP[c] = 'B'; });
  A.TOPIC_CAP_FULL = TO_A_STAR; // listed for the docs: these keep A* and S
  // the top grade a topic can reach: 'A' or 'B' for the capped Maths topics, otherwise 'S'
  A.topicCap = (id) => {
    const t = A.state && A.state.subjects && A.topic(id);
    if (!t || t.subject.id !== 'maths') return 'S';
    return A.TOPIC_CAP[String(t.topic.name).split(' ')[0]] || 'S';
  };
  const capG = (id, g) => { const c = A.topicCap(id); return gi(g) > gi(c) ? c : g; };
  A.capGrade = capG;
  // the grade a rating reads as. Never S: S is only earned by passing an S paper.
  A.ratingGrade = (r) => { const g = A.gradeFor(r); return g === 'U' ? 'E' : g; };
  A.DECAY_START = 28; A.DECAY_STEP = 21; // days
  A.gradeSlip = (days) => (days < A.DECAY_START ? 0 : 1 + Math.floor((days - A.DECAY_START) / A.DECAY_STEP));
  // how sure the rating is, 0 to 1, from its uncertainty: a brand new topic is 0, a well played one near 1
  A.confidence = (rd) => A.clamp(1 - (rd - A.MIN_RD) / (A.START_RD - A.MIN_RD), 0, 1);

  /* ---------- a topic's grade right now ---------- */
  A.topicGrade = (id, now) => {
    now = now || Date.now();
    const s = A.tstate(id);
    const mem = A.cardMemory ? A.cardMemory(id) : null;
    const e = A.topicNow(id, now); // with the topic's flashcards counted (card-ratings.js)
    if (!e.rated && !s.g) return null;
    if (!s.n) e.rd = A.START_RD * 0.8; // known from cards alone
    const cap = A.topicCap(id);
    const base = capG(id, s.g || A.ratingGrade(e.r));
    const slip = Math.min(A.gradeSlip(e.days), gi(base));
    const g = L[gi(base) - slip], next = gi(g) < gi(cap) ? L[gi(g) + 1] : null;
    const lo = A.GRADE_FLOOR[g], hi = next ? A.GRADE_FLOOR[next] : lo + 150;
    return {
      g, base, slip, next, cap, r: e.r, rd: e.rd, days: e.days, conf: A.confidence(e.rd),
      prog: next ? A.clamp((e.r - lo) / (hi - lo), 0, 1) : 1,
      ready: !!next && e.r >= hi - 40,            // the rating says the next paper is within reach
      below: e.r < lo - 60,                        // the rating has fallen under the grade: defend it with a paper
      slipIn: slip ? 0 : Math.max(0, Math.ceil(A.DECAY_START - e.days)),
      fails: s.fails || 0, cards: mem ? mem.g : '', src: s.gSrc || (s.n ? 'rating' : 'cards'), hist: s.gHist || []
    };
  };
  const setG = (s, g, src, ts, why) => {
    s.gHist = (s.gHist || []).concat([[ts, g, why]]).slice(-30);
    s.g = g; s.gSrc = src; s.gAt = ts;
  };
  // write a slip from time off into the save, so a lap after a long break starts from the slipped grade
  A.settleGrade = (id, ts) => {
    const s = A.state.ratings[id];
    if (!s || !s.g || !s.last) return;
    const slip = A.gradeSlip((ts - s.last) / A.DAY);
    if (!slip) return;
    const to = L[Math.max(0, gi(s.g) - slip)];
    if (to !== s.g) { setG(s, to, 'decay', ts, 'Slipped from ' + s.g + ' after ' + Math.round((ts - s.last) / A.DAY) + ' days without work'); s.fails = 0; }
  };
  A.firstGrade = (id, src, ts) => {
    const s = A.state.ratings[id];
    if (s && !s.g && s.n > 0) setG(s, capG(id, A.ratingGrade(A.topicNow(id, ts).r)), src, ts, 'First grade, from your first ' + (src === 'paper' ? 'paper' : 'lap'));
  };

  // after a paper: o = { rank, passed, pc (this topic's own score, 0 to 100), had (grade before the paper, or ''), ts }
  // returns what happened, for the result page: { from, to, kind: first|up|held|warn|down|try, why }
  A.paperGrade = (id, o) => {
    const s = A.state.ratings[id];
    if (!s || gi(o.rank) < 0) return null;
    const ts = o.ts || Date.now();
    if (!o.had) {
      const earned = A.paperEarned(o.rank, o.pc), g = capG(id, o.passed ? o.rank : (gi(earned) < 0 ? 'E' : earned));
      setG(s, g, 'paper', ts, 'First grade, from ' + aRank(o.rank) + ' paper'); s.fails = 0;
      return { from: '', to: g, kind: 'first', why: 'First grade, from this paper' };
    }
    const cur = o.had;
    if (o.passed) {
      s.fails = 0;
      // S is the "topic completed" tier: it needs A* first, so passing an S paper from lower clears A*
      const to = capG(id, o.rank === 'S' && gi(cur) < gi('A*') ? 'A*' : o.rank);
      if (gi(to) > gi(cur)) { setG(s, to, 'paper', ts, 'Passed ' + aRank(o.rank) + ' paper'); return { from: cur, to, kind: 'up', why: 'Passed ' + aRank(o.rank) + ' paper' }; }
      s.gAt = ts;
      return { from: cur, to: cur, kind: 'held', why: 'Grade defended' };
    }
    if (gi(o.rank) <= gi(cur)) {
      s.fails = (s.fails || 0) + 1;
      if (s.fails >= 2 && gi(cur) > 0) {
        const to = L[gi(cur) - 1]; setG(s, to, 'paper', ts, 'Failed two papers in a row at ' + cur + ' or below'); s.fails = 0;
        return { from: cur, to, kind: 'down', why: 'Two papers in a row not passed at your grade' };
      }
      return { from: cur, to: cur, kind: 'warn', why: 'Not passed at your grade. One more and it drops to ' + (L[gi(cur) - 1] || cur) };
    }
    return { from: cur, to: cur, kind: 'try', why: 'Not passed yet. Your grade stays ' + cur };
  };
  const aRank = (g) => (/^[AE]/.test(g) ? 'an ' : 'a ') + g;

  // the grade of paper to sit next on these topics: one above the lowest grade among them (C for a topic with no grade yet)
  A.nextPaperGrade = (ids) => {
    let best = null;
    (ids || []).forEach((id) => {
      const t = A.topicGrade(id), n = t ? t.next || t.g : 'C';
      if (best == null || gi(n) < gi(best)) best = n;
    });
    best = best || 'C';
    return best === 'E' ? 'D' : best;
  };

  /* ---------- readiness for an exam: how likely you are to do well on these topics at the target grade ---------- */
  // chance of a question in the middle of the target grade, against the 75% a paper pass needs, shrunk when the rating is unsure
  A.readiness = (id, target) => {
    const t = A.topicGrade(id);
    if (!t) return 0;
    const e = A.expected(t.r, A.GRADE_FLOOR[capG(id, target)] + 75);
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
    location.hash = '#/papers';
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
    return `<span class="gring${big ? ' big' : ''}" data-g="${A.esc(t.g)}" title="Grade ${A.esc(t.g)}, ${c}% sure" role="img" aria-label="Grade ${A.esc(t.g)}, ${c} percent sure"><svg viewBox="0 0 40 40" aria-hidden="true"><circle class="bg" cx="20" cy="20" r="17" pathLength="100"/><circle class="fg" cx="20" cy="20" r="17" pathLength="100" stroke-dasharray="${Math.max(2, c)} 100"/></svg><span class="rk" data-g="${A.esc(t.g)}">${A.esc(t.g)}</span></span>`;
  };
  // progress to the next grade
  A.gradeBar = (t) => {
    if (!t) return '';
    const pct = Math.round(t.prog * 100);
    const label = t.next ? (t.ready ? 'Ready for ' + t.next : pct + '% to ' + t.next) : 'Top grade';
    return `<span class="gbar" title="${A.esc(label)}"><span class="bar"><i data-g="${A.esc(t.next || t.g)}" style="width:${pct}%"></i></span><span class="mono">${A.esc(label.toUpperCase())}</span></span>`;
  };
  // one line on what to do with a topic
  A.gradeTip = (t) => {
    if (!t) return 'No grade yet. Your first paper or lap sets it, or 3 of its cards.';
    if (t.src === 'cards') return 'This grade is from your flashcards alone. A paper or lap makes it surer, and cards stop at A.';
    if (t.slip) return 'Slipped from ' + t.base + ' to ' + t.g + ' after ' + Math.round(t.days) + ' days untouched. Pass ' + aRank(t.next || t.g) + ' paper to climb back.';
    if (t.below) return 'Your rating has fallen under ' + t.g + '. Sit ' + aRank(t.g) + ' paper to defend it.';
    if (t.fails) return 'One paper not passed at ' + t.g + '. Another drops it to ' + (L[gi(t.g) - 1] || t.g) + '.';
    if (!t.next) return t.g === 'S' ? 'S: topic completed. Keep it warm.' : t.g + ' is the top grade for this topic: real papers never ask harder. Topic completed, keep it warm.';
    if (t.slipIn && t.slipIn <= 7) return 'Slips to ' + (L[gi(t.g) - 1] || t.g) + ' in ' + t.slipIn + (t.slipIn === 1 ? ' day' : ' days') + ' without work.';
    return t.ready ? 'Ready for ' + aRank(t.next) + ' paper. Pass it to move up.' : 'Pass ' + aRank(t.next) + ' paper to move up.';
  };

  /* ---------- upgrades to saved data (run once each, see docs/data-format.md) ---------- */
  // Dec 2026: the December assessment on 10 Dec 2026, with its topics, so its countdown works from the start.
  const DEC_TEST = '2026-12-10';
  const DEC_CODES = ['1.7.3', '1.7.4', '1.4.0', '1.4.6', '1.4.1', '1.4.2', '1.4.3', '1.4.4', '1.4.5', '1.8.4', '2.4.1'];
  A.upgradeGrades = (st) => {
    let changed = false;
    // every topic you have started gets a grade: the highest paper you passed on it, otherwise the grade its rating reads as
    if (!st.gradeSeed1) {
      st.gradeSeed1 = 1; changed = true;
      const passed = {};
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
