/* Topic papers: pick one topic and sit a paper built from the question bank, laid out like a real exam paper.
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
  // Exam style written questions only (types exam and self, see A.styleOf). Skill drills and trace tables stay in Qualifying.
  A.paperPool = (f) => A.qPool({ subjectId: f.subjectId, topicId: f.topicId, sub: f.sub, fmt: 'exam', style: 'exam' }).filter((q) => q.type !== 'trace' && (!f.source || (q.source || '') === f.source));
  A.paperSources = (subjectId, topicId) => {
    const c = {};
    A.paperPool({ subjectId, topicId }).forEach((q) => { if (q.source) c[q.source] = (c[q.source] || 0) + 1; });
    return Object.keys(c).sort().map((k) => [k, c[k]]);
  };

  // Build a paper of about `marks` marks. Questions that are ready (not resting after Qualifying), and ones that have
  // not been in a paper for longest, go first. Sub-topics take turns so the paper covers the topic. If the bank has
  // fewer marks than asked for, the paper is every question there is. Finished papers run easiest to hardest.
  A.paperPlan = (f) => {
    const pool = A.paperPool(f), have = pool.reduce((a, q) => a + A.qMarks(q), 0), target = f.marks;
    const order = pool.map((q) => ({ q, k: A.qx.notReady(q) + (q.paperAt ? Math.min(30, (Date.now() - q.paperAt) / 86400000) * -100 + 3000 : 0) + Math.random() * 400 })).sort((a, b) => a.k - b.k).map((z) => z.q);
    // take turns between sub-topics, keeping the order above inside each one
    const groups = {}, keys = [];
    order.forEach((q) => { const k = q.subtopic || ''; if (!groups[k]) { groups[k] = []; keys.push(k); } groups[k].push(q); });
    const mixed = [];
    for (let i = 0; mixed.length < order.length; i++) keys.forEach((k) => { if (groups[k][i]) mixed.push(groups[k][i]); });
    const chosen = []; let total = 0;
    mixed.forEach((q) => { const m = A.qMarks(q); if (total < target - 1 && total + m <= target + 2) { chosen.push(q); total += m; } });
    // still well short, because the questions left are long: add the shortest one that is left
    if (total < target * 0.85) {
      const left = mixed.filter((q) => chosen.indexOf(q) < 0).sort((a, b) => A.qMarks(a) - A.qMarks(b));
      if (left.length) { chosen.push(left[0]); total += A.qMarks(left[0]); }
    }
    chosen.sort((a, b) => A.qRating(a) - A.qRating(b) || A.qMarks(a) - A.qMarks(b));
    return { qs: chosen, marks: total, have, count: pool.length, short: have < target, minutes: Math.ceil(total * pace(f.subjectId) * factor()) };
  };

  /* ---------- the paper you are sitting ---------- */
  const P = () => {
    if (A.ui.paper === undefined) { try { A.ui.paper = JSON.parse(localStorage.getItem(SAVE_KEY) || 'null'); } catch (e) { A.ui.paper = null; } }
    return A.ui.paper;
  };
  const keep = () => { try { if (A.ui.paper) localStorage.setItem(SAVE_KEY, JSON.stringify(A.ui.paper)); else localStorage.removeItem(SAVE_KEY); } catch (e) { /* storage full or blocked */ } };
  // the questions are looked up by id each time, so a sync that swaps in a new copy of the bank cannot break a paper
  const qsOf = (p) => p.ids.map((id) => A.state.questions.find((q) => q.id === id)).filter(Boolean);

  const sel = () => {
    if (!A.ui.psel) {
      const s = A.subject('maths') || A.state.subjects[0];
      A.ui.psel = { subject: s.id, topic: '', sub: '', source: '', marks: 50 };
    }
    const x = A.ui.psel, s = A.subject(x.subject) || A.state.subjects[0];
    if (!s.topics.some((t) => t.id === x.topic)) x.topic = best(s);
    return x;
  };
  // the topic with the most paper marks in the bank
  const best = (s) => { let id = s.topics[0].id, n = -1; s.topics.forEach((t) => { const m = A.paperPool({ subjectId: s.id, topicId: t.id }).reduce((a, q) => a + A.qMarks(q), 0); if (m > n) { n = m; id = t.id; } }); return id; };
  A.acts.pSel = (el) => {
    const x = sel(), k = el.dataset.k, v = el.dataset.v != null ? el.dataset.v : el.value;
    if (k === 'subject') { x.subject = v; x.topic = best(A.subject(v)); x.sub = ''; x.source = ''; }
    else if (k === 'topic') { x.topic = v; x.sub = ''; x.source = ''; }
    else if (k === 'marks') x.marks = parseInt(v, 10) || 50;
    else x[k] = v;
    A.render();
  };

  const seg = (k, items, cur) => `<div class="seg" role="group" aria-label="${k}">${items.map((i) => `<button class="${String(i[0]) === String(cur) ? 'on' : ''}" data-act="pSel" data-k="${k}" data-v="${i[0]}">${i[1]}</button>`).join('')}</div>`;

  /* ---------- the picker ---------- */
  A.routes.papers = {
    render() {
      const x = sel(), s = A.subject(x.subject), t = A.topic(x.topic), live = P();
      const plan = A.paperPlan({ subjectId: x.subject, topicId: x.topic, sub: x.sub, source: x.source, marks: x.marks });
      const subs = A.subtopicsOf(x.subject, x.topic).map((z) => [z[0], A.paperPool({ subjectId: x.subject, topicId: x.topic, sub: z[0] }).length]).filter((z) => z[1]);
      const sources = A.paperSources(x.subject, x.topic);
      let status;
      if (!plan.count) status = `<b style="color:var(--amber);font-weight:500">No Exam style questions for this pick yet.</b> A topic paper uses only Exam style questions with a mark scheme, not Skill drills.${(() => { const k = A.qPool({ subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: 'exam', style: 'skill' }).length; return k ? ' This pick has ' + k + ' Skill ' + (k === 1 ? 'question' : 'questions') + ', which Qualifying serves.' : ''; })()} Make a prompt below, ask Claude, and paste the reply into the <a href="#/questions">question bank</a>.`;
      else if (plan.short) status = `This pick only has ${plural(plan.count, 'Exam style question')}, worth ${plural(plan.have, 'mark')}, so the paper is all of them: <b style="color:var(--text);font-weight:500">${plural(plan.marks, 'mark')}</b> instead of ${x.marks}. Add more questions to get a full-length paper.`;
      else status = `${plural(plan.count, 'written question')} here, worth ${plural(plan.have, 'mark')}. This paper uses ${plural(plan.qs.length, 'question')} for <b style="color:var(--text);font-weight:500">${plural(plan.marks, 'mark')}</b>. A new set is picked each time you start.`;
      const ex = Number((A.state.prefs || {}).extra) || 0;
      const past = (A.state.papers || []).slice().sort((a, b) => b.ts - a.ts).slice(0, 8).map((z) => { const tp = A.topic(z.topicId), pc = z.marks ? Math.round((z.got / z.marks) * 100) : 0; return `<a class="line" href="#/papers/result?id=${z.id}" style="text-decoration:none"><span style="width:10px;height:10px;border-radius:3px;background:${tp ? tp.subject.color : 'var(--muted)'}"></span><span style="flex:1 1 220px;font-size:16px">${esc(tp ? tp.topic.name : '')}${z.sub ? ' <span class="mono muted" style="font-size:11px">' + esc(z.sub.toUpperCase()) + '</span>' : ''}</span><span class="mono muted" style="font-size:12px">${esc(new Date(z.ts).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }))}</span><span class="num" style="font-size:16px">${z.got}/${z.marks}</span><span class="tag2 ${pc >= 70 ? 'ok' : pc < 40 ? 'rust' : ''}">${pc}%</span></a>`; }).join('');
      return `<section><div class="label">Topic papers</div><h1 class="h1" style="margin-top:6px">One topic. <em>A real paper.</em></h1><p class="soft" style="font-size:16px;line-height:1.55;margin-top:12px;max-width:620px">Pick a topic and sit a paper on just that topic, laid out like the exam: marks on every question, a total, a time allowance, then the mark scheme at the end. Tick the marks you earned and it is scored and rated.</p></section>
        ${live ? `<section class="panel out" style="gap:10px"><div class="label">Paper in progress</div><p class="note" style="margin:0">${esc((A.topic(live.topicId) || { topic: { name: '' } }).topic.name)}, ${plural(live.marks, 'mark')}, started ${esc(new Date(live.start).toLocaleString('en-GB', { weekday: 'short', hour: '2-digit', minute: '2-digit' }))}.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn sm" href="#/papers/${live.phase === 'mark' ? 'mark' : 'sit'}">Carry on</a><button class="btn ghost sm" data-act="pDrop">Throw it away</button></div></section>` : ''}
        <section class="panel" style="gap:18px">
          <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Subject</span>${seg('subject', A.state.subjects.map((z) => [z.id, esc(z.name)]), x.subject)}</div>
          <div class="fr"><label class="f" style="flex:2 1 300px">Topic<select data-act="pSel" data-k="topic">${A.topicOptions(x.subject, x.topic)}</select></label>
            <label class="f" style="flex:1 1 220px">Sub-topic<select data-act="pSel" data-k="sub"><option value="">Whole topic</option>${subs.map((z) => `<option value="${esc(z[0])}" ${z[0] === x.sub ? 'selected' : ''}>${esc(z[0])} (${z[1]})</option>`).join('')}</select></label>
            ${sources.length ? `<label class="f" style="flex:1 1 200px">Source<select data-act="pSel" data-k="source"><option value="">Any source</option>${sources.map((z) => `<option value="${esc(z[0])}" ${z[0] === x.source ? 'selected' : ''}>${esc(z[0])} (${z[1]})</option>`).join('')}</select></label>` : ''}</div>
          <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Length</span>${seg('marks', A.PAPER_SIZES.map((m) => [m, m + ' marks']), x.marks)}</div>
          <p class="note" style="margin:0">${status}</p></section>
        <section class="row" style="align-items:stretch"><div class="panel col" style="flex:1 1 320px"><span class="label">This paper</span>
          <div class="line"><span style="flex:1">${esc(s.name)} (${esc(s.board)})</span><span class="mono muted">${esc(t ? t.topic.name : '')}</span></div>
          <div class="line"><span style="flex:1">Total marks</span><span class="num">${plan.marks}</span></div>
          <div class="line"><span style="flex:1">Time allowed</span><span class="num">${plan.minutes} min</span></div>
          <p class="note">Timed at the real paper's pace (${pace(x.subject)} minutes a mark)${ex ? ', plus your ' + ex + '% extra time' : ''}. Questions run from easiest to hardest. Work on paper, then open the mark scheme.</p></div></section>
        <section class="row"><div style="flex:1 1 300px"><button class="btn" style="min-height:56px;font-size:17px" data-act="pStart" ${plan.qs.length ? '' : 'disabled'}>Start the paper</button></div>${!plan.count || plan.short ? `<div style="flex:1 1 300px"><button class="btn ghost" style="min-height:56px" data-act="pPrompt">Make a Claude prompt for more</button></div>` : ''}</section>
        <div id="pPromptOut"></div>
        <section class="panel col"><h2 class="label">Your papers</h2>${past || '<p class="note">None yet.</p>'}</section>`;
    }
  };
  A.acts.pPrompt = () => {
    const x = sel(), t = A.topic(x.topic);
    if (!t || !A.questionPrompt) return;
    const text = A.questionPrompt({ subjectId: x.subject, topicName: t.topic.name, sub: x.sub, n: 10, fmt: 'exam', style: 'exam', band: 'exam' });
    const out = document.getElementById('pPromptOut');
    if (out) out.innerHTML = `<section class="panel" style="gap:12px"><span class="label">Prompt for 10 Exam style questions</span><textarea readonly rows="9" id="pPromptText" style="font-family:var(--mono);font-size:12px" aria-label="Prompt to paste into Claude">${esc(text)}</textarea><div><button class="btn sm" data-act="pCopy">Copy prompt</button></div><p class="note" style="margin:0">Paste it into Claude, then paste the reply into the <a href="#/questions">question bank</a>. With the connector on, ask Claude to send them with add_questions instead.</p></section>`;
  };
  A.acts.pCopy = () => {
    const el = document.getElementById('pPromptText'); if (!el) return;
    const done = () => A.toast('Copied');
    const fb = () => { el.select(); try { document.execCommand('copy'); done(); } catch (e) { A.toast('Select the text and copy it'); } };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(el.value).then(done, fb); else fb();
  };
  A.acts.pStart = () => {
    const x = sel(), plan = A.paperPlan({ subjectId: x.subject, topicId: x.topic, sub: x.sub, source: x.source, marks: x.marks });
    if (!plan.qs.length) { A.toast('No questions for this pick yet'); return; }
    A.ui.paper = { subjectId: x.subject, topicId: x.topic, sub: x.sub, source: x.source, ids: plan.qs.map((q) => q.id), marks: plan.marks, limit: plan.minutes * 60000, start: Date.now(), end: 0, phase: 'sit', ticks: {} };
    keep(); location.hash = '#/papers/sit';
  };
  A.acts.pDrop = () => { A.ui.paper = null; keep(); A.render(); };

  /* ---------- the paper itself ---------- */
  const paperHead = (p) => {
    const s = A.subject(p.subjectId), t = A.topic(p.topicId);
    return `<div class="ppr-head"><div class="mono muted" style="font-size:12px;letter-spacing:0.12em">ARETÉ TOPIC PAPER. ${esc(s.board.toUpperCase())} STYLE</div><h1 class="ppr-title">${esc(s.name)}: ${esc(t ? t.topic.name : '')}</h1>${p.sub ? `<div class="mono muted">${esc(p.sub)}</div>` : ''}
      <div class="ppr-meta"><span>Total marks <b>${p.marks}</b></span><span>Time allowed <b>${mins(p.limit)} min</b></span><span>Questions <b>${p.ids.length}</b></span></div></div>`;
  };
  const qBlock = (q, n) => {
    const total = A.qMarks(q);
    const parts = q.parts ? q.parts.map((pt) => `<div class="ppr-part"><b>(${esc(pt.label)})</b><span class="math" style="flex:1">${A.mathHtml(A.stripMarks(pt.q))}</span><span class="ppr-m">(${partMarks(pt)})</span></div>`).join('') : '';
    return `<article class="ppr-q"><div class="ppr-qn">${n}.</div><div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:12px">
      <div class="ppr-qt">${A.mathHtml(A.stripMarks(q.q))}${q.parts ? '' : `<span class="ppr-m">(${total})</span>`}</div>${q.diagram ? A.diagramHtml(q.diagram) : ''}${A.codeHtml ? A.codeHtml(q.code) : ''}${parts}
      <div class="ppr-tot">(Total for Question ${n} is ${plural(total, 'mark')})</div></div></article>`;
  };
  A.paperQ = qBlock; // Ranked laps and the stewards use the same layout (quali2.js A.qBody, ranked.js)
  const noPaper = '<section class="panel"><h2 class="label">No paper running</h2><a class="btn" href="#/papers">Back to Topic papers</a></section>';
  const timerBar = (p) => `<section class="ppr-bar"><span class="mono muted" style="font-size:12px">${p.phase === 'mark' ? 'MARKING' : 'TIME LEFT'}</span><span class="timer" id="pp-clock" style="font-size:24px">--</span><span class="mono muted" style="font-size:12px;margin-left:auto">${plural(p.marks, 'MARK').toUpperCase()}</span></section>`;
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
      return `${timerBar(p)}<section class="panel ppr" style="gap:22px">${paperHead(p)}
        <ul class="ppr-rules"><li>Answer every question. Work on paper and show your working.</li><li>The marks for each question and part are in brackets.</li><li>When you finish, or the time runs out, open the mark scheme and mark your own answers.</li></ul>
        ${qs.map((q, i) => qBlock(q, i + 1)).join('')}<div class="ppr-end mono muted">END OF PAPER. TOTAL ${p.marks} MARKS</div></section>
        <section class="row"><div style="flex:1 1 300px"><button class="btn" style="min-height:56px;font-size:17px" data-act="pFinish">Finished. Show the mark scheme</button></div></section>`;
    },
    mount() { const p = P(); if (!p) return; tickClock(p); A.ui.intervals.push(setInterval(() => tickClock(p), 500)); }
  };
  A.acts.pFinish = () => { const p = P(); if (!p) return; p.end = Date.now(); p.phase = 'mark'; keep(); location.hash = '#/papers/mark'; };

  /* ---------- the mark scheme, ticked by you ---------- */
  const qGot = (p, q) => A.earned(q, p.ticks[q.id] || {});
  A.routes['papers/mark'] = {
    render() {
      const p = P();
      if (!p) return noPaper;
      if (p.phase !== 'mark') { location.replace('#/papers/sit'); return ''; }
      const qs = qsOf(p), got = qs.reduce((a, q) => a + qGot(p, q), 0);
      const blocks = qs.map((q, i) => {
        const g = qGot(p, q), m = A.qMarks(q);
        return `<article class="panel" style="gap:12px"><div class="qhead"><span class="mono">QUESTION ${i + 1}${q.subtopic ? '. ' + esc(q.subtopic.toUpperCase()) : ''}${q.source ? '. ' + esc(q.source.toUpperCase()) : ''}</span><span class="tag2 ${g >= m ? 'ok' : ''}">${g} of ${plural(m, 'mark')}</span></div>
          <details><summary class="note" style="cursor:pointer">Show the question again</summary><div style="margin-top:10px">${qBlock(q, i + 1)}</div></details>
          <div style="display:flex;flex-direction:column;gap:8px">${A.qSchemeRows(q, p.ticks[q.id] || {}, 'pTick', ` data-q="${esc(q.id)}"`)}</div>
          ${q.explanation ? `<div class="note" style="margin:0">${A.mathHtml(q.explanation)}</div>` : ''}
          <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn ghost sm" data-act="pAll" data-q="${esc(q.id)}">Full marks</button><button class="btn ghost sm" data-act="pNone" data-q="${esc(q.id)}">No marks</button></div></article>`;
      }).join('');
      return `${timerBar(p)}<section><div class="label">Mark scheme</div><h1 class="h1" style="margin-top:6px">Mark it <em>honestly.</em></h1><p class="soft" style="font-size:16px;line-height:1.55;margin-top:12px;max-width:620px">Tap each mark you earned. Method marks need the method shown. An A mark that depends on an M mark needs that M mark too.</p></section>
        ${blocks}
        <section class="panel" style="gap:12px;position:sticky;bottom:12px;z-index:2"><div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap"><span class="label" style="flex:1">Running total</span><span class="num" id="pp-total" style="font-size:24px">${got} / ${p.marks}</span><button class="btn" data-act="pSubmit">Submit marks</button></div></section>`;
    },
    mount() { const p = P(); if (p) tickClock(p); }
  };
  const setTicks = (id, all) => { const p = P(), q = A.state.questions.find((z) => z.id === id); if (!p || !q) return; const t = {}; if (all) A.qRows(q).forEach((r, i) => { if (rowMarks(r) && !/^ALT\b/i.test(r[0] || '')) t[i] = true; }); p.ticks[id] = t; keep(); A.render(); };
  A.acts.pTick = (el) => { const p = P(); if (!p) return; const t = p.ticks[el.dataset.q] = p.ticks[el.dataset.q] || {}; t[+el.dataset.i] = !t[+el.dataset.i]; keep(); A.render(); };
  A.acts.pAll = (el) => setTicks(el.dataset.q, true);
  A.acts.pNone = (el) => setTicks(el.dataset.q, false);

  // scored like a Qualifying lap: each question is a game against its rating, so the topic rating moves,
  // and each question's own rating, rest time and missed flag are updated by A.markQuestion
  A.acts.pSubmit = () => {
    const p = P(); if (!p) return;
    const qs = qsOf(p), now = Date.now();
    if (!qs.length) { A.ui.paper = null; keep(); location.hash = '#/papers'; return; }
    const res = qs.map((q) => { const g = qGot(p, q), m = A.qMarks(q); return { q, got: g, marks: m, score: g / m }; });
    const before = A.topicNow(p.topicId).r, games = res.map((x) => ({ opp: A.qRating(x.q), score: x.score, w: A.retryW(x.q) }));
    const rated = A.play(p.topicId, games, now);
    A.lapDone(p.topicId);
    res.forEach((x) => { A.markQuestion(x.q, before, x.score); x.q.paperAt = now; });
    const used = Math.max(1000, (p.end || now) - p.start), marks = res.reduce((a, x) => a + x.marks, 0), got = res.reduce((a, x) => a + x.got, 0);
    const match = { id: A.uid(), ts: now, subjectId: p.subjectId, topicId: p.topicId, n: games.length, correct: Math.round(res.reduce((a, x) => a + x.score, 0)), band: 'mixed', opp: games.reduce((a, g) => a + g.opp, 0) / games.length, before: rated.before, after: rated.after, delta: rated.after - rated.before, minutes: Math.max(1, mins(used)), tyre: '', source: 'paper', laps: '' };
    A.state.matches.push(match);
    const paper = { id: A.uid(), ts: now, subjectId: p.subjectId, topicId: p.topicId, sub: p.sub || '', source: p.source || '', marks, got, time: used, limit: p.limit, matchId: match.id,
      qres: res.map((x) => ({ id: x.q.id, q: String(x.q.q).slice(0, 220), subtopic: x.q.subtopic || '', got: x.got, marks: x.marks })) };
    A.state.papers = (A.state.papers || []).concat(paper);
    A.snapshot(now); A.save(); A.ui.paper = null; keep();
    location.hash = '#/papers/result?id=' + paper.id;
  };

  /* ---------- the result ---------- */
  A.routes['papers/result'] = {
    render(q) {
      const z = (A.state.papers || []).find((x) => x.id === q.id);
      if (!z) return '<section class="panel"><h2 class="label">Paper not found</h2><a class="btn" href="#/papers">Back to Topic papers</a></section>';
      const t = A.topic(z.topicId), m = A.state.matches.find((x) => x.id === z.matchId), pc = z.marks ? Math.round((z.got / z.marks) * 100) : 0;
      const bySub = {}; z.qres.forEach((x) => { const k = x.subtopic || 'Other'; bySub[k] = bySub[k] || [0, 0]; bySub[k][0] += x.got; bySub[k][1] += x.marks; });
      const subRows = Object.keys(bySub).sort((a, b) => bySub[a][0] / bySub[a][1] - bySub[b][0] / bySub[b][1]).map((k) => { const v = bySub[k], r = Math.round((v[0] / v[1]) * 100); return `<div class="line"><span style="flex:1 1 200px">${esc(k)}</span><span class="num" style="font-size:15px">${v[0]}/${v[1]}</span><span class="tag2 ${r >= 70 ? 'ok' : r < 40 ? 'rust' : ''}">${r}%</span></div>`; }).join('');
      const rows = z.qres.map((x, i) => `<div class="line" style="align-items:flex-start"><span class="tag2 ${x.got >= x.marks ? 'ok' : x.got ? '' : 'rust'}" style="min-width:34px;text-align:center">${i + 1}</span><div style="flex:1 1 300px;min-width:0;font-size:15px">${A.mathHtml(A.stripMarks(x.q))}</div><span class="num" style="font-size:14px">${x.got}/${x.marks}</span></div>`).join('');
      const over = z.time > z.limit;
      return `<section><div class="label">Topic paper. ${esc(t ? t.subject.name : '')}</div><h1 class="h1" style="margin-top:6px">${esc(t ? t.topic.name : '')}</h1></section>
        <section class="row" style="align-items:stretch">
          <div class="panel col out" style="flex:1 1 260px"><span class="label">Score</span><div class="timer" style="font-size:clamp(44px,8vw,80px)">${z.got}<span class="muted" style="font-size:0.5em"> / ${z.marks}</span></div><div class="note">${pc}% of the marks.</div></div>
          <div class="panel col" style="flex:1 1 260px"><span class="label">Time</span><div class="line"><span style="flex:1">Used</span><span class="num">${mins(z.time)} min</span></div><div class="line"><span style="flex:1">Allowed</span><span class="num">${mins(z.limit)} min</span></div><p class="note" style="margin:0;${over ? 'color:var(--down)' : ''}">${over ? 'Over time by ' + mins(z.time - z.limit) + ' min. Speed is part of the exam too.' : 'Inside the time.'}</p></div>
          <div class="panel col" style="flex:1 1 260px"><span class="label">Topic rating</span>${m ? `<div class="timer" style="font-size:36px">${A.fmt(m.after)}</div><div class="note" style="color:${m.delta >= 0 ? 'var(--up)' : 'var(--down)'}">${m.delta >= 0 ? '+' : ''}${Math.round(m.delta)} from this paper</div>` : '<p class="note">Not rated.</p>'}</div></section>
        <section class="panel col"><h2 class="label">By sub-topic, weakest first</h2>${subRows}</section>
        <section class="panel col"><h2 class="label">Question by question</h2>${rows}<p class="note">Questions you dropped marks on rest for a while, then come back in Qualifying, the same as a missed lap question.</p></section>
        <section class="row"><a class="btn" href="#/papers">Another paper</a><a class="btn ghost" href="#/quali">Qualifying</a></section>`;
    }
  };
})();
