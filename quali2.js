/* Qualifying: pick a subject, topic, sub-topic and format, then run a Normal lap or a Ranked weekend.
   This file is the picker page, the shared helpers, the Normal lap and its result. Ranked is in ranked.js. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const PREF = () => A.state.prefs || (A.state.prefs = { extra: 0, pen: 90 });
  const factor = () => 1 + (Number(PREF().extra) || 0) / 100;
  const PAR_MCQ = 50, SEC_PER_MARK = 72;
  // A missed mark has to cost more than the time it takes to earn one (par is 72 seconds a mark, 50 a multiple choice question).
  // With the old 15 and 5 second penalties, skipping every question took pole. Older saved settings below the floor read as the default.
  const PEN_MCQ = 60, PEN_MIN = 60, PEN_DEFAULT = 90;
  const penExam = () => { const p = Number(PREF().pen); return p >= PEN_MIN ? p : PEN_DEFAULT; };
  const fmtT = (sec) => { if (sec < 0) sec = 0; const t = Math.round(sec * 10), m = Math.floor(t / 600), s = (t % 600) / 10; return m + ':' + (s < 10 ? '0' : '') + s.toFixed(1); };
  const rowMarks = (r) => (r[0] ? r[0].split(/\s+/).reduce((a, c) => { const m = c.match(/(\d+)/); return a + (m ? parseInt(m[1], 10) : /^ALT$/i.test(c) ? 0 : 1); }, 0) : 0);
  const parOf = (q) => (A.fmtOf(q) === 'mcq' ? PAR_MCQ : A.qMarks(q) * SEC_PER_MARK);
  // No marks at all on an exam question also adds its par time, as if you had sat it at exam pace and still scored nothing.
  // Without it, skipping a hard question cost about what the rivals lose by attempting it, so a 0 mark lap could still qualify P3.
  // roster.js charges the rivals the same way.
  const blankPen = (q, got) => (A.fmtOf(q) === 'exam' && !(got > 0) ? parOf(q) : 0);

  /* ---------- the field comes from roster.js: ratings against question difficulty ---------- */
  // questions you have not seen in the last two weeks, unless that would leave too few
  // how long before a question you got right can come back. Economics repeats sooner, because the same chain is what you drill.
  A.coolDays = (sid) => { const c = (A.state.prefs || {}).cool || {}; return c[sid] != null ? Number(c[sid]) : sid === 'econ' ? 1 : 14; };
  A.acts.setCool = (el) => { A.state.prefs = A.state.prefs || { extra: 0, pen: 90 }; A.state.prefs.cool = A.state.prefs.cool || {}; A.state.prefs.cool[el.dataset.id] = Number(el.value); A.save(); A.toast('Saved'); };
  // Is a question ready to be served? New ones are. One you got right waits for the cooldown above.
  // One you got wrong waits until A.missDue says so (a few laps and a day or more, see bank.js), then it is allowed back early.
  const ready = (z, withMissed) => {
    if (!z.lastSeen) return true;
    if (z.miss) return !!withMissed && A.missDue(z);
    return Date.now() - z.lastSeen > A.coolDays(z.subjectId) * 86400000;
  };
  // questions that are ready, unless that would leave too few. Then the whole pool comes back, ready ones first,
  // then the longest rested, and wrong answers that are still resting last. Callers add notReady() to their sort, so those only fill gaps.
  const fresh = (pool, need, withMissed) => {
    const f = pool.filter((z) => ready(z, withMissed));
    if (f.length >= need) return f;
    const rest = pool.filter((z) => f.indexOf(z) < 0).sort((a, b) => (a.miss ? 1 : 0) - (b.miss ? 1 : 0) || (a.lastSeen || 0) - (b.lastSeen || 0));
    return f.concat(rest);
  };
  // a sort penalty that keeps questions that are not ready behind ready ones. Resting wrong answers sit behind everything.
  const notReady = (z) => (ready(z, true) ? 0 : z.miss ? 20000 : 10000);
  A.qx = { PREF, factor, fmtT, rowMarks, parOf, PEN_MCQ, PAR_MCQ, PEN_DEFAULT, penExam, fresh, notReady, blankPen };
  // where a finished lap would sit among the 22 cars
  const benchPos = (subjectId, qs, eff, penX, seedKey) => {
    const w = A.rollWeekend(subjectId, A.subjectRating(A.subject(subjectId)) || 1500, seedKey), ids = w.cars.map((c) => c.id);
    return { pos: 1 + A.fieldLaps(w, ids, qs, 0, penX, PEN_MCQ, parOf).filter((z) => z.t < eff).length, cars: 22 };
  };

  /* ---------- picking ---------- */
  const mostQuestions = (s) => { let best = s.topics[0].id, n = -1; s.topics.forEach((t) => { const c = A.state.questions.filter((q) => q.topicId === t.id).length; if (c > n) { n = c; best = t.id; } }); return best; };
  const sel = () => {
    if (!A.ui.qsel) {
      const sug = A.suggest(), s = A.subject('maths') || A.state.subjects[0];
      A.ui.qsel = { mode: 'normal', subject: s.id, topic: mostQuestions(s), sub: '', fmt: 'exam', n: 5, rsize: 'standard', retry: '' };
      if (sug && A.state.questions.some((q) => q.topicId === sug.topic.id)) { A.ui.qsel.subject = sug.subject.id; A.ui.qsel.topic = sug.topic.id; }
    }
    const x = A.ui.qsel, s = A.subject(x.subject) || A.state.subjects[0];
    if (!s.topics.some((t) => t.id === x.topic)) x.topic = mostQuestions(s);
    return x;
  };
  A.acts.qSel = (el) => {
    const x = sel(), k = el.dataset.k, v = el.dataset.v != null ? el.dataset.v : el.value;
    if (k === 'subject') { x.subject = v; x.topic = mostQuestions(A.subject(v)); x.sub = ''; }
    else if (k === 'topic') { x.topic = v; x.sub = ''; }
    else if (k === 'n') x.n = parseInt(v, 10) || 5;
    else x[k] = v;
    if (x.mode === 'ranked' && x.fmt === 'cards') x.fmt = 'exam';
    A.render();
  };

  /* ---------- the ranked plan, shown on the page and used by ranked.js ---------- */
  // Q1, Q2 and Q3 are picked by difficulty, not by thirds of your bank: about B, A and A* level questions.
  // share: how much should be Exam style (A.examShare). Questions of the other style sort a little further from the target.
  A.rankedPlan = (pool0, fmt, size, share) => {
    if (share == null) share = 0.5;
    const need = size === 'quick' ? 3 : fmt === 'exam' ? 3 : 9;
    if (pool0.length < need) return { error: (size === 'quick' ? 'A quick weekend needs at least 3 questions here.' : fmt === 'exam' ? 'Ranked needs at least 3 exam questions here.' : 'Ranked multiple choice needs at least 9 questions here.') + ' You have ' + pool0.length + '.' };
    const pool = fresh(pool0, need * 2, true), used = {}, shuffle = (a) => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); const t = b[i]; b[i] = b[j]; b[j] = t; } return b; };
    const budget = size === 'quick' ? [1, 1, 1] : fmt === 'exam' ? [6, 8, 10] : (pool0.length >= 12 ? [3, 4, 5] : [3, 3, 3]), byMarks = size !== 'quick' && fmt === 'exam';
    const pick = (s) => {
      const want = budget[s], target = A.SEG_Q[s], out = []; let got = 0;
      // nearest to the target difficulty first, with a little shuffle among near ties
      shuffle(pool).sort((a, b) => notReady(a) - notReady(b) + Math.abs(A.qRating(a) - target) - Math.abs(A.qRating(b) - target) + A.styleBias(a, share) - A.styleBias(b, share) + (Math.random() - 0.5) * 60).forEach((z) => { if (used[z.id] || got >= want) return; used[z.id] = 1; out.push(z); got += byMarks ? A.qMarks(z) : 1; });
      return { qs: out, got, want };
    };
    const main = [pick(0), pick(1), pick(2)];
    if (main.some((s) => !s.qs.length)) return { error: 'Not enough questions to fill all three segments.' };
    // a second set for Q1 and Q3, from the questions that are left, at the same difficulty
    const alts = [pick(0), null, pick(2)].map((s) => (s && s.qs.length && (byMarks ? s.got >= s.want * 0.6 : s.qs.length >= Math.min(s.want, 3)) ? s.qs : null));
    const f = factor(), top = main[2].qs.reduce((a, z) => a + A.qRating(z), 0) / main[2].qs.length;
    return {
      warn: top < A.SEG_Q[2] - 150 ? 'Your hardest questions here are rated about ' + Math.round(top) + '. Q3 should be around ' + A.SEG_Q[2] + ', so pole is easier than it should be. Add harder questions.' : '',
      retry: { q1: !!alts[0], q3: !!alts[2] },
      segs: main.map((m, i) => {
        const qs = m.qs, par = qs.reduce((a, z) => a + parOf(z), 0), marks = qs.reduce((a, z) => a + A.qMarks(z), 0), alt = alts[i];
        return { qs, par, marks, limit: par * 2.5 * f, cut: A.CUTS[i], cars: A.SEG_CARS[i], alt, altPar: alt ? alt.reduce((a, z) => a + parOf(z), 0) : 0, altMarks: alt ? alt.reduce((a, z) => a + A.qMarks(z), 0) : 0 };
      })
    };
  };

  /* ---------- the Qualifying page ---------- */
  const seg = (k, items, cur) => `<div class="seg" role="group" aria-label="${k}">${items.map((i) => `<button class="${i[0] === cur ? 'on' : ''}" data-act="qSel" data-k="${k}" data-v="${i[0]}"${i[2] ? ' disabled' : ''}>${i[1]}</button>`).join('')}</div>`;
  A.routes.quali = {
    render(q) {
      const x = sel(), s = A.subject(x.subject), ranked = x.mode === 'ranked';
      const fmts = [['exam', 'Exam questions'], ['mcq', 'Multiple choice'], ['cards', 'Quali cards', ranked]];
      const pool = x.fmt === 'cards' ? [] : A.qPool({ subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: x.fmt, noTrace: ranked });
      const subs = A.subtopicsOf(x.subject, x.topic), have = pool.length;
      let plan = null, avail;
      if (x.fmt === 'cards') { const n = A.fc ? A.fc.sprintIds(x.deck || '').length : 0; avail = n ? `${n} ${n === 1 ? 'card' : 'cards'} ready: due cards first, then today's new cards. A card sprint clears up to 20 against the clock, and each answer is scheduled like a normal Anki review.` : 'No cards are due or new in this deck today. Add or import cards on the Cards page.'; avail += ' <a href="#/cards">Open the Cards page</a>, or <a href="#/cards/reset">reset all cards</a> to make every card new again.'; }
      else if (!have) avail = 'No questions for this pick yet. Ask your Claude for some, then add them in Settings, under Question bank.';
      else avail = `${have} ${have === 1 ? 'question' : 'questions'} in your bank for this pick.`;
      if (ranked && have) { plan = A.rankedPlan(pool, x.fmt, x.rsize, A.examShare(x.topic)); if (plan.error) avail = plan.error; }
      const f = factor(), ex = Number(PREF().extra) || 0;
      let mixNote = '';
      if (!ranked && x.fmt === 'exam' && have) {
        const nEx = pool.filter((z) => A.styleOf(z) === 'exam').length, sh = A.examShare(x.topic), r = Math.round(A.topicNow(x.topic).r);
        mixNote = `<p class="note"><b style="color:var(--text);font-weight:500">Skill and Exam style.</b> ${x.retry === 'on' ? 'Retry missed serves what you missed, in either style.' : `This topic is rated ${r}, so about ${Math.round(sh * 100)}% of a lap is Exam style and the rest is Skill drills. The more you improve, the more Exam style you get.`} This pick has ${have - nEx} Skill and ${nEx} Exam style.</p>`;
      }
      let right;
      if (ranked) {
        right = `<div class="panel col" style="flex:1 1 320px"><span class="label">The weekend</span>${plan && plan.segs ? plan.segs.map((g, i) => `<div class="line"><span style="flex:1"><b style="font-weight:500">Q${i + 1}</b> &nbsp;${x.fmt === 'exam' ? g.marks + ' marks' : g.qs.length + ' questions'}</span><span class="num">${fmtT(g.limit).replace(/\.\d$/, '')}</span><span class="tag2">${g.cut ? 'top ' + g.cut : 'pole fight'}</span></div>`).join('') : '<p class="note">Pick a topic with enough questions to see the three segments.</p>'}
          <p class="note">${ex ? 'Your ' + ex + '% extra time is added to every limit, and your clock is divided by the same amount before it is ranked.' : 'You have no extra time set. Add it in Settings under Qualifying.'} 22 cars. Q1 cuts to 16, Q2 to 10, then Q3 decides pole. The time limit is generous, because this is about speed. The 21 rivals and your ghost are simulated from their ratings against how hard each question is.${plan && plan.warn ? ' <b style="color:var(--amber);font-weight:500">' + esc(plan.warn) + '</b>' : ''}</p>${plan && plan.segs ? `<p class="note"><b style="color:var(--text);font-weight:500">Second attempts.</b> ${plan.retry.q1 && plan.retry.q3 ? 'You get a second lap in Q1 and in Q3 if your time is not good enough, with fresh questions.' : plan.retry.q1 || plan.retry.q3 ? 'Only ' + (plan.retry.q1 ? 'Q1' : 'Q3') + ' has enough questions for a second lap.' : 'Not available for this pick yet. Add more questions here to unlock a second lap in Q1 and Q3.'}</p>` : ''}</div>`;
      } else {
        right = `<div class="panel col" style="flex:1 1 320px"><span class="label">Normal lap</span><label class="f" style="max-width:260px">Questions in the lap<select data-act="qSel" data-k="n">${[1, 2, 3, 5, 8, 10].map((n) => `<option ${n === x.n ? 'selected' : ''}>${n}</option>`).join('')}</select></label>
          <p class="note">No knockouts. Your time sets a position from P1 to P22 on the grid, and on your own grid of past laps. Wrong multiple choice answers add ${PEN_MCQ} seconds. Each mark you miss in an exam question adds ${penExam()} seconds, and a question left on 0 marks also adds its par time (72 seconds a mark). A lap with no marks at all goes to P22.</p>${mixNote}</div>`;
      }
      let banner = '';
      const done = q.done && A.state.qualis.find((z) => z.id === q.done);
      if (done) { const grid = A.qualiGrid(A.qualiKey(done)), pos = grid.findIndex((z) => z.id === done.id) + 1; banner = `<section class="panel out" style="gap:8px"><div class="label">Lap complete</div><div class="timer" style="font-size:clamp(40px,7vw,72px)">${A.time(done.total)}</div><div class="note">P${pos} of ${grid.length} on your own grid.</div></section>`; }
      const lastQ = A.state.qualis.filter((z) => z.mode === 'topic').sort((a, b) => b.ts - a.ts)[0];
      const keys = {}; A.state.qualis.forEach((z) => { const k = A.qualiKey(z); if (!keys[k] || z.total < keys[k].total) keys[k] = z; });
      const poles = Object.keys(keys).map((k) => keys[k]).filter((z) => z.mode !== 'exam').sort((a, b) => b.ts - a.ts).slice(0, 6).map((z) => { const t = z.topicId && A.topic(z.topicId); return `<div class="line"><span style="width:10px;height:10px;border-radius:3px;background:${t ? t.subject.color : 'var(--muted)'}"></span><span style="flex:1 1 220px;font-size:16px">${esc(t ? t.topic.name : z.label)}</span><span class="mono muted" style="font-size:12px">${(z.mode || '').toUpperCase()}${z.n ? ' ' + z.n : ''}</span><span class="num" style="font-size:16px">${A.time(z.total)}</span></div>`; }).join('');
      const weekends = (A.state.ranked || []).slice().sort((a, b) => b.ts - a.ts).slice(0, 5).map((z) => { const t = A.topic(z.topicId); return `<div class="line"><span style="flex:1 1 220px;font-size:16px">${esc(t ? t.topic.name : '')}${z.sub ? ' <span class="mono muted" style="font-size:11px">' + esc(z.sub.toUpperCase()) + '</span>' : ''}</span><span class="tag2 ${z.pole ? 'ok' : ''}">${z.pole ? 'POLE' : 'OUT Q' + z.out}</span><span class="num" style="font-size:14px">${z.finalPos ? 'P' + z.finalPos : ''}</span></div>`; }).join('');
      return `<section><div class="label">Qualifying</div><h1 class="h1" style="margin-top:6px">Set a time. <em>Beat it.</em></h1><p class="soft" style="font-size:16px;line-height:1.55;margin-top:12px;max-width:600px">Choose what to be tested on, then run a Normal lap or a Ranked weekend where you can be knocked out. For a full exam-style paper on one topic, open <a href="#/papers">Topic papers</a>.</p></section>${banner}
        <section class="panel" style="gap:18px"><div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Mode</span>${seg('mode', [['normal', 'Normal'], ['ranked', 'Ranked']], x.mode)}</div>
          <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Subject</span>${seg('subject', A.state.subjects.map((z) => [z.id, esc(z.name)]), x.subject)}</div>
          ${x.fmt === 'cards' ? `<div class="fr"><label class="f" style="flex:2 1 300px">Deck<select data-act="qSel" data-k="deck"><option value="">All decks</option>${(A.fc ? A.fc.deckNames() : []).map((d) => `<option value="${esc(d)}" ${d === x.deck ? 'selected' : ''}>${esc(d.replace(/::/g, ' / '))}</option>`).join('')}</select></label></div>` : `<div class="fr"><label class="f" style="flex:2 1 300px">Topic<select data-act="qSel" data-k="topic">${A.topicOptions(x.subject, x.topic)}</select></label>
            <label class="f" style="flex:1 1 220px">Sub-topic<select data-act="qSel" data-k="sub"><option value="">Any sub-topic</option>${subs.map((z) => `<option value="${esc(z[0])}" ${z[0] === x.sub ? 'selected' : ''}>${esc(z[0])} (${z[1]})</option>`).join('')}</select></label></div>`}
          <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Format</span>${seg('fmt', fmts, x.fmt)}</div>
          ${!ranked && x.fmt !== 'cards' ? `<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Questions</span>${seg('retry', [['', 'Mixed'], ['on', 'Retry missed (' + pool.filter((q) => q.miss).length + ')']], x.retry === 'on' ? 'on' : '')}</div>` : ''}
          ${ranked ? `<div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center"><span class="label">Weekend</span>${seg('rsize', [['standard', 'Standard'], ['quick', 'Quick. 1 question per segment']], x.rsize)}</div>` : ''}
          <p class="note" style="margin:0">${avail}</p></section>
        <section class="row" style="align-items:stretch">${right}</section>
        <section class="row"><div style="flex:1 1 300px"><button class="btn" style="min-height:56px;font-size:17px" data-act="qGo" ${(x.fmt !== 'cards' && (!have || (ranked && (!plan || plan.error)))) ? 'disabled' : ''}>${ranked ? 'Enter Q1' : x.fmt === 'cards' ? 'Start card sprint' : 'Lights out'}</button></div></section>
        <section class="row"><div class="panel col" style="flex:3 1 420px"><h2 class="label">Pole times. Your personal bests</h2>${poles || '<p class="note">No laps yet.</p>'}</div>
          <div class="panel col" style="flex:2 1 300px"><h2 class="label">Ranked weekends</h2>${weekends || '<p class="note">None yet. Pick Ranked above and enter Q1.</p>'}</div></section>`;
    }
  };

  A.acts.qGo = () => {
    const x = sel();
    if (x.fmt === 'cards') { A.fc.start(x.deck || '', true); return; }
    if (x.mode === 'ranked') { A.startRanked(); return; }
    startLap();
  };

  /* ---------- Normal lap ---------- */
  const L = () => A.ui.lap;
  function startLap() {
    const x = sel(), all = A.qPool({ subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: x.fmt });
    if (!all.length) { A.toast('No questions for this pick yet'); return; }
    let pool;
    if (x.retry === 'on') { pool = all.filter((q) => q.miss); if (!pool.length) { A.toast('Nothing you missed to retry here'); return; } }
    else pool = fresh(all, x.n, true);
    const target = A.topicNow(x.topic).r, sorted = pool.map((q) => ({ q, k: notReady(q) + Math.abs(A.qRating(q) - target) + Math.random() * 150 - (q.miss && A.missDue(q) ? 250 : 0) })).sort((a, b) => a.k - b.k).map((z) => z.q);
    // Skill or Exam style: Retry missed takes what you missed. Otherwise the lap mixes the two by the topic rating
    // (A.examShare), from ready questions first, and resting ones only fill gaps.
    let k;
    if (x.retry === 'on') k = sorted.slice(0, x.n);
    else {
      k = A.styleMix(sorted.filter((q) => !notReady(q)), x.n, A.examCount(x.n, A.examShare(x.topic)));
      sorted.forEach((q) => { if (k.length < x.n && k.indexOf(q) < 0) k.push(q); });
    }
    for (let i = k.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); const t = k[i]; k[i] = k[j]; k[j] = t; }
    const now = Date.now();
    A.ui.lap = { subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: x.fmt, qs: k, i: 0, start: now, paused: 0, fbAt: 0, phase: 'ask', res: [], reveal: false, ticks: {}, vals: {} };
    location.hash = '#/quali/lap';
  }
  const qMeta = (q) => { const t = A.topic(q.topicId); return `<div class="qhead"><span class="mono">${esc(t ? t.topic.name : '')}${q.subtopic ? '. ' + esc(q.subtopic) : ''}${q.detail ? ' (' + esc(q.detail) + ')' : ''}. ${A.styleOf(q) === 'exam' ? 'Exam style' : 'Skill'}</span><span class="tag2">${A.qMarks(q)} ${A.qMarks(q) === 1 ? 'mark' : 'marks'}</span></div>`; };
  // the question itself, shared with ranked.js
  A.qBody = (q) => qMeta(q) + `<div class="qtext">${A.mathHtml(A.stripMarks(q.q))}</div>` + (q.diagram ? A.diagramHtml(q.diagram) : '') + A.codeHtml(q.code) +
    (q.parts ? q.parts.map((p) => `<div class="qpart"><b>(${esc(p.label)})</b> <span class="math">${A.mathHtml(A.stripMarks(p.q))}</span> <span class="tag2">[${p.scheme.reduce((a, r) => a + rowMarks(r), 0)}]</span></div>`).join('') : '');
  A.qSchemeRows = (q, ticks, live, attrs) => A.qRows(q).map((r, i) => {
    const m = rowMarks(r), on = !!ticks[i];
    return m ? `<button class="point ${on ? 'on' : ''}" ${live ? `data-act="${live}" data-i="${i}"${attrs || ''}` : 'disabled'}><span class="box">${on ? '&#10003;' : ''}</span><span class="math" style="flex:1">${q.type === 'self' ? '' : `<b class="mono" style="color:var(--accent)">${esc(r[0])}</b> `}${r[2] ? '(' + esc(r[2]) + ') ' : ''}${A.mathHtml(r[1])}</span></button>` : `<div class="note" style="padding:4px 2px">${r[2] ? '(' + esc(r[2]) + ') ' : ''}${A.mathHtml(r[1])}</div>`;
  }).join('');
  A.earned = (q, ticks) => Math.min(A.qMarks(q), A.qRows(q).reduce((a, r, i) => a + (ticks[i] ? rowMarks(r) : 0), 0)); // never more than the question is worth, even if alternative method rows are ticked as well
  A.traceInputs = (q, vals, checked) => {
    const t = q.trace;
    return `<div style="overflow-x:auto"><table class="trace"><thead><tr>${t.cols.map((c) => `<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${t.rows.map((r, ri) => `<tr>${r.map((c, ci) => t.fill.indexOf(ci) < 0 ? `<td>${esc(c)}</td>` : `<td><input data-k="${ri}-${ci}" value="${esc(vals[ri + '-' + ci] || '')}" aria-label="${esc(t.cols[ci])}, row ${ri + 1}" autocomplete="off" ${checked ? 'readonly' : ''} class="${checked ? (norm(vals[ri + '-' + ci]) === norm(c) ? 'ok' : 'bad') : ''}"></td>`).join('')}</tr>`).join('')}</tbody></table></div>` +
      (t.print ? `<div style="margin-top:12px;display:flex;gap:10px;align-items:center;flex-wrap:wrap"><span class="mono">Printed output</span><input data-k="print" value="${esc(vals.print || '')}" aria-label="Printed output" autocomplete="off" style="width:110px" ${checked ? 'readonly' : ''} class="${checked ? (norm(vals.print) === norm(t.print) ? 'ok' : 'bad') : ''}"></div>` : '');
  };
  const norm = (s) => String(s == null ? '' : s).trim().toLowerCase();
  A.traceScore = (q, vals) => { const t = q.trace; let got = 0; t.rows.forEach((r, ri) => t.fill.forEach((ci) => { if (norm(vals[ri + '-' + ci]) === norm(r[ci])) got++; })); if (t.print && norm(vals.print) === norm(t.print)) got++; return got; };

  A.routes['quali/lap'] = {
    render() {
      const r = L();
      if (!r || (r.phase !== 'ask' && r.phase !== 'fb')) return '<section class="panel"><h2 class="label">No lap running</h2><a class="btn" href="#/quali">Back to Qualifying</a></section>';
      const q = r.qs[r.i], t = A.topic(r.topicId), fb = r.phase === 'fb', last = fb ? r.res[r.res.length - 1] : null;
      let body = '';
      if (!fb) {
        if (q.type === 'mcq') body = `<div class="opts">${q.options.map((o, i) => `<button class="opt" data-act="lapMcq" data-i="${i}"><b>${String.fromCharCode(65 + i)}</b><span>${A.mathHtml(o)}</span></button>`).join('')}</div>`;
        else if (q.type === 'num' || q.type === 'short') body = `<form data-form="lapAns" style="display:flex;flex-wrap:wrap;gap:12px"><input name="a" autocomplete="off" required ${q.type === 'num' ? 'inputmode="decimal"' : ''} placeholder="${q.type === 'num' ? 'Your answer as a number' : 'Your answer'}" aria-label="Your answer" style="flex:1 1 240px"><button class="btn" type="submit">Check</button></form>`;
        else if (q.type === 'trace') body = `${A.traceInputs(q, r.vals, false)}<div style="margin-top:16px"><button class="btn" data-act="lapTrace">Check my answers</button></div>`;
        else if (!r.reveal) body = `<div><button class="btn" data-act="lapReveal">Done. Show the mark scheme</button></div><p class="note">Work on paper, as in the exam. Tap when you have finished, then tick the marks you earned.</p>`;
        else body = `<div style="display:flex;flex-direction:column;gap:10px"><span class="label">Tap the marks you earned</span>${A.qSchemeRows(q, r.ticks, 'lapTick')}<div style="margin-top:6px"><button class="btn" data-act="lapMarked">Submit marks</button></div></div>`;
      } else {
        const ok = last.score >= 0.999, part = last.score > 0 && !ok;
        body = `<div class="fbbox ${ok ? 'ok' : part ? 'part' : 'bad'}"><div class="mono" style="color:${ok ? 'var(--up)' : part ? 'var(--amber)' : 'var(--down)'}">${A.fmtOf(q) === 'exam' ? last.got + ' of ' + A.qMarks(q) + ' marks' + (last.pen ? '. +' + last.pen + 's' : '') : ok ? 'Correct' : 'Not quite. +' + PEN_MCQ + 's'}</div>
          ${q.type === 'trace' ? A.traceInputs(q, r.vals, true) : ''}${A.fmtOf(q) === 'exam' && q.type !== 'trace' && last.ticks ? `<div style="display:flex;flex-direction:column;gap:8px">${A.qSchemeRows(q, last.ticks, null)}</div>` : ''}${A.fmtOf(q) === 'mcq' ? `<div style="font-size:16px">Answer: <b>${A.mathHtml(A.answerText(q))}</b></div>` : ''}${q.explanation ? `<div class="note" style="margin:0">${A.mathHtml(q.explanation)}</div>` : ''}</div>
          <div><button class="btn" data-act="lapNext">${r.i + 1 >= r.qs.length ? 'Finish lap' : 'Next question'}</button></div>`;
      }
      return `<section style="display:flex;align-items:center;gap:14px"><div class="bar" style="flex:1" role="img" aria-label="Question ${r.i + 1} of ${r.qs.length}"><i style="width:${((r.i + (fb ? 1 : 0)) / r.qs.length) * 100}%"></i></div><span class="mono muted">${r.i + 1} OF ${r.qs.length}</span><span class="timer" id="lp-total" style="font-size:22px">0:00.000</span></section>
        <section class="panel" style="gap:16px">${A.qBody(q)}${body}</section>`;
    },
    mount() {
      const r = L(); if (!r) return;
      const tick = () => { const el = document.getElementById('lp-total'); if (!el) return; const e = (r.phase === 'fb' ? r.fbAt : Date.now()) - r.start - r.paused, pen = r.res.reduce((a, x) => a + x.pen, 0); el.textContent = A.time(e + pen * 1000); };
      tick(); if (r.phase === 'ask') A.ui.intervals.push(setInterval(tick, 100));
      const tbl = document.querySelector('table.trace');
      if (tbl && r.phase === 'ask') tbl.addEventListener('input', (e) => { if (e.target.dataset.k) r.vals[e.target.dataset.k] = e.target.value; });
      const pr = document.querySelector('input[data-k=print]'); if (pr && r.phase === 'ask') pr.addEventListener('input', (e) => { r.vals.print = e.target.value; });
    }
  };
  function recordLap(r, o) { r.res.push(Object.assign({ pen: 0, score: 0, got: 0 }, o)); r.phase = 'fb'; r.fbAt = Date.now(); A.render(); }
  A.acts.lapMcq = (el) => { const r = L(), q = r.qs[r.i], i = +el.dataset.i; if (r.phase !== 'ask') return; const ok = i === q.answer; recordLap(r, { score: ok ? 1 : 0, got: ok ? 1 : 0, pen: ok ? 0 : PEN_MCQ, ans: q.options[i] }); };
  A.forms.lapAns = (f) => { const r = L(), q = r.qs[r.i]; if (r.phase !== 'ask') return; const ok = A.checkAnswer(q, f.a.value); recordLap(r, { score: ok ? 1 : 0, got: ok ? 1 : 0, pen: ok ? 0 : PEN_MCQ, ans: f.a.value.trim() }); };
  A.acts.lapReveal = () => { L().reveal = true; A.render(); };
  A.acts.lapTick = (el) => { const r = L(); r.ticks[+el.dataset.i] = !r.ticks[+el.dataset.i]; A.render(); };
  A.acts.lapMarked = () => {
    const r = L(), q = r.qs[r.i], total = A.qMarks(q), got = A.earned(q, r.ticks), miss = Math.max(0, total - got);
    recordLap(r, { score: got / total, got, pen: miss * penExam() + blankPen(q, got), ticks: Object.assign({}, r.ticks) });
  };
  A.acts.lapTrace = () => { const r = L(), q = r.qs[r.i], total = A.qMarks(q), got = A.traceScore(q, r.vals); recordLap(r, { score: got / total, got, pen: (total - got) * penExam() + blankPen(q, got) }); };
  A.acts.lapNext = () => {
    const r = L(), now = Date.now();
    if (r.i + 1 >= r.qs.length) { finishLap(r); return; }
    r.paused += now - r.fbAt; r.i++; r.reveal = false; r.ticks = {}; r.vals = {}; r.phase = 'ask'; A.render();
  };

  function finishLap(r) {
    const now = Date.now(), t = A.topic(r.topicId), rawMs = Math.max(1000, r.fbAt - r.start - r.paused);
    const penSec = r.res.reduce((a, x) => a + x.pen, 0), totalMs = rawMs + penSec * 1000;
    const before = A.topicNow(r.topicId).r, games = r.res.map((x, i) => ({ opp: A.qRating(r.qs[i]), score: x.score, w: A.retryW(r.qs[i]) }));
    const res = A.play(r.topicId, games, now);
    A.lapDone(r.topicId); r.qs.forEach((q, i) => A.markQuestion(q, before, r.res[i].score));
    const correct = Math.round(r.res.reduce((a, x) => a + x.score, 0)), avgOpp = games.reduce((a, g) => a + g.opp, 0) / games.length;
    const match = { id: A.uid(), ts: now, subjectId: r.subjectId, topicId: r.topicId, n: games.length, correct, band: 'mixed', opp: avgOpp, before: res.before, after: res.after, delta: res.after - res.before, minutes: Math.max(1, Math.round(rawMs / 60000)), tyre: '', source: 'qualifying', laps: '' };
    A.state.matches.push(match);
    const marks = r.qs.reduce((a, q) => a + A.qMarks(q), 0), got = r.res.reduce((a, x) => a + x.got, 0);
    // a lap with no marks at all sets no real time, so it starts from the back
    const eff = rawMs / 1000 / factor() + penSec, pos = got > 0 ? benchPos(r.subjectId, r.qs, eff, penExam(), 'lap' + now).pos : 22;
    const qual = { id: A.uid(), ts: now, mode: 'topic', subjectId: r.subjectId, topicId: r.topicId, label: t ? t.topic.name : '', n: games.length, time: rawMs, wrong: r.res.filter((x) => x.score < 0.999).length, total: totalMs, matchId: match.id, fmt: r.fmt, sub: r.sub, marks, got, pos, cars: 22, penSec,
      qres: r.res.map((x, i) => ({ q: r.qs[i].q, ok: x.score >= 0.999, score: x.score, got: x.got, marks: A.qMarks(r.qs[i]), ans: x.ans || '', correct: r.qs[i].type === 'exam' || r.qs[i].type === 'trace' ? '' : A.answerText(r.qs[i]) })) };
    A.state.qualis.push(qual); A.snapshot(now); A.save(); A.ui.lap = null;
    location.hash = '#/quali/result?id=' + qual.id;
  }

  A.routes['quali/result'] = {
    render(q) {
      const z = A.state.qualis.find((x) => x.id === q.id);
      if (!z) return '<section class="panel"><h2 class="label">Lap not found</h2><a class="btn" href="#/quali">Back to Qualifying</a></section>';
      const m = A.state.matches.find((x) => x.id === z.matchId), grid = A.qualiGrid(A.qualiKey(z)), own = grid.findIndex((x) => x.id === z.id) + 1, t = A.topic(z.topicId);
      const rows = (z.qres || []).map((x, i) => `<div class="line" style="align-items:flex-start"><span class="tag2 ${x.ok ? 'ok' : x.score > 0 ? '' : 'rust'}" style="min-width:34px;text-align:center">${i + 1}</span><div style="flex:1 1 300px;min-width:0"><div style="font-size:15px">${A.mathHtml(A.stripMarks(String(x.q).slice(0, 220)))}</div>${x.ans ? `<div class="mono muted" style="font-size:11px;margin-top:3px">YOU: ${esc(x.ans)}${!x.ok && x.correct ? '. ANSWER: ' + A.mathHtml(x.correct) : ''}</div>` : ''}</div><span class="num" style="font-size:14px">${z.fmt === 'exam' ? (x.got != null ? x.got + '/' + x.marks : '') : x.ok ? 'RIGHT' : 'WRONG'}</span></div>`).join('');
      return `<section><div class="label">Lap complete. ${esc(t ? t.topic.name : '')}${z.sub ? '. ' + esc(z.sub) : ''}</div><div class="timer" style="font-size:clamp(48px,9vw,96px);margin-top:8px">${A.time(z.total)}</div></section>
        <section class="row"><div class="stat"><span class="label">Benchmark grid</span><span class="num" style="font-size:36px">P${z.pos || '--'} <span class="muted" style="font-size:16px">of ${z.cars || 22}</span></span><span class="note">Against the 21 simulated cars${Number(PREF().extra) ? ', with your ' + PREF().extra + '% extra time taken into account' : ''}.</span></div>
          <div class="stat"><span class="label">Your own grid</span><span class="num" style="font-size:36px">P${own} <span class="muted" style="font-size:16px">of ${grid.length}</span></span><span class="note">Against your past laps of this size.</span></div>
          <div class="stat"><span class="label">Score</span><span class="num" style="font-size:36px">${z.fmt === 'exam' ? z.got + ' / ' + z.marks : (z.n - z.wrong) + ' / ' + z.n}</span><span class="note">${z.penSec ? 'Penalties added ' + z.penSec + ' seconds.' : 'No penalties.'}</span></div>
          ${m ? `<div class="stat"><span class="label">Topic rating</span><span class="num ${m.delta >= 0 ? 'up' : 'down'}" style="font-size:36px">${A.signed(m.delta)}</span><span class="note">Now ${A.fmt(m.after)}.</span></div>` : ''}</section>
        <section class="panel"><h2 class="label">Review</h2>${rows}</section>
        <section style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#/quali">Another lap</a><a class="btn ghost" href="#/">Home</a></section>`;
    }
  };

  // let the old card sprint land on the new page
  A.acts.sprint = () => { A.startReview(true); };
})();
