/* Qualifying: pick a subject, topic, sub-topic and format, then run a Ranked weekend.
   This file is the picker page and the shared helpers. Ranked is in ranked.js.
   Normal laps were removed in December 2026 (only Ranked is left). Old Normal laps stay saved in state.qualis,
   and their result page still opens, but no new ones can be started. See docs/qualifying.md. */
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
  /* ---------- how many a day, and what a quali is made of ---------- */
  // Leith, 25 Dec 2026: every subject has Qualifying, always one question in each of Q1, Q2 and Q3, and the scheduler
  // decides how many suit the day (V.qualiDay in v4/today.js). Nothing stops you doing more.
  A.qualisToday = () => { const t0 = A.fc.dayStart(); return (A.state.matches || []).filter((m) => m.source === 'ranked' && m.n > 0 && m.ts >= t0).length; }; // from 4am, like the cards. One where no lap was finished does not count
  // A lap is short, so Economics uses its 6 and 9-mark questions. Its 15 and 25-markers and whole contexts are for papers.
  const ECON_MOST = 9;
  // The easy Maths drills stay out: a 1 to 3-mark drill in Q1 or Q2 would make a qualifying lighter.
  A.qualiFits = (q) => q.pack !== 'maths-drills' && (q.subjectId !== 'econ' || A.fmtOf(q) !== 'exam' || A.qMarks(q) <= ECON_MOST);
  A.qualiPool = (x) => A.qPool({ subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: x.fmt, noTrace: true }).filter((q) => A.qualiFits(q) && A.parts.ok(q)); // half a topic: only the parts that are done
  A.qx = { PREF, factor, fmtT, rowMarks, parOf, PEN_MCQ, PAR_MCQ, PEN_DEFAULT, penExam, fresh, notReady, blankPen };
  /* ---------- picking ---------- */
  const mostQuestions = (s) => { let best = s.topics[0].id, n = -1; s.topics.forEach((t) => { const c = A.state.questions.filter((q) => q.topicId === t.id).length; if (c > n) { n = c; best = t.id; } }); return best; };
  const sel = () => {
    if (!A.ui.qsel) {
      const sug = A.suggest(), s = A.subject('maths') || A.state.subjects[0];
      A.ui.qsel = { mode: 'ranked', subject: s.id, topic: mostQuestions(s), sub: '', fmt: 'exam' };
      if (sug && A.state.questions.some((q) => q.topicId === sug.topic.id)) { A.ui.qsel.subject = sug.subject.id; A.ui.qsel.topic = sug.topic.id; }
    }
    const x = A.ui.qsel;
    const s = A.subject(x.subject) || A.state.subjects[0];
    if (!s.topics.some((t) => t.id === x.topic)) x.topic = mostQuestions(s);
    x.mode = 'ranked'; if (x.fmt !== 'mcq') x.fmt = 'exam';
    return x;
  };
  A.acts.qSel = (el) => {
    const x = sel(), k = el.dataset.k, v = el.dataset.v != null ? el.dataset.v : el.value;
    if (k === 'subject') { x.subject = v; x.topic = mostQuestions(A.subject(v)); x.sub = ''; }
    else if (k === 'topic') { x.topic = v; x.sub = ''; }
    else x[k] = v;
    A.render();
  };

  /* ---------- the ranked plan, shown on the page and used by ranked.js ---------- */
  // Q1, Q2 and Q3 are picked by difficulty, not by thirds of your bank: about B, A and A* level questions.
  // share: how much should be Exam style (A.examShare). Questions of the other style sort a little further from the target.
  A.rankedPlan = (pool0, share) => {
    if (share == null) share = 0.5;
    if (pool0.length < 3) return { error: 'Qualifying needs at least 3 questions here, one for each session. You have ' + pool0.length + '.' };
    const pool = fresh(pool0, 6, true), used = new Set();
    // always one question
    const pick = (s) => {
      const target = A.SEG_Q[s];
      // nearest to the target difficulty first, with a little shuffle among near ties
      // Randomise once per candidate, never inside the comparator.
      const remaining = pool.filter(q => !used.has(q.id)).map(q => ({
        q, rest: notReady(q), distance: Math.abs(A.qRating(q) - target) + A.styleBias(q, share) + Math.random() * 60
      })).sort((a,b) => a.rest - b.rest || a.distance - b.distance);
      if (!remaining.length) return null;
      used.add(remaining[0].q.id); return [remaining[0].q];
    };
    const main = [pick(0), pick(1), pick(2)];
    // a second question for Q1 and Q3, from the ones that are left, at the same difficulty
    const alts = [pick(0), null, pick(2)];
    const f = factor(), top = A.qRating(main[2][0]);
    return {
      warn: top < A.SEG_Q[2] - 150 ? 'Your hardest questions here are rated about ' + Math.round(top) + '. Q3 should be around ' + A.SEG_Q[2] + ', so pole is easier than it should be. Add harder questions.' : '',
      retry: { q1: !!alts[0], q3: !!alts[2] },
      segs: main.map((qs, i) => {
        const par = qs.reduce((a, z) => a + parOf(z), 0), marks = qs.reduce((a, z) => a + A.qMarks(z), 0), alt = alts[i];
        return { qs, par, marks, limit: par * 2.5 * f, cut: A.CUTS[i], cars: A.SEG_CARS[i], alt, altPar: alt ? alt.reduce((a, z) => a + parOf(z), 0) : 0, altMarks: alt ? alt.reduce((a, z) => a + A.qMarks(z), 0) : 0 };
      })
    };
  };

  /* ---------- the Qualifying page ---------- */
  const seg = (k, items, cur) => `<div class="seg" role="group" aria-label="${k}">${items.map((i) => `<button class="${i[0] === cur ? 'on' : ''}" data-act="qSel" data-k="${k}" data-v="${i[0]}"${i[2] ? ' disabled' : ''}>${i[1]}</button>`).join('')}</div>`;
  A.routes.quali = {
    render(q) {
      // only the Start button on a recommended session (Home, Today's Qualifying) opens this page. Anything else goes Home.
      if (!A.ui.qGate) { setTimeout(() => { location.replace('#/'); }, 0); return ''; }
      const x = sel(), fmts = [['exam', 'Exam questions'], ['mcq', 'Multiple choice']];
      const pool = A.qualiPool(x);
      const subs = A.subtopicsOf(x.subject, x.topic), have = pool.length;
      let plan = null, avail;
      if (!have) avail = 'No questions for this pick yet. Ask your Claude for some, then add them in Settings, under Question bank.';
      else avail = `${have} ${have === 1 ? 'question' : 'questions'} in your bank for this pick.`;
      if (have) { plan = A.rankedPlan(pool, A.examShare(x.topic)); if (plan.error) avail = plan.error; }
      const ex = Number(PREF().extra) || 0;
      let mixNote = '';
      if (x.fmt === 'exam' && have) {
        const nEx = pool.filter((z) => A.styleOf(z) === 'exam').length, sh = A.examShare(x.topic), r = Math.round(A.topicNow(x.topic).r);
        mixNote = `<p class="note"><b style="color:var(--text);font-weight:500">Skill and Exam style.</b> This topic is rated ${r}, so the weekend leans about ${Math.round(sh * 100)}% Exam style and the rest Skill drills. The more you improve, the more Exam style you get. This pick has ${have - nEx} Skill and ${nEx} Exam style.</p>`;
      }
      const right = `<div class="panel col" style="flex:1 1 320px"><span class="label">The weekend</span>${plan && plan.segs ? plan.segs.map((g, i) => `<div class="line"><span style="flex:1"><b style="font-weight:500">Q${i + 1}</b> &nbsp;${x.fmt === 'exam' ? g.marks + ' marks' : g.qs.length + ' questions'}</span><span class="num">${fmtT(g.limit).replace(/\.\d$/, '')}</span><span class="tag2">${g.cut ? 'top ' + g.cut : 'pole fight'}</span></div>`).join('') : '<p class="note">Pick a topic with enough questions to see the three segments.</p>'}
          <p class="note">${ex ? 'Your ' + ex + '% extra time is added to every limit, and your clock is divided by the same amount before it is ranked.' : 'You have no extra time set. Add it in Settings under Qualifying.'} 22 cars. Q1 cuts to 16, Q2 to 10, then Q3 decides pole. The time limit is generous, because this is about speed. The 21 rivals and your ghost are simulated from their ratings against how hard each question is.${plan && plan.warn ? ' <b style="color:var(--amber);font-weight:500">' + esc(plan.warn) + '</b>' : ''}</p>${plan && plan.segs ? `<p class="note"><b style="color:var(--text);font-weight:500">Second attempts.</b> ${plan.retry.q1 && plan.retry.q3 ? 'You get a second lap in Q1 and in Q3 if your time is not good enough, with fresh questions.' : plan.retry.q1 || plan.retry.q3 ? 'Only ' + (plan.retry.q1 ? 'Q1' : 'Q3') + ' has enough questions for a second lap.' : 'Not available for this pick yet. Add more questions here to unlock a second lap in Q1 and Q3.'}</p>` : ''}${mixNote}</div>`;
      const weekends = (A.state.ranked || []).slice().sort((a, b) => b.ts - a.ts).slice(0, 8).map((z) => { const t = A.topic(z.topicId); return `<div class="line"><span style="flex:1 1 220px;font-size:16px">${esc(t ? t.topic.name : '')}${z.sub ? ' <span class="mono muted" style="font-size:11px">' + esc(z.sub.toUpperCase()) + '</span>' : ''}</span><span class="tag2 ${z.pole ? 'ok' : ''}">${z.pole ? 'POLE' : 'OUT Q' + z.out}</span><span class="num" style="font-size:14px">${z.finalPos ? 'P' + z.finalPos : ''}</span></div>`; }).join('');
      const tp = A.topic(x.topic), sb = A.subject(x.subject);
      return `<section><div class="label">Qualifying. ${esc(sb ? sb.name : '')}</div><h1 class="h1" style="margin-top:6px">${esc(tp ? tp.topic.name : '')}. <em>Beat the clock.</em></h1>
        <p class="note" style="margin:10px 0 0">One question in each session. ${avail}</p></section>
        ${A.lessonLinks(x.topic, x.sub)}
        <section class="row" style="align-items:stretch">${right}</section>
        <section class="row"><div style="flex:1 1 300px;display:flex;gap:12px;flex-wrap:wrap"><button class="btn" style="min-height:56px;font-size:17px" data-act="qGo" ${!have || !plan || plan.error ? 'disabled' : ''}>Enter Q1</button><a class="btn ghost" style="min-height:56px" href="#/">Back to Home</a></div></section>`;
    }
  };

  // The only way in: the Start button on a recommended session (Today's Qualifying on Home, qtoday.js).
  A.acts.qtStart = (el) => {
    const t = A.topic(el.dataset.t); if (!t) return;
    sel(); const x = A.ui.qsel;
    x.subject = t.subject.id; x.topic = t.topic.id; x.sub = ''; x.fmt = 'exam';
    A.ui.qGate = true; location.hash = '#/quali';
  };
  // leaving the Qualifying pages closes the gate again
  window.addEventListener('hashchange', () => { if (!/^#\/quali/.test(location.hash)) A.ui.qGate = false; });

  A.acts.qGo = () => { if (!A.ui.qGate) return; sel(); A.startRanked(); };

  /* ---------- the question view, shared with ranked.js and papers.js ---------- */
  const qLabel = (q) => { const t = A.topic(q.topicId); return `${esc(t ? t.topic.name : '')}${q.subtopic ? '. ' + esc(q.subtopic) : ''}${q.detail ? ' (' + esc(q.detail) + ')' : ''}. ${A.styleOf(q) === 'exam' ? 'Exam style' : 'Skill'}`; };
  // the question itself, shared with ranked.js: laid out exactly like a Topic paper question (A.paperQ in papers.js)
  A.qBody = (q, n) => `<div class="qhead"><span class="mono">${qLabel(q)}</span></div><div class="ppr ppr-solo">${A.paperQ(q, n || 1)}</div>`;
  // fix (optional, Economics papers: aqa-sheet.js schemeFix) shows part labels and extract names as the paper numbers them
  const MARK = { pTick: 'pMark', rkTick: 'rkMark', cbTick: 'cbMark' }; // papers, Qualifying, rounds (v4/climb.js)
  // n (optional): the question's number, for the mark scheme's first column
  A.qSchemeRows = (q, ticks, live, attrs, fix, n) => A.schemeSheet(q, ticks, { live, mark: MARK[live], attrs, fix, n }) || A.qRows(q).map((r, i) => {
    if (fix) r = [r[0], fix.text(r[1]), r[2] ? fix.label(r[2]) : ''];
    const m = rowMarks(r), on = !!ticks[i];
    if (MARK[live] && A.levelRow(r)) return `<label class="point lvl ${on ? 'on' : ''}"><input type="number" inputmode="numeric" min="0" max="${m}" step="1" data-act="${MARK[live]}" data-i="${i}"${attrs || ''} value="${ticks[i] == null || ticks[i] === false ? '' : ticks[i] === true ? m : ticks[i]}" placeholder="–" aria-label="Your mark out of ${m}"><span class="math" style="flex:1"><b class="mono" style="color:var(--accent)">out of ${m}</b> ${r[2] ? '(' + esc(r[2]) + ') ' : ''}${A.questionMath(r[1], q.subjectId)}</span></label>`;
    return m ? `<button class="point ${on ? 'on' : ''}" ${live ? `data-act="${live}" data-i="${i}"${attrs || ''}` : 'disabled'}><span class="box">${on ? '&#10003;' : ''}</span><span class="math" style="flex:1">${q.type === 'self' ? '' : `<b class="mono" style="color:var(--accent)">${esc(/^ALT\s+\d+$/i.test(r[0]) ? r[0].replace(/^ALT\s+/i, '') : r[0])}</b> `}${r[2] ? '(' + esc(r[2]) + ') ' : ''}${A.questionMath(r[1], q.subjectId)}</span></button>` : `<div class="note" style="padding:4px 2px">${r[2] ? '(' + esc(r[2]) + ') ' : ''}${A.questionMath(r[1], q.subjectId)}</div>`;
  }).join('');
  // never more than the question (or, for a question with parts, each part) is worth, even if alternative rows are
  // ticked as well. Comp Sci "any 3 of these 5 points" parts code the extra points "ALT 1" (tools/csbank/core.py pts)
  const isAlt = (r) => /^ALT\b/i.test(r[0] || '');
  // one row worth several marks ("25"): marked by level, so a paper or a quali asks for the mark and keeps the number in place of a tick
  A.levelRow = (r) => /^\d+$/.test(r[0] || '') && +r[0] > 1;
  const worthOf = (r, t) => (!t ? 0 : t === true ? rowMarks(r) : Math.min(rowMarks(r), +t || 0));
  A.earned = (q, ticks) => {
    if (!q.parts || !q.parts.length) return Math.min(A.qMarks(q), A.qRows(q).reduce((a, r, i) => a + worthOf(r, ticks[i]), 0));
    let i = 0;
    const got = q.parts.reduce((a, p) => {
      let worth = 0, g = 0;
      (p.scheme || []).forEach((r) => { if (!isAlt(r)) worth += rowMarks(r); g += worthOf(r, ticks[i]); i++; });
      return a + Math.min(worth, g);
    }, 0);
    return Math.min(A.qMarks(q), got);
  };
  A.traceInputs = (q, vals, checked) => {
    const t = q.trace;
    return `<div style="overflow-x:auto"><table class="trace"><thead><tr>${t.cols.map((c) => `<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${t.rows.map((r, ri) => `<tr>${r.map((c, ci) => t.fill.indexOf(ci) < 0 ? `<td>${esc(c)}</td>` : `<td><input data-k="${ri}-${ci}" value="${esc(vals[ri + '-' + ci] || '')}" aria-label="${esc(t.cols[ci])}, row ${ri + 1}" autocomplete="off" ${checked ? 'readonly' : ''} class="${checked ? (norm(vals[ri + '-' + ci]) === norm(c) ? 'ok' : 'bad') : ''}"></td>`).join('')}</tr>`).join('')}</tbody></table></div>` +
      (t.print ? `<div style="margin-top:12px;display:flex;gap:10px;align-items:center;flex-wrap:wrap"><span class="mono">Printed output</span><input data-k="print" value="${esc(vals.print || '')}" aria-label="Printed output" autocomplete="off" style="width:110px" ${checked ? 'readonly' : ''} class="${checked ? (norm(vals.print) === norm(t.print) ? 'ok' : 'bad') : ''}"></div>` : '');
  };
  const norm = (s) => String(s == null ? '' : s).trim().toLowerCase();
  A.traceScore = (q, vals) => { const t = q.trace; let got = 0; t.rows.forEach((r, ri) => t.fill.forEach((ci) => { if (norm(vals[ri + '-' + ci]) === norm(r[ci])) got++; })); if (t.print && norm(vals.print) === norm(t.print)) got++; return got; };

  // Normal laps were removed. An old link to a lap in progress goes back to Qualifying.
  A.routes['quali/lap'] = { render() { setTimeout(() => { location.hash = '#/'; }, 0); return ''; } };

  // the result of an old Normal lap, still opened from saved history
  A.routes['quali/result'] = {
    render(q) {
      const z = A.state.qualis.find((x) => x.id === q.id);
      if (!z) return '<section class="panel"><h2 class="label">Lap not found</h2><a class="btn" href="#/">Home</a></section>';
      const m = A.state.matches.find((x) => x.id === z.matchId), grid = A.qualiGrid(A.qualiKey(z)), own = grid.findIndex((x) => x.id === z.id) + 1, t = A.topic(z.topicId);
      const rows = (z.qres || []).map((x, i) => `<div class="line" style="align-items:flex-start"><span class="tag2 ${x.ok ? 'ok' : x.score > 0 ? '' : 'rust'}" style="min-width:34px;text-align:center">${i + 1}</span><div style="flex:1 1 300px;min-width:0"><div style="font-size:15px">${A.questionMath(A.stripMarks(String(x.q).slice(0, 220)), z.subjectId)}</div>${x.ans ? `<div class="mono muted" style="font-size:11px;margin-top:3px">YOU: ${esc(x.ans)}${!x.ok && x.correct ? '. ANSWER: ' + A.questionMath(x.correct, z.subjectId) : ''}</div>` : ''}</div><span class="num" style="font-size:14px">${z.fmt === 'exam' ? (x.got != null ? x.got + '/' + x.marks : '') : x.ok ? 'RIGHT' : 'WRONG'}</span></div>`).join('');
      return `<section><div class="label">Lap complete. ${esc(t ? t.topic.name : '')}${z.sub ? '. ' + esc(z.sub) : ''}</div><div class="timer" style="font-size:clamp(48px,9vw,96px);margin-top:8px">${A.time(z.total)}</div></section>
        <section class="row"><div class="stat"><span class="label">Benchmark grid</span><span class="num" style="font-size:36px">P${z.pos || '--'} <span class="muted" style="font-size:16px">of ${z.cars || 22}</span></span><span class="note">Against the 21 simulated cars${Number(PREF().extra) ? ', with your ' + PREF().extra + '% extra time taken into account' : ''}.</span></div>
          <div class="stat"><span class="label">Your own grid</span><span class="num" style="font-size:36px">P${own} <span class="muted" style="font-size:16px">of ${grid.length}</span></span></div>
          <div class="stat"><span class="label">Score</span><span class="num" style="font-size:36px">${z.fmt === 'exam' ? z.got + ' / ' + z.marks : (z.n - z.wrong) + ' / ' + z.n}</span><span class="note">${z.penSec ? 'Penalties added ' + z.penSec + ' seconds.' : 'No penalties.'}</span></div>
          ${m ? `<div class="stat"><span class="label">Topic rating</span><span class="num ${m.delta >= 0 ? 'up' : 'down'}" style="font-size:36px">${A.signed(m.delta)}</span><span class="note">Now ${A.fmt(m.after)}.</span></div>` : ''}</section>
        <section class="panel"><h2 class="label">Review</h2>${rows}</section>
        <section style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="#/">Home</a></section>`;
    }
  };

  // let the old card sprint land on the new page
  A.acts.sprint = () => { A.startReview(true); };
})();
