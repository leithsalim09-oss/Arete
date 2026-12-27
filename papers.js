/* Papers: pick one topic, several, or whole chapters, at a grade, and sit a paper built from the question bank, laid out like a real exam paper.
   Marks per question, a total, a timer, the mark scheme at the end, then you tick your marks and it is scored.
   It reads the same bank as Qualifying (written exam questions only) and marks the same way. See docs/topic-papers.md. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const SAVE_KEY = 'arete.paper'; // the paper you are sitting, so a reload or a closed tab does not lose it

  // minutes per mark, from the real papers: Edexcel Maths 100 marks in 2 hours, AQA Economics 80 marks in 2 hours,
  // Eduqas Computer Science 100 marks in 2 hours 45
  A.PAPER_PACE = { maths: 1.2, econ: 1.5, cs: 1.65 };
  A.PAPER_SIZES = [25, 50, 75, 100];
  const pace = (sid) => A.PAPER_PACE[sid] || 1.2;
  const factor = () => 1 + (Number((A.state.prefs || {}).extra) || 0) / 100;
  const rowMarks = (r) => A.qx.rowMarks(r);
  const partMarks = (p) => p.scheme.reduce((a, r) => a + (/^ALT\b/i.test(r[0] || '') ? 0 : rowMarks(r)), 0);
  const plural = (n, w) => n + ' ' + w + (n === 1 ? '' : 's');
  const clock = (ms) => { const neg = ms < 0, s = Math.floor(Math.abs(ms) / 1000), h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), x = s % 60; return (neg ? '+' : '') + (h ? h + ':' + (m < 10 ? '0' : '') : '') + m + ':' + (x < 10 ? '0' : '') + x; };
  const mins = (ms) => Math.round(ms / 60000);

  /* ---------- which questions can go in a paper ---------- */
  // Exam style written questions only (types exam and self, see A.styleOf), and in Economics the AQA multiple choice as well.
  // Skill drills and trace tables stay in Qualifying.
  // f.topicIds (several topics) or f.topicId (one). sub and source only apply to a one-topic paper.
  const tidsOf = (f) => (f.topicIds && f.topicIds.length ? f.topicIds : f.topicId ? [f.topicId] : []);
  A.paperPool = (f) => {
    // a Test area shape (test.js): written maths questions of that shape, Skill and Exam style alike
    if (f.shape && A.testShapes) { const sh = A.testShapes.get(f.shape); return A.state.questions.filter((q) => q.subjectId === 'maths' && A.fmtOf(q) === 'exam' && q.type !== 'trace' && sh.match(q)); }
    const ids = tidsOf(f), one = ids.length === 1;
    // Economics papers take multiple choice too: 30 of the 80 marks on AQA Paper 3 (docs/exam-sheet.md). noMcq: a mock with none (mocks.js)
    // kind (Economics practice): 'mcq' for multiple choice only, or 9, 15 or 25 for questions of exactly that many marks,
    // the parts of longer questions included (store.js partQuestions)
    const k = f.kind;
    return A.qPool({ subjectId: f.subjectId, topicId: one ? ids[0] : '', sub: one ? f.sub : '', fmt: f.subjectId === 'econ' ? '' : 'exam', style: k === 'mcq' ? '' : 'exam', parts: !!k && k !== 'mcq' })
      .filter((q) => !f.done || A.parts.ok(q)) // done: only the parts of a half revised topic that are done (parts.js)
      .filter((q) => (!k || (k === 'mcq' ? q.type === 'mcq' : q.type !== 'mcq' && A.qMarks(q) === +k)))
      .filter((q) => q.type !== 'trace' && !(f.noMcq && q.type === 'mcq') && (one || !ids.length || ids.indexOf(q.topicId) >= 0) && (!one || !f.source || (q.source || '') === f.source));
  };
  A.paperSources = (subjectId, topicId) => {
    const c = {};
    A.paperPool({ subjectId, topicId }).forEach((q) => { if (q.source) c[q.source] = (c[q.source] || 0) + 1; });
    return Object.keys(c).sort().map((k) => [k, c[k]]);
  };

  /* ---------- paper grades ---------- */
  // A paper is set at a grade (its "rank"). Questions are picked by their rating on the same scale as A.GRADES.
  // S is the "topic completed" paper (Leith, 8 Dec 2026): top-end real exam questions on every sub-topic, never harder
  // than the exam. The bank has no S questions (dropped 17 Dec, A* is the top question rank), so an S paper is built from
  // the pick's A* questions, hardest first, with every sub-topic in it (see sFill in A.paperPlan). Pass mark 85%.
  A.PAPER_GRADES = ['S', 'A*', 'A', 'B'];
  const GRADE_R = { S: 2050, 'A*': 1900, A: 1700, B: 1550 };
  const LADDER = ['S', 'A*', 'A', 'B', '']; // under B is no grade
  A.rankOf = (r) => A.shownGrade(A.gradeFor(r)) || 'B'; // the grade a paper of this rating is set at. The easiest is B
  A.passMark = (g) => (g === 'S' ? 85 : 75);
  // A paper never asks a question above the grade it is for (Leith, 27 Dec 2026). TOP is the rating where the next grade starts.
  const TOP = { B: 1700, A: 1900, 'A*': 2250 }, OPEN = 125;
  // the ladder of a paper for grade g: openers from just under the grade, then the core and the differentiators, both at the grade
  const SHARES = [0.2, 0.55, 0.25];
  const stepOf = (g, r) => (r < GRADE_R[g] - OPEN || r >= TOP[g] ? -1 : r < GRADE_R[g] ? 0 : r < GRADE_R[g] + 90 ? 1 : 2);
  // "Next up": the grade each topic is climbing to. S has a paper of its own (sFill), so beside other topics it counts as A*
  const nextGoal = (id) => { const g = A.nextPaperGrade([id]); return g === 'S' ? 'A*' : g; };
  // the grade of a paper whose topics are at different ones: the average of theirs, by marks
  A.nextRank = (qs) => { const up = ['B', 'A', 'A*']; let n = 0, w = 0; qs.forEach((q) => { const m = A.qMarks(q); n += up.indexOf(nextGoal(q.topicId)) * m; w += m; }); return w ? up[Math.round(n / w)] : ''; };
  // is this question at or under the grade its topic is climbing to?
  A.inReach = (q) => A.qRating(q) < TOP[nextGoal(q.topicId)];
  // Built-in pack questions come in families: one template with different numbers (q.tpl, tools/bankgen). Two of a
  // family read as the same question, so a paper takes at most one from each family when the bank allows, and a family
  // seen in a recent paper waits, like the question itself.
  const famOf = (q) => (q.tpl ? (q.pack || '') + ':' + q.tpl : 'q:' + q.id);
  A.paperFamily = famOf;
  const FAM_MAX = 2;
  // multiple choice is at most this share of an Economics paper's marks while written questions are left (Paper 3: 30 of 80)
  A.MCQ_SHARE = 0.375;
  const RECENT_DAYS = 14;
  // the grade a score earns on a paper of grade g: the pass mark gives g, every 15% below it drops one grade
  A.paperEarned = (g, pc) => {
    const i = LADDER.indexOf(g); if (i < 0) return '';
    const pass = A.passMark(g), steps = pc >= pass ? 0 : Math.min(4, 1 + Math.floor((pass - pc - 0.0001) / 15));
    return LADDER[Math.min(LADDER.length - 1, i + steps)];
  };
  A.rankBadge = (g, extra) => (A.shownGrade(g) ? `<span class="rk" data-g="${esc(g)}"${extra || ''}>${esc(g)}</span>` : '');
  // the rating a "My level" paper is set at: the average current rating of the topics in it
  const myR = (ids) => { const v = ids.map((id) => A.topicNow(id).r); return v.length ? v.reduce((a, b) => a + b, 0) / v.length : 1500; };

  // topics take turns, and inside each topic its sub-topics take turns, so a mixed paper covers everything picked
  const rota = (lists) => { const out = []; for (let i = 0; out.length < lists.reduce((a, l) => a + l.length, 0); i++) lists.forEach((l) => { if (l[i]) out.push(l[i]); }); return out; };
  const mixOrder = (order) => {
    const byT = {}, tk = [];
    order.forEach((q) => { const t = q.topicId; if (!byT[t]) { byT[t] = { k: [], g: {} }; tk.push(t); } const s = q.subtopic || '', x = byT[t]; if (!x.g[s]) { x.g[s] = []; x.k.push(s); } x.g[s].push(q); });
    return rota(tk.map((t) => rota(byT[t].k.map((s) => byT[t].g[s]))));
  };

  // Build a paper of about `marks` marks. Questions that are ready (not resting after Qualifying), and ones that have
  // not been in a paper for longest, go first. With a grade, each part of the ladder is filled from questions rated
  // in its window; if the bank is short there, easier questions fill the gap, never harder ones, and the plan says how
  // many marks are really at the grade. Finished papers run easiest to hardest.
  A.paperPlan = (f) => {
    // "next": every topic at the grade it is climbing to (see grades.js), the paper that moves a topic up. Topics at different
    // grades each keep their own, so a topic working towards B never gets an A question because another one is at A.
    const ids = tidsOf(f), split = f.grade === 'next' && ids.some((id) => A.nextPaperGrade([id]) !== A.nextPaperGrade([ids[0]]));
    const g = f.grade === 'next' && !split ? A.nextPaperGrade(ids) : f.grade || 'any';
    const goals = {}, goalOf = (q) => goals[q.topicId] || (goals[q.topicId] = g === 'next' ? nextGoal(q.topicId) : g === 'mine' ? A.rankOf(A.topicNow(q.topicId).r) : g);
    const graded = g === 'next' || g === 'mine' || !!TOP[g];
    let pool = A.paperPool(f);
    if (g === 'S') pool = pool.filter((q) => A.qRating(q) < 2250); // beyond-spec stretch questions never go in an S paper
    const count = pool.length, have = pool.reduce((a, q) => a + A.qMarks(q), 0), target = f.marks, slack = f.kind === 'mcq' ? 0 : 1; // one mark each, so a set of 10 can be exactly 10
    if (graded) pool = pool.filter((q) => A.qRating(q) < TOP[goalOf(q)]);
    // a question, or another of its family, set in a paper in the last 30 days goes to the back of the queue, the most recent last
    const famAt = {}; pool.forEach((q) => { const f = famOf(q); if ((q.paperAt || 0) > (famAt[f] || 0)) famAt[f] = q.paperAt; });
    const seenK = (q) => { const t = Math.max(q.paperAt || 0, famAt[famOf(q)] || 0); return t ? 3000 - Math.min(30, (Date.now() - t) / 86400000) * 100 + (q.paperAt ? 500 : 0) : 0; };
    const order = pool.map((q) => ({ q, k: A.qx.notReady(q) + seenK(q) + Math.random() * 400 })).sort((a, b) => a.k - b.k).map((z) => z.q);
    // a question you sat in a paper in the last RECENT_DAYS is only used once every fresh question that fits has gone,
    // even if it sits right at the grade: a thin grade window must not hand back the same paper every time
    const recent = (q) => q.paperAt && Date.now() - q.paperAt < RECENT_DAYS * 86400000;
    const mixed = mixOrder(order);
    const step = (q) => stepOf(goalOf(q), A.qRating(q)), inGrade = (q) => (graded ? step(q) >= 0 : g !== 'S' || A.qRating(q) >= GRADE_R['A*']);
    // how far under its grade a question is, in bands of 100. 0 is at the grade
    const under = (q) => (graded ? Math.max(0, Math.ceil((GRADE_R[goalOf(q)] - A.qRating(q)) / 100)) : 0);
    const chosen = [], used = new Set(), fams = {}; let total = 0, upTo = 0, mcqM = 0;
    const take = (q) => { chosen.push(q); used.add(q); fams[famOf(q)] = (fams[famOf(q)] || 0) + 1; total += A.qMarks(q); if (q.type === 'mcq') mcqM += A.qMarks(q); };
    // an Economics paper keeps multiple choice to its Paper 3 share until the written questions run out (capOn false)
    let capOn = g !== 'S' && pool.some((q) => q.type === 'mcq') && pool.some((q) => q.type !== 'mcq');
    const mcqCap = Math.max(1, Math.round(target * A.MCQ_SHARE));
    // never more than FAM_MAX of one family: past that the paper is shorter, and the page says the bank is thin
    const free = (q, rep) => !used.has(q) && (fams[famOf(q)] || 0) < (rep ? FAM_MAX : 1) && (!capOn || q.type !== 'mcq' || mcqM + A.qMarks(q) <= mcqCap);
    const fresh = (q, rep) => free(q, rep) && !recent(q);
    // Every fresh question left is too long for the last few marks: change one already in for a longer fresh one of about the
    // same difficulty, rather than bring back a question you have just sat. ok(out, in) can rule a swap out.
    const swapUp = (ok) => {
      const gap = target - total; if (gap <= slack) return;
      let best = null;
      chosen.forEach((c) => mixed.forEach((z) => {
        if (used.has(z) || recent(z) || recent(c) || (z.type === 'mcq') !== (c.type === 'mcq')) return;
        const add = A.qMarks(z) - A.qMarks(c), off = Math.abs(gap - add), dr = Math.abs(A.qRating(z) - A.qRating(c));
        if (add <= 0 || add > gap + 2 || off >= gap || dr > 100 || (fams[famOf(z)] || 0) - (famOf(z) === famOf(c) ? 1 : 0) > 0 || !ok(c, z)) return;
        const cost = off * 100 + dr; if (!best || cost < best.cost) best = { c, z, cost };
      }));
      if (!best) return;
      chosen.splice(chosen.indexOf(best.c), 1); used.delete(best.c); fams[famOf(best.c)] -= 1; total -= A.qMarks(best.c); if (best.c.type === 'mcq') mcqM -= A.qMarks(best.c);
      take(best.z);
    };
    // a paper this close to its length is left alone rather than topped up with a question sat in the last RECENT_DAYS
    const near = slack ? Math.max(1, Math.min(3, Math.floor(target * 0.1))) : 0;
    let sCover = null;
    // a drill of one Economics kind (9, 15, 25) is a single question, so it comes from the grade picked, not from the
    // ladder around it. Once every one at the grade was sat recently, the usual filling below takes over.
    if (f.kind && f.kind !== 'mcq' && graded) mixed.forEach((q) => { if (total < target - slack && fresh(q, true) && A.gradeFor(A.qRating(q)) === goalOf(q) && total + A.qMarks(q) <= target + 2) take(q); });
    if (g === 'S') sCover = sFill();
    // each part of the ladder first takes one question per family; only if the window runs dry does a second of a family go in
    else [false, true].forEach((rep) => {
      upTo = 0;
      (graded ? SHARES : [1]).forEach((share, i) => {
        upTo += target * share;
        mixed.forEach((q) => { if (!fresh(q, rep)) return; const m = A.qMarks(q); if ((!graded || step(q) === i) && total < upTo - slack && total + m <= upTo + 2) take(q); });
      });
    });
    // still short: the rest of the questions at the grade, then the nearest easier ones, new families first. Questions not
    // sat recently all come before recent ones, and inside 100-point bands of distance the order rotates (mixed is
    // shuffled and puts the longest unseen first), so the same few nearest questions are not picked every time.
    const nearest = () => {
      const cand = mixed.map((q, i) => ({ q, i, t: recent(q) ? 1 : 0, b: under(q) })).sort((a, b) => a.t - b.t || a.b - b.b || a.i - b.i);
      const fill = (t) => [true, false].forEach((at) => [false, true].forEach((rep) => cand.forEach((z) => { const m = A.qMarks(z.q); if (z.t === t && !z.b === at && free(z.q, rep) && total < target - slack && total + m <= target + 2) take(z.q); })));
      fill(0); swapUp(() => true);
      if (total < target - near) fill(1);
    };
    if (!sCover && total < target - slack) nearest();
    // the written questions ran out: multiple choice fills the rest rather than leave the paper short
    if (!sCover && total < target - slack && capOn) { capOn = false; nearest(); }
    // still well short, because the questions left are long: add the shortest one that is left
    if (!sCover && total < target * 0.85) {
      const left = mixed.filter((q) => free(q, true)).sort((a, b) => (recent(a) ? 1 : 0) - (recent(b) ? 1 : 0) || A.qMarks(a) - A.qMarks(b))[0];
      if (left && (!total || total + A.qMarks(left) - target <= target - total)) take(left); // never further over than it was under
    }
    // The S paper. Every sub-topic of every topic in the pick gets a question first: its hardest A* question (the top
    // rating band, rotating inside it, ones sat in the last RECENT_DAYS last). A sub-topic with no A* question gives its
    // hardest question instead, and the plan names it. Then the sub-topics take turns adding A* questions up to the
    // length asked. It never pads with easier questions: if the bank is short of A* marks, the paper is shorter.
    // Topics capped at A (A.topicCap) have no S, so in a mixed pick only the uncapped ones must be covered.
    function sFill() {
      const isTop = (q) => A.qRating(q) >= GRADE_R['A*'], one = ids.length === 1;
      const pos = new Map(mixed.map((q, i) => [q, i]));
      const best = (a, b) => (recent(a) ? 1 : 0) - (recent(b) ? 1 : 0) || Math.floor(A.qRating(b) / 50) - Math.floor(A.qRating(a) / 50) || pos.get(a) - pos.get(b);
      const all = ids.length ? ids : pool.map((q) => q.topicId).filter((x, i, a) => a.indexOf(x) === i);
      const full = all.filter((id) => A.topicCap(id) === 'S'), tids = full.length ? full : all;
      const groups = [];
      tids.forEach((id) => {
        const t = A.topic(id), inPool = pool.filter((q) => q.topicId === id);
        const named = (t && f.subjectId === 'maths' && A.subtopicsFor(t.topic.name)) || [];
        let subs = named.concat(inPool.map((q) => q.subtopic || '')).filter((x, i, a) => a.indexOf(x) === i);
        if (one && f.sub) subs = [f.sub];
        subs.forEach((sub) => {
          const qs = inPool.filter((q) => (q.subtopic || '') === sub), top = qs.filter(isTop).sort(best);
          groups.push({ label: (tids.length > 1 && t ? t.topic.name.split(' ')[0] + ' ' : '') + (sub || 'Other'), top, rest: qs.filter((q) => !isTop(q)).sort(best) });
        });
      });
      const missing = [], none = [];
      // one Economics question of a kind (9, 15, 25) is one question, not one per sub-topic: the hardest group first
      const single = f.kind && f.kind !== 'mcq';
      if (single) groups.sort((x, y) => (y.top.length ? 1 : 0) - (x.top.length ? 1 : 0) || Math.random() - 0.5);
      groups.forEach((gr) => { gr.list = gr.top.length ? gr.top : gr.rest; if (!gr.list.length) none.push(gr.label); });
      const live = groups.filter((gr) => gr.list.length), unsat = (gr) => gr.list.filter((q) => !recent(q));
      const least = (gr) => Math.min.apply(null, (unsat(gr).length ? unsat(gr) : gr.list).map((q) => A.qMarks(q)));
      // Can every sub-topic have a question not sat in the last 14 days, inside the length asked? If so, each pick leaves room for the ones still to come.
      // If not (some Economics and Comp Sci topics have twenty), the paper keeps its length: the sub-topics sat longest ago
      // go first, and the rest wait for the next S paper.
      const spare = { m: live.reduce((a, gr) => a + least(gr), 0) }, whole = !single && spare.m <= target + 2 && live.every((gr) => unsat(gr).length);
      if (!whole && !single) {
        const at = new Map(live.map((gr) => [gr, [gr.top.length ? 0 : 1, Math.max.apply(null, gr.list.map((q) => q.paperAt || 0)), Math.random()]]));
        live.sort((x, y) => { const a = at.get(x), b = at.get(y); return a[0] - b[0] || a[1] - b[1] || a[2] - b[2]; });
      }
      let later = 0;
      // A sub-topic whose questions were all sat in the last 14 days waits, and other sub-topics' fresh A* questions
      // fill the space. It comes back only when nothing fresh is left.
      const cover = (again) => live.forEach((gr) => {
        if (single && chosen.length) return;
        if (whole) spare.m -= least(gr);
        const room = target + 2 - total - (whole ? spare.m : 0), fits = (z, rep) => free(z, rep) && A.qMarks(z) <= room;
        const q = gr.list.find((z) => fits(z, false) && !recent(z)) || gr.list.find((z) => fits(z, true) && !recent(z)) || (again && gr.list.find((z) => fits(z, true)));
        if (!q) { later++; return; }
        if (!gr.top.length) missing.push(gr.label);
        take(q);
      });
      cover(whole || single);
      if (!chosen.length) { later = 0; missing.length = 0; cover(true); }
      // every question here is longer than the length asked: the shortest one is the paper
      if (!chosen.length) { const q = live.flatMap((gr) => gr.list).sort((a, b) => A.qMarks(a) - A.qMarks(b))[0]; if (q) take(q); }
      // the sub-topics take turns: fresh questions first, then a swap to close a small gap, and ones sat recently only if it is still short
      const turns = (ok) => [false, true].forEach((rep) => {
        for (let more = true; more && total < target - slack;) {
          more = false;
          live.forEach((gr) => {
            if (total >= target - slack) return;
            const q = gr.top.find((z) => ok(z) && free(z, rep) && total + A.qMarks(z) <= target + 2);
            if (q) { take(q); more = true; }
          });
        }
      });
      if (!single) {
        turns((z) => !recent(z)); swapUp((c, z) => isTop(c) && isTop(z) && (!whole || (c.topicId === z.topicId && (c.subtopic || '') === (z.subtopic || ''))));
        // a slightly short S paper beats one padded with questions sat in the last 14 days
        if (total < target * 0.85) turns(() => true);
      }
      return { subs: live.length - (single ? 0 : later), of: live.length, missing, none };
    }
    chosen.sort((a, b) => A.qRating(a) - A.qRating(b) || A.qMarks(a) - A.qMarks(b));
    const on = chosen.filter(inGrade).reduce((a, q) => a + A.qMarks(q), 0);
    const atGrade = pool.filter(inGrade).reduce((a, q) => a + A.qMarks(q), 0);
    const avg = chosen.length ? chosen.reduce((a, q) => a + A.qRating(q), 0) / chosen.length : 0;
    // the paper's rank: the grade picked, or for "Any" and "My level" the grade of its average question
    const rank = GRADE_R[g] ? g : !chosen.length ? '' : g === 'next' ? A.nextRank(chosen) : A.rankOf(avg), R = g === 'mine' ? Math.round(myR(ids)) : GRADE_R[g] || (g === 'next' ? GRADE_R[rank] : 0);
    const kinds = new Set(pool.filter(inGrade).map(famOf)).size; // different kinds of question at the grade, not number swaps
    const types = Object.keys(fams).length, thin = total < target - 3 && pool.length > chosen.length;
    const topicsIn = {}; chosen.forEach((q) => { topicsIn[q.topicId] = (topicsIn[q.topicId] || 0) + A.qMarks(q); });
    return { qs: chosen, marks: total, have, count, short: have < target, minutes: Math.ceil(total * pace(f.subjectId) * factor()),
      grade: g, rank, R, sCover, on, below: total - on, atGrade, papersLeft: R ? Math.floor(atGrade / Math.max(10, target)) : null, topicsIn, types, thin, kinds };
  };

  /* ---------- names ---------- */
  const tName = (id) => { const t = A.topic(id); return t ? t.topic.name : ''; };
  // "Integration" for a whole chapter, one name, three names, or "a, b and 4 more"
  A.topicsLabel = (subjectId, ids) => {
    const s = A.subject(subjectId); if (!ids || !ids.length) return '';
    if (s && ids.length > 1) {
      const grp = {}; s.topics.forEach((t) => { (grp[t.group || 'Topics'] = grp[t.group || 'Topics'] || []).push(t.id); });
      const whole = Object.keys(grp).filter((k) => grp[k].every((id) => ids.indexOf(id) >= 0));
      const rest = ids.filter((id) => !whole.some((k) => grp[k].indexOf(id) >= 0));
      if (whole.length && whole.length + rest.length <= 3) return whole.map((k) => k + ' (whole chapter)').concat(rest.map(tName)).join(', ');
    }
    if (ids.length <= 3) return ids.map(tName).join(', ');
    return ids.slice(0, 2).map(tName).join(', ') + ' and ' + (ids.length - 2) + ' more';
  };
  const pTids = (p) => (p.topicIds && p.topicIds.length ? p.topicIds : [p.topicId]);
  // what a paper is called. An unseen paper (unseen.js) has a title of its own, because its topics would give it away
  A.paperLabel = (p) => p.title || A.topicsLabel(p.subjectId, pTids(p));
  // a paper's question: from the bank, or from an unseen paper, which never joins the bank
  A.paperQById = (id) => A.state.questions.find((q) => q.id === id) || (A.unseen && A.unseen.q(id)) || undefined;

  /* ---------- the paper you are sitting ---------- */
  const P = () => {
    if (A.ui.paper === undefined) { try { A.ui.paper = JSON.parse(localStorage.getItem(SAVE_KEY) || 'null'); } catch (e) { A.ui.paper = null; } }
    return A.ui.paper;
  };
  const keep = () => { try { if (A.ui.paper) localStorage.setItem(SAVE_KEY, JSON.stringify(A.ui.paper)); else localStorage.removeItem(SAVE_KEY); } catch (e) { /* storage full or blocked */ } };
  // the questions are looked up by id each time, so a sync that swaps in a new copy of the bank cannot break a paper
  const qsOf = (p) => p.ids.map(A.paperQById).filter(Boolean);

  const PREF_KEY = 'arete.paperPick'; // the last pick, so the page opens where you left it
  const sel = () => {
    if (!A.ui.psel) {
      let saved = null; try { saved = JSON.parse(localStorage.getItem(PREF_KEY) || 'null'); } catch (e) { saved = null; }
      const s = A.subject((saved && saved.subject) || 'maths') || A.state.subjects[0];
      A.ui.psel = Object.assign({ subject: s.id, topics: [], sub: '', source: '', marks: 50, grade: 'next' }, saved || {});
      if (!A.subject(A.ui.psel.subject)) A.ui.psel.subject = s.id;
    }
    const x = A.ui.psel, s = A.subject(x.subject);
    x.topics = (x.topics || []).filter((id) => s.topics.some((t) => t.id === id));
    if (!x.topics.length) x.topics = [best(s)];
    return x;
  };
  const areaPick = (ids, sub) => ids.length === 1 && ids[0] === A.parametricArea.topic && sub === A.parametricArea.sub;
  const remember = () => {
    try {
      const {subject, topics, marks, grade, sub} = sel();
      localStorage.setItem(PREF_KEY, JSON.stringify({subject, topics, marks, grade, sub: areaPick(topics, sub) ? sub : ''}));
    } catch (e) { /* blocked */ }
  };
  // paper marks in the bank for each topic of a subject
  const marksByTopic = (sid) => { const m = {}; A.paperPool({ subjectId: sid }).forEach((q) => { m[q.topicId] = (m[q.topicId] || 0) + A.qMarks(q); }); return m; };
  // the topic with the most paper marks in the bank
  const best = (s) => { const m = marksByTopic(s.id); let id = s.topics[0].id, n = -1; s.topics.forEach((t) => { if ((m[t.id] || 0) > n) { n = m[t.id] || 0; id = t.id; } }); return id; };
  const groupsOf = (s) => { const g = {}, k = []; s.topics.forEach((t) => { const n = t.group || 'Topics'; if (!g[n]) { g[n] = []; k.push(n); } g[n].push(t); }); return k.map((n) => [n, g[n]]); };
  A.acts.pSel = (el) => {
    const x = sel(), k = el.dataset.k, v = el.dataset.v != null ? el.dataset.v : el.value;
    if (k === 'subject') { x.subject = v; x.topics = [best(A.subject(v))]; x.sub = ''; x.source = ''; }
    else if (k === 'marks') x.marks = Math.max(5, Math.min(200, parseInt(v, 10) || 50));
    else x[k] = v;
    remember(); A.render();
  };
  // A shortcut under Integration to the existing single-topic bank filter.
  A.acts.pParametric = () => {
    const x = sel(), area = A.parametricArea;
    if (x.subject !== 'maths' || !A.topic(area.topic)) return;
    x.topics = [area.topic]; x.sub = area.sub; x.source = '';
    (A.ui.pOpen = A.ui.pOpen || {}).Integration = true;
    remember(); A.render();
  };
  // tap a topic to add it to the paper or take it out
  A.acts.pTopic = (el) => {
    const x = sel(), id = el.dataset.v, i = x.topics.indexOf(id);
    if (i >= 0) { if (x.topics.length > 1) x.topics.splice(i, 1); } else x.topics.push(id);
    x.sub = ''; x.source = ''; (A.ui.pOpen = A.ui.pOpen || {})[el.dataset.g] = true;
    remember(); A.render();
  };
  // a whole chapter: adds every topic in it, or takes them all out if they are all in already
  A.acts.pChapter = (el) => {
    const x = sel(), s = A.subject(x.subject), grp = groupsOf(s).find((z) => z[0] === el.dataset.g); if (!grp) return;
    const ids = grp[1].map((t) => t.id), all = ids.every((id) => x.topics.indexOf(id) >= 0);
    if (all) { const left = x.topics.filter((id) => ids.indexOf(id) < 0); x.topics = left.length ? left : x.topics; }
    else ids.forEach((id) => { if (x.topics.indexOf(id) < 0) x.topics.push(id); });
    x.sub = ''; x.source = ''; (A.ui.pOpen = A.ui.pOpen || {})[el.dataset.g] = true;
    remember(); A.render();
  };
  A.acts.pOnly = (el) => { const x = sel(); x.topics = [x.topics[0]]; x.sub = ''; x.source = ''; remember(); A.render(); };

  const seg = (k, items, cur) => `<div class="seg pseg" role="group" aria-label="${k}">${items.map((i) => `<button class="${String(i[0]) === String(cur) ? 'on' : ''}" data-act="pSel" data-k="${k}" data-v="${i[0]}">${i[1]}</button>`).join('')}</div>`;

  // one line on how well the bank covers the picked grade
  const gradeNote = (plan, x) => {
    if (!plan.qs.length) return '';
    const thin = plan.thin ? ` <b style="color:var(--amber);font-weight:500">Shorter than asked (${plan.marks} of ${x.marks} marks):</b> the bank only has ${plural(plan.types, 'kind')} of question for this pick, and a paper never uses more than ${FAM_MAX} of one kind, so it does not read the same question over and over.` : '';
    if (!plan.R) return thin.trim();
    if (plan.sCover) {
      const c = plan.sCover, amb = (t) => `<b style="color:var(--amber);font-weight:500">${t}</b>`;
      let t = `S paper: the hardest A* questions in the bank on this pick, with ${c.subs < c.of ? `${c.subs} of the ${c.of} sub-topics in it, the ones sat longest ago first. A longer paper covers more` : `all ${plural(c.subs, 'sub-topic')} in it`}. `;
      if (c.missing.length) t += ' ' + amb('No A* question yet on ' + c.missing.map(esc).join(', ') + ',') + ' so the hardest question there stands in.';
      if (c.none.length) t += ' ' + amb('No exam questions at all on ' + c.none.map(esc).join(', ') + ',') + ' so the paper cannot cover ' + (c.none.length === 1 ? 'it' : 'them') + ' yet.';
      if (plan.marks < x.marks - 3) t += ` It is ${plan.marks} of ${x.marks} marks: the bank has ${plural(plan.atGrade, 'mark')} of A* questions here, and an S paper never pads with easier ones.`;
      return t;
    }
    const g = x.grade === 'mine' ? 'your level (' + A.fmt(plan.R) + ', about ' + plan.rank + ')' : plan.rank + ' rank';
    if (plan.on >= plan.marks - 2) return `All ${plan.on} marks are at ${g}. The bank has ${plural(plan.kinds, 'kind')} of question at this level on this pick (${plural(plan.atGrade, 'mark')} with the number swaps).` + thin;
    return `<b style="color:var(--amber);font-weight:500">The bank is short at ${g} here.</b> Only ${plural(plan.on, 'mark')} of this paper ${plan.on === 1 ? 'is' : 'are'} at that level, so easier ones fill the rest (${plan.below} marks). A paper never goes above its grade. This is the best paper the bank can build right now. Add questions at this grade to get a true ${esc(plan.rank)} paper.` + thin;
  };

  /* ---------- the picker ---------- */
  A.routes.papers = {
    render() {
      const x = sel(), s = A.subject(x.subject), live = P(), one = x.topics.length === 1;
      const plan = A.paperShow(x);
      const subs = one ? A.subtopicsOf(x.subject, x.topics[0]).map((z) => [z[0], A.paperPool({ subjectId: x.subject, topicId: x.topics[0], sub: z[0] }).length]).filter((z) => z[1]) : [];
      const sources = one ? A.paperSources(x.subject, x.topics[0]) : [];
      const tm = marksByTopic(x.subject), open = A.ui.pOpen || {};
      const area = A.parametricArea, areaOnly = areaPick(x.topics, x.sub);
      const pickName = areaOnly ? area.title : A.topicsLabel(x.subject, x.topics);
      const chapters = groupsOf(s).map(([g, ts]) => {
        const inG = ts.filter((t) => x.topics.indexOf(t.id) >= 0).length, gm = ts.reduce((a, t) => a + (tm[t.id] || 0), 0), all = inG === ts.length;
        return `<details class="pch" ${open[g] || inG || (areaOnly && g === 'Integration') ? 'open' : ''}><summary><span style="flex:1">${esc(g)}</span>${inG ? `<span class="tag2 ok">${inG} in</span>` : ''}<span class="mono muted" style="font-size:11px">${gm} marks</span></summary>
          <div class="pch-in"><button class="chip ${all ? 'on' : ''}" data-act="pChapter" data-g="${esc(g)}">${all ? 'Whole chapter is in' : 'Whole chapter'}</button>
          ${ts.map((t) => `<button class="chip ${x.topics.indexOf(t.id) >= 0 ? 'on' : tm[t.id] ? '' : 'un'}" data-act="pTopic" data-g="${esc(g)}" data-v="${t.id}" aria-pressed="${x.topics.indexOf(t.id) >= 0}">${esc(t.name)} <small>${tm[t.id] || 0}</small></button>`).join('')}</div>
          ${g === 'Integration' && x.subject === 'maths' && A.topic(area.topic) ? `<div class="pch-in"><button class="chip ${areaOnly ? 'on' : ''}" data-act="pParametric" aria-pressed="${areaOnly}">${esc(area.title)} only</button></div>` : ''}
          ${areaOnly ? (g === 'Integration' ? A.lessonLinks(area.topic, area.sub) : '') : ts.filter(t => x.topics.includes(t.id)).map(t => A.lessonLinks(t.id, one ? x.sub : '')).join('')}</details>`;
      }).join('');
      let status;
      if (!plan.count) status = `<b style="color:var(--amber);font-weight:500">No Exam style questions for this pick yet.</b> A paper uses only Exam style questions with a mark scheme, not Skill drills.${(() => { const k = x.topics.reduce((a, id) => a + A.qPool({ subjectId: x.subject, topicId: id, sub: one ? x.sub : '', fmt: 'exam', style: 'skill' }).length, 0); return k ? ' This pick has ' + k + ' Skill ' + (k === 1 ? 'question' : 'questions') + ', which Qualifying serves.' : ''; })()} Make a prompt below, ask Claude, and paste the reply into the <a href="#/questions">question bank</a>.`;
      else if (plan.short) status = `This pick only has ${plural(plan.count, 'Exam style question')}, worth ${plural(plan.have, 'mark')}, so the paper is all of them: <b style="color:var(--text);font-weight:500">${plural(plan.marks, 'mark')}</b> instead of ${x.marks}. Add more questions to get a full-length paper.`;
      else status = `${plural(plan.count, 'written question')} here, worth ${plural(plan.have, 'mark')}. This paper uses ${plural(plan.qs.length, 'question')} for <b style="color:var(--text);font-weight:500">${plural(plan.marks, 'mark')}</b>. A new set is picked for every paper.`;
      const gn = gradeNote(plan, x);
      const ex = Number((A.state.prefs || {}).extra) || 0;
      const custom = A.PAPER_SIZES.indexOf(x.marks) < 0;
      const split = Object.keys(plan.topicsIn).length > 1 ? Object.keys(plan.topicsIn).map((id) => `<div class="line"><span style="flex:1;font-size:14px">${esc(tName(id))}</span><span class="num" style="font-size:14px">${plan.topicsIn[id]}</span></div>`).join('') : '';
      const past = (A.state.papers || []).filter((z) => z.shape !== 'round').sort((a, b) => b.ts - a.ts).slice(0, 12).map(pastRow).join('');
      return `<section><div class="label">Race Simulator${A.testNext && A.testNext() ? ' &middot; <a href="#/test" style="color:inherit">Mocks</a>' : ''}</div><h1 class="h1" style="margin-top:6px">Pick the topics. <em>Sit a real paper.</em></h1><p class="soft" style="font-size:16px;line-height:1.55;margin-top:12px;max-width:620px">One topic, several, or whole chapters mixed like a real paper. Pick a grade and the paper is built at that level: marks on every question, a time allowance, then the mark scheme. Tick the marks you earned and it is scored, graded and rated. A Race Simulator paper scores no championship points, but it moves your ratings and grades, and the time you spend on it is the only study time the app counts.</p></section>
        ${live ? `<section class="panel out" style="gap:10px"><div class="label">Paper in progress</div><p class="note" style="margin:0">${live.rank ? A.rankBadge(live.rank) + ' ' : ''}${esc(A.paperLabel(live))}, ${plural(live.marks, 'mark')}, started ${esc(new Date(live.start).toLocaleString('en-GB', { weekday: 'short', hour: '2-digit', minute: '2-digit' }))}.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn sm" href="#/papers/${live.phase === 'mark' ? 'mark' : 'sit'}">Carry on</a><button class="btn ghost sm" data-act="pDrop">DNF</button></div></section>` : ''}
        <section class="panel" style="gap:18px">
          <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Subject</span>${seg('subject', A.state.subjects.map((z) => [z.id, esc(z.name)]), x.subject)}</div>
          <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Grade</span>${seg('grade', [['next', 'Next up'], ['any', 'Any'], ['mine', 'My level']].concat(A.PAPER_GRADES.slice().reverse().map((g) => [g, g])), x.grade)}</div>
          <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Length</span>${seg('marks', A.PAPER_SIZES.map((m) => [m, m + ' marks']), x.marks)}<label class="f" style="flex:0 0 120px;margin:0">Custom<input type="number" min="5" max="200" step="5" inputmode="numeric" data-act="pSel" data-k="marks" value="${custom ? x.marks : ''}" placeholder="marks"></label></div>
          <div style="display:flex;flex-direction:column;gap:8px"><div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center"><span class="label" style="flex:1">Topics. Tap to add or take out</span>${x.topics.length > 1 ? `<button class="btn ghost sm" data-act="pOnly">Just one topic</button>` : ''}</div>
            <p class="note" style="margin:0">In this paper: <b style="color:var(--text);font-weight:500">${esc(pickName)}</b>.</p>${chapters}</div>
          ${one ? `<div class="fr"><label class="f" style="flex:1 1 220px">Sub-topic<select data-act="pSel" data-k="sub"><option value="">Whole topic</option>${subs.map((z) => `<option value="${esc(z[0])}" ${z[0] === x.sub ? 'selected' : ''}>${esc(z[0])} (${z[1]})</option>`).join('')}</select></label>
            ${sources.length ? `<label class="f" style="flex:1 1 200px">Source<select data-act="pSel" data-k="source"><option value="">Any source</option>${sources.map((z) => `<option value="${esc(z[0])}" ${z[0] === x.source ? 'selected' : ''}>${esc(z[0])} (${z[1]})</option>`).join('')}</select></label>` : ''}</div>` : ''}
          <p class="note" style="margin:0">${status}</p>${gn ? `<p class="note" style="margin:0">${gn}</p>` : ''}</section>
        <section class="row" style="align-items:stretch"><div class="panel col" style="flex:1 1 320px"><span class="label">This paper</span>
          <div class="line"><span style="flex:1">${esc(s.name)} (${esc(s.board)})</span><span class="mono muted" style="text-align:right">${esc(pickName)}</span></div>
          <div class="line"><span style="flex:1">Rank</span>${plan.rank ? A.rankBadge(plan.rank) : '<span class="mono muted">-</span>'}</div>
          <div class="line" style="flex-wrap:wrap"><span style="flex:1">Your grade${x.topics.length > 1 ? 's' : ''}</span><span style="display:flex;flex-wrap:wrap;gap:6px;justify-content:flex-end">${x.topics.slice(0, 8).map((id) => { const t = A.topicGrade(id); return `<span title="${esc(tName(id))}" style="display:inline-flex;align-items:center;gap:4px">${x.topics.length > 1 ? `<span class="mono muted" style="font-size:11px">${esc(tName(id).split(' ')[0])}</span>` : ''}${t ? A.rankBadge(t.g) : '<span class="mono muted" style="font-size:12px">none yet</span>'}</span>`; }).join('')}</span></div>
          ${one ? `<p class="note" style="margin:0">${esc(A.gradeTip(A.topicGrade(x.topics[0])))}</p>` : ''}
          <div class="line"><span style="flex:1">Total marks</span><span class="num">${plan.marks}</span></div>
          <div class="line"><span style="flex:1">Time allowed</span><span class="num">${plan.minutes} min</span></div>
          ${plan.rank ? `<div class="line"><span style="flex:1">To pass</span><span class="num">${A.passMark(plan.rank)}%</span></div>` : ''}
          ${split ? `<span class="label" style="margin-top:6px">Marks by topic</span>${split}` : ''}
          <p class="note">Timed at the real paper's pace (${pace(x.subject)} minutes a mark)${ex ? ', plus your ' + ex + '% extra time' : ''}. Questions run from easiest to hardest, with topics mixed. Work on paper, then open the mark scheme.</p></div></section>
        <section class="row"><div style="flex:1 1 300px"><button class="btn" style="min-height:56px;font-size:17px" data-act="pStart" ${plan.qs.length ? '' : 'disabled'}>Start the paper</button></div>${!plan.count || plan.short || (plan.R && plan.on < plan.marks - 2) ? `<div style="flex:1 1 300px"><button class="btn ghost" style="min-height:56px" data-act="pPrompt">Make a Claude prompt for more</button></div>` : ''}</section>
        <div id="pPromptOut"></div>
        <section class="panel col"><h2 class="label">Your papers</h2>${past || '<p class="note">None yet.</p>'}</section>`;
    }
  };
  // one row in "Your papers": topics, the paper's rank, marks, and the grade you earned on it
  const pastRow = (z) => {
    const pc = z.marks ? Math.round((z.got / z.marks) * 100) : 0, s = A.subject(z.subjectId);
    const earned = A.shownGrade(z.earned || (z.rank ? A.paperEarned(z.rank, pc) : ''));
    return `<a class="line" href="#/papers/result?id=${z.id}" style="text-decoration:none;flex-wrap:wrap"><span style="width:10px;height:10px;border-radius:3px;background:${s ? s.color : 'var(--muted)'}"></span>${z.rank ? A.rankBadge(z.rank, ' title="Paper rank"') : ''}<span style="flex:1 1 220px;font-size:16px">${esc(A.paperLabel(z))}${z.sub ? ' <span class="mono muted" style="font-size:11px">' + esc(z.sub.toUpperCase()) + '</span>' : ''}</span><span class="mono muted" style="font-size:12px">${esc(new Date(z.ts).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }))}</span><span class="num" style="font-size:16px">${z.got}/${z.marks}</span><span class="tag2 ${pc >= 70 ? 'ok' : pc < 40 ? 'rust' : ''}">${pc}%</span>${earned ? `<span class="mono" style="font-size:12px">grade ${A.rankBadge(earned)}</span>` : ''}${z.rank ? `<span class="tag2 ${z.passed ? 'ok' : 'rust'}">${z.passed ? 'Passed' : 'Not passed'}</span>` : ''}</a>`;
  };
  A.acts.pPrompt = () => {
    const x = sel(), id = x.topics.slice().sort((a, b) => (marksByTopic(x.subject)[a] || 0) - (marksByTopic(x.subject)[b] || 0))[0], t = A.topic(id);
    if (!t || !A.questionPrompt) return;
    const g = x.grade, band = g === 'S' || g === 'A*' ? 'exam' : g === 'A' ? 'hard' : g === 'B' ? 'standard' : 'exam';
    const text = A.questionPrompt({ subjectId: x.subject, topicName: t.topic.name, sub: x.topics.length === 1 ? x.sub : '', n: 10, fmt: 'exam', style: 'exam', band });
    const out = document.getElementById('pPromptOut');
    if (out) out.innerHTML = `<section class="panel" style="gap:12px"><span class="label">Prompt for 10 Exam style questions on ${esc(t.topic.name)}</span><textarea readonly rows="9" id="pPromptText" style="font-family:var(--mono);font-size:12px" aria-label="Prompt to paste into Claude">${esc(text)}</textarea><div><button class="btn sm" data-act="pCopy">Copy prompt</button></div><p class="note" style="margin:0">${x.topics.length > 1 ? 'This is for the topic in your pick with the fewest marks. ' : ''}Paste it into Claude, then paste the reply into the <a href="#/questions">question bank</a>. With the connector on, ask Claude to send them with add_questions instead.</p></section>`;
  };
  A.acts.pCopy = () => {
    const el = document.getElementById('pPromptText'); if (!el) return;
    const done = () => A.toast('Copied');
    const fb = () => { el.select(); try { document.execCommand('copy'); done(); } catch (e) { A.toast('Select the text and copy it'); } };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(el.value).then(done, fb); else fb();
  };
  // the paper you start is the one the page was showing, looked up again by id in case a sync has swapped the bank since
  const pickKey = (x) => JSON.stringify([x.subject, x.topics, x.sub, x.source, x.marks, x.grade]);
  A.paperShow = (x) => {
    const plan = A.paperPlan({ subjectId: x.subject, topicIds: x.topics, sub: x.sub, source: x.source, marks: x.marks, grade: x.grade });
    A.ui.pshown = { key: pickKey(x), plan }; return plan;
  };
  const shownPlan = (x) => {
    const s = A.ui.pshown; A.ui.pshown = null; if (!s || s.key !== pickKey(x)) return null;
    const qs = s.plan.qs.map((q) => A.state.questions.find((z) => z.id === q.id));
    return qs.every(Boolean) ? Object.assign({}, s.plan, { qs }) : null;
  };
  A.acts.pStart = () => {
    const x = sel(), plan = shownPlan(x) || A.paperShow(x); A.ui.pshown = null;
    if (!plan.qs.length) { A.toast('No questions for this pick yet'); return; }
    const one = x.topics.length === 1;
    // questions count as seen now, even if the paper is thrown away, so the next paper picks others
    A.startPaper(plan, { subjectId: x.subject, topicIds: x.topics.slice(), sub: one ? x.sub : '', source: one ? x.source : '', grade: x.grade });
  };
  // starts a paper from a plan; sprints (sprints.js) pass sprintId, so the result scores against the rivals
  A.startPaper = (plan, f) => {
    const now = Date.now(); plan.qs.forEach((q) => { q.paperAt = now; }); A.save();
    // an Economics paper runs like AQA's: multiple choice (Section A), then data contexts, then essays (aqa-sheet.js)
    if (f.subjectId === 'econ' && A.aqa) plan = Object.assign({}, plan, { qs: A.aqa.order(plan.qs) });
    A.ui.paper = { subjectId: f.subjectId, topicId: f.topicIds[0], topicIds: f.topicIds, sub: f.sub || '', source: f.source || '', shape: f.shape || '', grade: f.grade, rank: plan.rank, onGrade: plan.R ? plan.on : null, sprintId: f.sprintId || '', sim: f.sim || null,
      ids: plan.qs.map((q) => q.id), marks: plan.marks, limit: plan.minutes * 60000, start: now, end: 0, phase: 'sit', ticks: {} };
    keep(); if (!f.sim) location.hash = '#/papers/sit'; // the simulator (sim/app.js) opens the paper itself
  };
  A.paperInProgress = () => { const p = P(); return p && p.phase ? p : null; };
  A.acts.pDrop = () => { A.ui.paper = null; keep(); A.render(); };

  /* ---------- the paper itself ---------- */
  const paperHead = (p) => {
    const s = A.subject(p.subjectId);
    return `<div class="ppr-head"><div class="mono muted" style="font-size:12px;letter-spacing:0.12em">ARETÉ ${p.sprintId ? 'SPRINT' : pTids(p).length > 1 ? 'MIXED PAPER' : 'TOPIC PAPER'}. ${esc(s.board.toUpperCase())} STYLE</div><h1 class="ppr-title">${esc(s.name)}: ${esc(areaPick(pTids(p), p.sub) ? A.parametricArea.title : A.topicsLabel(p.subjectId, pTids(p)))}</h1>${p.sub ? `<div class="mono muted">${esc(p.sub)}</div>` : ''}
      <div class="ppr-meta">${p.rank ? `<span>Rank ${A.rankBadge(p.rank)}</span>` : ''}<span>Total marks <b>${p.marks}</b></span><span>Time allowed <b>${mins(p.limit)} min</b></span><span>Questions <b>${p.ids.length}</b></span></div></div>`;
  };
  // One layout for saved papers, new papers and individual written maths questions: the Edexcel 9MA0 page
  // (docs/exam-sheet.md). The text is set by A.examText (exam-math.js).
  const figNo = (q) => { const m = /Figure\s+(\d+)/.exec([q.q].concat((q.parts || []).map((pt) => pt.q)).join(' ')); return m ? m[1] : '1'; };
  // the bank's diagrams are black on white, like the paper. A diagram that names its own figures has no extra caption.
  const examFigure = (q) => {
    const d = q.diagram; if (!d) return '';
    const html = A.diagramHtml(d, 'Figure ' + figNo(q));
    if (!html) return '';
    const own = d.type === 'svg' && />\s*Figure\s+\d/.test(d.svg || '');
    const fig = html.replace(/<figcaption[^>]*>[\s\S]*?<\/figcaption>/, '');
    return fig.replace('<figure class="dia">', `<figure class="dia ed-fig${d.type === 'svg' ? '' : ' ed-dark'}">`).replace(/<\/figure>$/, own ? '</figure>' : `<figcaption>Figure ${esc(figNo(q))}</figcaption></figure>`);
  };
  const mathsQuestion = (q, n, total) => {
    const format = (text, stem) => (A.examText ? A.examText(text, stem) : A.questionMath(A.stripMarks(text), 'maths'));
    const marks = (m) => '<div class="ed-marks">(' + m + ')</div>';
    const parts = q.parts || [], roman = (t) => (/^\(i\)\s/.test(t) ? t.replace(/[ \t]+(?=\((?:ii|iii|iv|v)\)\s)/g, '\n') : t); // (i) and (ii) each start a line
    const lines = Math.min(36, Math.max(4, total * 3));
    return `<article class="ed-question ppr-q">
      <b class="ed-number">${n}.</b>
      <div class="ppr-qt ed-text">${format(q.q)}</div>
      ${examFigure(q)}${A.codeHtml ? A.codeHtml(q.code) : ''}
      ${parts.length ? parts.map((pt) => `<div class="ppr-part"><span class="ed-pl">(${esc(pt.label)})</span><div class="math ed-text">${format(roman(pt.q), q.q)}</div>${marks(partMarks(pt))}</div>`).join('') : marks(total)}
      <div class="ed-lines" aria-hidden="true">${'<div></div>'.repeat(lines)}</div>
      <div class="ed-total">(Total for Question ${n} is ${plural(total, 'mark')})</div>
    </article>`;
  };
  A.acts.pPrint = () => window.print();
  const isMock = (p) => p.shape === 'mock' || /^(mock|unseen):/.test(p.shape || '');
  const mockName = (p) => { if (p.title) return p.title; const id = /^mock:(.+)$/.exec(p.shape || ''); const e = id && (A.state.exams || []).find((x) => x.id === id[1]); return e ? e.name : 'Mock'; };
  A.paperIsMock = isMock; A.paperMockName = mockName; // the front cover (exam-covers.js)
  // a paper is a booklet: the front cover (exam-covers.js), then its pages (exam-pages.js, A.examPage)
  // one question starts each page, as in the real booklet
  const mathsSheet = (p, qs) => `<div class="ed-wrap">
    <div class="ed-tools"><span class="ed-what"><b>${esc(A.paperLabel(p))}${p.sub ? ' · ' + esc(p.sub) : ''}</b> · ${plural(p.marks, 'mark')} · ${mins(p.limit)} minutes</span>
      <span class="ed-btns"><label><input type="checkbox" class="ed-toggle"> Working lines</label>
      <button class="btn ghost sm" data-act="pPrint">Print / Save PDF</button></span></div>
    ${A.paperCover(p, { n: qs.length })}
    ${qs.map((q, i) => A.examPage(p, i + 2, i === qs.length - 1, 'ed', mathsQuestion(q, i + 1, A.qMarks(q)) + (i === qs.length - 1 ? `<div class="xtot">TOTAL FOR PAPER IS ${p.marks} MARK${p.marks === 1 ? '' : 'S'}</div>` : ''))).join('')}</div>`;
  // info: the question's place in an Economics paper (A.aqa.plan); without it an Economics question stands on its own
  const qBlock = (q, n, info) => {
    const total = A.qMarks(q);
    if (q.subjectId === "maths") return mathsQuestion(q, n, total);
    if (q.subjectId === 'econ' && A.aqa) return A.aqa.question(q, info, { pick: info && info.paper ? ((A.ui.paper || {}).picks || {})[q.id] : undefined });
    if (A.eduqas && (q.sheet === 'eduqas' || q.subjectId === 'cs')) return A.eduqas.question(q, n);
    const parts = q.parts ? q.parts.map((pt) => `<div class="ppr-part"><b>(${esc(pt.label)})</b><span class="math" style="flex:1">${A.questionMath(A.stripMarks(pt.q), q.subjectId)}</span><span class="ppr-m">(${partMarks(pt)})</span></div>`).join('') : '';
    return `<article class="ppr-q"><div class="ppr-qn">${n}.</div><div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:12px">
      <div class="ppr-qt">${A.questionMath(A.stripMarks(q.q), q.subjectId)}${q.parts ? '' : `<span class="ppr-m">(${total})</span>`}</div>${q.diagram ? A.diagramHtml(q.diagram) : ''}${A.codeHtml ? A.codeHtml(q.code) : ''}${parts}
      <div class="ppr-tot">(Total for Question ${n} is ${plural(total, 'mark')})</div></div></article>`;
  };
  // where each question of an Economics paper sits (numbers, sections, extract letters), or null for other subjects
  A.paperPlanInfo = (p, qs) => (p.subjectId === 'econ' && A.aqa ? (A.unseen && A.unseen.plan(p, qs)) || A.aqa.plan(qs) : null);
  A.paperSel = sel; A.paperKeep = keep; // the V4 Race sim (v4/race.js) draws its own picker and marks one question at a time
  A.paperQ = qBlock; // Ranked laps and the stewards use the same layout (quali2.js A.qBody, ranked.js)
  const noPaper = '<section class="panel"><h2 class="label">No paper running</h2><a class="btn" href="#/papers">Back to Topic papers</a></section>';
  const timerBar = (p) => `<section class="ppr-bar"><span class="mono muted" style="font-size:12px">${p.phase === 'mark' ? 'MARKING' : 'TIME LEFT'}</span><span class="timer" id="pp-clock" style="font-size:24px">--</span>${A.calculatorButton?.('paper') || ''}<span class="mono muted" style="font-size:12px;margin-left:auto">${plural(p.marks, 'MARK').toUpperCase()}</span></section>`;
  const tickClock = (p) => {
    const el = document.getElementById('pp-clock'); if (!el) return;
    const used = (p.end || Date.now()) - p.start, left = p.limit - used;
    el.textContent = p.phase === 'mark' ? clock(used) + ' used' : left >= 0 ? clock(left) : clock(left) + ' over';
    el.style.color = left < 0 ? 'var(--down)' : left < 5 * 60000 ? 'var(--amber)' : '';
  };

  A.routes['papers/sit'] = {
    render() {
      const p = P();
      if (!p) return noPaper;
      if (p.phase === 'mark') { location.replace('#/papers/mark'); return ''; }
      const qs = qsOf(p);
      const sheet = p.subjectId === "maths" ? mathsSheet(p, qs) : p.subjectId === 'econ' && A.aqa ? A.aqa.sheet(p, qs) : p.subjectId === 'cs' && A.eduqas ? A.eduqas.sheet(p, qs) : `<section class="panel ppr" style="gap:22px">${paperHead(p)}
        <ul class="ppr-rules"><li>Answer every question. Work on paper and show your working.</li><li>The marks for each question and part are in brackets.</li><li>When you finish, or the time runs out, open the mark scheme and mark your own answers.</li></ul>
        ${qs.map((q, i) => qBlock(q, i + 1)).join('')}<div class="ppr-end mono muted">END OF PAPER. TOTAL ${p.marks} MARKS</div></section>`;
      return `${timerBar(p)}${sheet}
        <section class="row"><div style="flex:1 1 300px"><button class="btn" style="min-height:56px;font-size:17px" data-act="pFinish">Finished. Show the mark scheme</button></div></section>`;
    },
    mount() { const p = P(); if (!p) return; tickClock(p); A.ui.intervals.push(setInterval(() => tickClock(p), 500)); }
  };
  A.acts.pFinish = () => {
    const p = P(); if (!p) return; p.end = Date.now(); p.phase = 'mark';
    // multiple choice answered by filling a circle (aqa-sheet.js) is marked now; an unanswered one is left for you to tick
    qsOf(p).forEach((q) => { const k = (p.picks || {})[q.id]; if (q.type === 'mcq' && k != null) p.ticks[q.id] = k === q.answer ? { 0: true } : {}; });
    keep(); location.hash = '#/papers/mark';
  };

  /* ---------- the mark scheme, ticked by you ---------- */
  const qGot = (p, q) => A.earned(q, p.ticks[q.id] || {});
  A.routes['papers/mark'] = {
    render() {
      const p = P();
      if (!p) return noPaper;
      if (p.phase !== 'mark') { location.replace('#/papers/sit'); return ''; }
      const qs = qsOf(p), got = qs.reduce((a, q) => a + qGot(p, q), 0), plan = A.paperPlanInfo(p, qs);
      const blocks = qs.map((q, i) => {
        const g = qGot(p, q), m = A.qMarks(q), info = plan && plan[i];
        return `<article class="panel" style="gap:12px"><div class="qhead"><span class="mono">QUESTION ${info ? A.aqa.numLabel(info) : i + 1}${q.subtopic ? '. ' + esc(q.subtopic.toUpperCase()) : ''}${q.source ? '. ' + esc(q.source.toUpperCase()) : ''}</span><span class="tag2 ${g >= m ? 'ok' : ''}">${g} of ${plural(m, 'mark')}</span></div>
          <details><summary class="note" style="cursor:pointer">Show the question again</summary><div style="margin-top:10px">${qBlock(q, i + 1, info)}</div></details>
          <div style="display:flex;flex-direction:column;gap:8px">${A.qSchemeRows(q, p.ticks[q.id] || {}, 'pTick', ` data-q="${esc(q.id)}"`, info && A.aqa.schemeFix(info))}</div>
          ${q.explanation ? `<div class="note" style="margin:0">${A.questionMath(q.explanation, q.subjectId)}</div>` : ''}
          <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn ghost sm" data-act="pAll" data-q="${esc(q.id)}">Full marks</button><button class="btn ghost sm" data-act="pNone" data-q="${esc(q.id)}">No marks</button></div></article>`;
      }).join('');
      return `${timerBar(p)}<section><div class="label">Mark scheme</div><h1 class="h1" style="margin-top:6px">Mark it <em>honestly.</em></h1><p class="soft" style="font-size:16px;line-height:1.55;margin-top:12px;max-width:620px">Tap each mark you earned. Method marks need the method shown. An A mark that depends on an M mark needs that M mark too.</p></section>
        ${blocks}
        <section class="panel" style="gap:12px;position:sticky;bottom:12px;z-index:2"><div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap"><span class="label" style="flex:1">Running total</span><span class="num" id="pp-total" style="font-size:24px">${got} / ${p.marks}</span><button class="btn" data-act="pSubmit">Submit marks</button></div></section>`;
    },
    mount() { const p = P(); if (p) tickClock(p); }
  };
  const setTicks = (id, all) => { const p = P(), q = A.paperQById(id); if (!p || !q) return; const t = {}; if (all) A.qRows(q).forEach((r, i) => { if (rowMarks(r) && !/^ALT\b/i.test(r[0] || '')) t[i] = true; }); p.ticks[id] = t; keep(); A.render(); };
  // a level-marked answer (9, 15 or 25 marks in one row) takes any mark, not only all of it
  A.acts.pMark = (el) => { const p = P(); if (!p) return; (p.ticks[el.dataset.q] = p.ticks[el.dataset.q] || {})[+el.dataset.i] = A.clamp(Math.round(+el.value) || 0, 0, +el.max); keep(); A.render(); };
  A.acts.pTick = (el) => { const p = P(); if (!p) return; const t = p.ticks[el.dataset.q] = p.ticks[el.dataset.q] || {}; t[+el.dataset.i] = !t[+el.dataset.i]; keep(); A.render(); };
  A.acts.pAll = (el) => setTicks(el.dataset.q, true);
  A.acts.pNone = (el) => setTicks(el.dataset.q, false);

  // scored like a Qualifying lap: each question is a game against its rating, so each topic in the paper has its
  // rating moved by its own questions, and each question's own rating, rest time and missed flag are updated by A.markQuestion.
  // A mixed paper is passed or not on the whole paper.
  A.acts.pSubmit = () => {
    const p = P(); if (!p) return;
    const qs = qsOf(p), now = Date.now();
    if (!qs.length) { A.ui.paper = null; keep(); location.hash = '#/papers'; return; }
    const res = qs.map((q) => { const g = qGot(p, q), m = A.qMarks(q); return { q, got: g, marks: m, score: g / m }; });
    const used = Math.max(1000, (p.end || now) - p.start), marks = res.reduce((a, x) => a + x.marks, 0), got = res.reduce((a, x) => a + x.got, 0);
    const byT = {}, order = [];
    res.forEach((x) => { const t = x.q.topicId || p.topicId; if (!byT[t]) { byT[t] = []; order.push(t); } byT[t].push(x); });
    const gradeMoves = [];
    const matchIds = order.map((tid) => {
      // each question counts by its marks too (A.markW), and its share of the rating move is kept for the result page
      A.settleGrade(tid, now);
      const rs = byT[tid], before = A.topicNow(tid).r, games = rs.map((x) => ({ opp: A.qRating(x.q), score: x.score, w: A.retryW(x.q) * A.markW(x.marks) }));
      const rated = A.play(tid, games, now);
      rs.forEach((x, i) => { x.d = rated.parts[i] || 0; });
      const mv = A.climb.paper(tid, rs, now); // its questions at the level you are climbing fill that bar (climb.js)
      if (mv) gradeMoves.push(Object.assign({ topicId: tid }, mv));
      A.lapDone(tid);
      rs.forEach((x) => { A.markQuestion(x.q, before, x.score); x.q.paperAt = now; });
      const tm = rs.reduce((a, x) => a + x.marks, 0);
      const match = { id: A.uid(), ts: now, subjectId: p.subjectId, topicId: tid, n: games.length, correct: Math.round(rs.reduce((a, x) => a + x.score, 0)), band: 'mixed', opp: games.reduce((a, g) => a + g.opp, 0) / games.length, before: rated.before, after: rated.after, delta: rated.after - rated.before, minutes: Math.max(1, Math.round(mins(used) * tm / marks)), tyre: '', source: 'paper', laps: '' };
      A.state.matches.push(match);
      return match.id;
    });
    const pc = marks ? (got / marks) * 100 : 0, rank = p.rank || '';
    const paper = { id: A.uid(), ts: now, subjectId: p.subjectId, topicId: order[0], topicIds: pTids(p), sub: p.sub || '', source: p.source || '', shape: p.shape || '', grade: p.grade || 'any', rank, onGrade: p.onGrade == null ? null : p.onGrade,
      earned: rank ? A.paperEarned(rank, pc) : '', passed: !!rank && pc >= A.passMark(rank), marks, got, time: used, limit: p.limit, matchId: matchIds[0], matchIds, gradeMoves,
      qres: res.map((x) => ({ id: x.q.id, q: String(x.q.q).slice(0, 220), topicId: x.q.topicId, subtopic: x.q.subtopic || '', got: x.got, marks: x.marks, r: Math.round(A.qRating(x.q)), d: Math.round((x.d || 0) * 10) / 10 })) };
    if (p.sprintId) paper.sprintId = p.sprintId;
    if (p.title) paper.title = p.title;
    A.state.papers = (A.state.papers || []).concat(paper);
    if (p.sprintId && A.sprint) A.sprint.finish(p.sprintId, paper);
    A.snapshot(now); A.save(); A.ui.paper = null; keep();
    if (!p.stay) location.hash = '#/papers/result?id=' + paper.id; // the simulator shows its own result first
  };

  /* ---------- the result ---------- */
  A.routes['papers/result'] = {
    render(q) {
      const z = (A.state.papers || []).find((x) => x.id === q.id);
      if (!z) return '<section class="panel"><h2 class="label">Paper not found</h2><a class="btn" href="#/papers">Back to Papers</a></section>';
      const s = A.subject(z.subjectId), tids = pTids(z), multi = tids.length > 1, pc = z.marks ? Math.round((z.got / z.marks) * 100) : 0;
      const ms = (z.matchIds || [z.matchId]).map((id) => A.state.matches.find((x) => x.id === id)).filter(Boolean);
      const earned = A.shownGrade(z.earned || (z.rank ? A.paperEarned(z.rank, pc) : ''));
      const short = (id) => { const t = A.topic(id); return t ? t.topic.name : ''; };
      const bySub = {}; z.qres.forEach((x) => { const k = (multi && x.topicId ? short(x.topicId) + ': ' : '') + (x.subtopic || 'Other'); bySub[k] = bySub[k] || [0, 0]; bySub[k][0] += x.got; bySub[k][1] += x.marks; });
      const subRows = Object.keys(bySub).sort((a, b) => bySub[a][0] / bySub[a][1] - bySub[b][0] / bySub[b][1]).map((k) => { const v = bySub[k], r = Math.round((v[0] / v[1]) * 100); return `<div class="line"><span style="flex:1 1 200px">${esc(k)}</span><span class="num" style="font-size:15px">${v[0]}/${v[1]}</span><span class="tag2 ${r >= 70 ? 'ok' : r < 40 ? 'rust' : ''}">${r}%</span></div>`; }).join('');
      const rows = z.qres.map((x, i) => `<div class="line" style="align-items:flex-start"><span class="tag2 ${x.got >= x.marks ? 'ok' : x.got ? '' : 'rust'}" style="min-width:34px;text-align:center">${i + 1}</span><div style="flex:1 1 300px;min-width:0;font-size:15px">${multi && x.topicId ? `<div class="mono muted" style="font-size:11px">${esc(short(x.topicId).toUpperCase())}</div>` : ''}${A.questionMath(A.stripMarks(x.q), z.subjectId)}</div><span class="num" style="font-size:14px">${x.got}/${x.marks}</span>${x.d != null ? `<span class="mono" title="What this question did to the topic rating" style="font-size:12px;min-width:44px;text-align:right;color:${x.d >= 0 ? 'var(--up)' : 'var(--down)'}">${x.d >= 0 ? '+' : ''}${Math.abs(x.d) < 1 ? x.d.toFixed(1) : Math.round(x.d)}</span>` : ''}</div>`).join('');
      const over = z.time > z.limit;
      const ratings = ms.map((m) => `<div class="line"><span style="flex:1;font-size:14px">${esc(short(m.topicId))}</span><span class="num" style="font-size:18px">${A.fmt(m.after)}</span><span class="mono" style="font-size:12px;color:${m.delta >= 0 ? 'var(--up)' : 'var(--down)'}">${m.delta >= 0 ? '+' : ''}${Math.round(m.delta)}</span></div>`).join('');
      const gradeBox = z.rank ? `<div class="panel col out" style="flex:1 1 260px"><span class="label">Grade</span>
          <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap"><span class="rk rk-big" data-g="${esc(earned)}">${esc(earned)}</span><div class="note" style="margin:0">on ${A.rankBadge(z.rank)} rank paper</div></div>
          <div class="tag2 ${z.passed ? 'ok' : 'rust'}" style="align-self:flex-start;font-size:13px">${z.passed ? 'Passed ' + esc(z.rank) + ' rank' : 'Not passed. ' + A.passMark(z.rank) + '% needed'}</div>
          ${z.onGrade != null && z.onGrade < z.marks - 2 ? `<p class="note" style="margin:0">Only ${z.onGrade} of the ${z.marks} marks were at ${esc(z.rank)} level, because the bank was short.</p>` : ''}</div>` : '';
      return `<section><div class="label">${z.sprintId ? 'Sprint' : 'Race Simulator'}. ${esc(s ? s.name : '')}</div><h1 class="h1" style="margin-top:6px">${esc(A.paperLabel(z))}</h1></section>
        <section class="row" style="align-items:stretch">
          <div class="panel col out" style="flex:1 1 260px"><span class="label">Score</span><div class="timer" style="font-size:clamp(44px,8vw,80px)">${z.got}<span class="muted" style="font-size:0.5em"> / ${z.marks}</span></div><div class="note">${pc}% of the marks.${earned ? ' Grade ' + esc(earned) + (z.rank ? ' on a ' + esc(z.rank) + ' rank paper.' : '.') : ''}</div></div>
          ${gradeBox}
          <div class="panel col" style="flex:1 1 260px"><span class="label">Time</span><div class="line"><span style="flex:1">Used</span><span class="num">${mins(z.time)} min</span></div><div class="line"><span style="flex:1">Allowed</span><span class="num">${mins(z.limit)} min</span></div><p class="note" style="margin:0;${over ? 'color:var(--down)' : ''}">${over ? 'Over time by ' + mins(z.time - z.limit) + ' min. Speed is part of the exam too.' : 'Inside the time.'}</p></div>
          <div class="panel col" style="flex:1 1 260px"><span class="label">Topic rating${ms.length > 1 ? 's' : ''}</span>${ratings || '<p class="note">Not rated.</p>'}</div></section>
        ${z.sprintId && A.sprint ? A.sprint.resultHtml(z) : ''}
        ${(z.gradeMoves || []).length ? `<section class="panel col"><h2 class="label">Topic grade${z.gradeMoves.length > 1 ? 's' : ''}</h2>${z.gradeMoves.map((m) => `<div class="line" style="flex-wrap:wrap"><span style="flex:1 1 200px;font-size:15px">${esc(short(m.topicId))}</span>${A.rankBadge(m.to)}<span class="note" style="flex:1 1 100%;margin:0">${esc(m.why)}</span></div>`).join('')}</section>` : ''}
        <section class="panel col"><h2 class="label">By sub-topic, weakest first</h2>${subRows}</section>
        <section class="panel col"><h2 class="label">Question by question</h2>${rows}<p class="note">The coloured number is what each question did to the topic rating: a hard question right or an easy one dropped moves it most, and longer questions count for more. Questions you dropped marks on rest for a while, then come back in Qualifying, the same as a missed lap question.</p></section>
        <section class="row">${z.shape ? '<a class="btn" href="#/test">Back to the Test area</a>' : ''}<a class="btn ${z.shape ? 'ghost' : ''}" href="#/papers">Another paper</a></section>`;
    }
  };
})();

