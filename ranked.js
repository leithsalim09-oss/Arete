/* Ranked qualifying: three knockout segments, Q1, Q2 and Q3, against simulated benchmark drivers.
   Each segment: your lap, the stewards (exam), then live timing while the rivals finish their runs.
   Q1 and Q3 give a second attempt, with fresh questions, if you are not safe. Your best time counts.
   Your clock is divided by your extra time factor before it is ranked, so the board stays fair. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const X = () => A.qx;
  const penSec = () => X().penExam();
  const R = () => A.ui.rk;
  const speed = () => A.ui.speed || 1;
  const elapsed = (r) => ((Date.now() - r.run.t0) / 1000) * speed();
  const unitPenOf = (r) => (r.fmt === 'exam' ? penSec() : X().PEN_MCQ);
  const G = (r) => r.g;
  const SESSION_MS = 26000;
  const liveNow = (r) => Math.min(r.live.dur, (Date.now() - r.live.t0) * (A.ui.liveSpeed || 1));
  const bestTry = (r) => (r.tries[r.seg] || []).filter((z) => !z.dnf).sort((a, b) => a.eff - b.eff)[0];

  A.startRanked = () => {
    const x = A.ui.qsel, plan = A.rankedPlan(A.qualiPool(x), A.examShare(x.topic));
    if (plan.error) { A.toast(plan.error); return; }
    const weekend = A.rollWeekend(x.subject, A.subjectForm(A.subject(x.subject)) || 1500, 'wk' + Date.now());
    A.ui.rk = { subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: x.fmt, size: 'quick', segs: plan.segs, seg: 0, attempt: 0, phase: 'lap', weekend, ai: weekend.cars.map((c) => c.id), elim: [], res: [], tries: [[], [], []], answers: [[], [], []], run: null, live: null, g: null, done: false, rating: null };
    beginRun(A.ui.rk, 0);
    location.hash = '#/quali/ranked';
  };
  function beginRun(r, attempt) {
    const s = r.segs[r.seg];
    r.attempt = attempt;
    r.g = attempt ? Object.assign({}, s, { qs: s.alt, par: s.altPar, marks: s.altMarks, limit: s.limit * (s.altPar / s.par) }) : s;
    r.run = { t0: Date.now(), cur: 0, splits: [], ticks: [], results: [], lap: 0, pen: 0 };
    r.phase = 'lap';
  }
  // the rivals' first runs, from the main question set so the field stays the same on a second attempt
  const aiList = (r) => A.fieldLaps(r.weekend, r.ai, r.segs[r.seg].qs, r.seg, penSec(), X().PEN_MCQ, X().parOf).sort((a, b) => a.t - b.t);
  const rivalTimes = (r) => (r.live && r.live.seg === r.seg ? r.live.cars.map((c) => ({ id: c.id, name: c.name, mood: c.mood, t: c.fin })).sort((a, b) => a.t - b.t) : aiList(r));
  const cutTime = (r) => { const g = G(r), L = rivalTimes(r); return g.cut ? L[g.cut - 1].t : L[0].t; };

  /* ---------- the live session: who is still to set a time, who goes again ---------- */
  function makeLive(r) {
    const list = aiList(r), n = list.length, second = r.seg !== 1, dur = SESSION_MS;
    const cars = list.map((c, i) => {
      const t1 = c.t, again = second && Math.random() < 0.45 + 0.45 * (i / Math.max(1, n - 1)), t2 = again ? t1 * (1 - 0.03 + Math.random() * 0.035) : null;
      const late = Math.random() < 0.3;
      return { id: c.id, name: c.name, mood: c.mood, t1, at1: late ? (0.05 + Math.random() * 0.4) * dur : 0, t2: t2 !== null && t2 < t1 ? t2 : null, at2: (0.55 + Math.random() * 0.4) * dur, fin: 0 };
    });
    cars.forEach((c) => { c.fin = c.t2 !== null ? Math.min(c.t1, c.t2) : c.t1; });
    const events = [];
    cars.forEach((c) => { if (c.at1 > 0) events.push({ at: c.at1, c, kind: 'set', t: c.t1 }); if (c.t2 !== null) events.push({ at: c.at2, c, kind: 'imp', t: c.t2 }); });
    events.sort((a, b) => a.at - b.at);
    return { seg: r.seg, t0: Date.now(), dur, cars, events };
  }
  function ensureLive(r) { if (!r.live || r.live.seg !== r.seg) r.live = makeLive(r); }
  function enterLive(r) { ensureLive(r); r.live.t0 = Date.now(); r.phase = 'live'; A.render(); window.scrollTo(0, 0); }
  function liveState(r) {
    const L = r.live, g = r.segs[r.seg], now = liveNow(r), you = bestTry(r).eff, ended = now >= L.dur;
    const best = {}, set = {};
    L.cars.forEach((c) => { if (c.at1 <= 0) { best[c.id] = c.t1; set[c.id] = 1; } });
    const posOf = () => 1 + Object.keys(best).filter((k) => best[k] < you).length;
    let pos = posOf(); const feed = [];
    L.events.filter((e) => e.at <= now).forEach((e) => { const before = pos; best[e.c.id] = e.t; set[e.c.id] = 1; pos = posOf(); feed.unshift({ e, before, after: pos }); });
    const rows = L.cars.map((c) => ({ id: c.id, name: c.name, mood: c.mood, t: set[c.id] ? best[c.id] : null, again: c.t2 !== null && c.at2 <= now }));
    const all = rows.filter((z) => z.t !== null).map((z) => z).concat([{ you: true, name: 'You', t: you }]).sort((a, b) => a.t - b.t);
    const pend = rows.filter((z) => z.t === null);
    const safe = g.cut ? pos <= g.cut : pos === 1;
    return { now, ended, pos, you, all, pend, feed, safe, g };
  }
  const canRetry = (r, st) => r.attempt === 0 && r.segs[r.seg].alt && ((r.seg === 0 && st.pos > st.g.cut) || (r.seg === 2 && st.pos > 1));
  function liveBoard(r, st) {
    const F = X().fmtT, g = st.g, lead = st.all[0].t;
    let rows = '';
    st.all.forEach((c, k) => {
      const p = k + 1, danger = g.cut && p >= g.cut - 1 && p <= g.cut + 1, cls = c.you ? 'you' : danger ? 'am' : '';
      rows += `<tr class="${cls}"><td class="pos">${p}</td><td>${esc(c.name)}${c.mood === 'hammered' ? ' <span class="tag2 am">hammered</span>' : c.mood === 'sober' ? ' <span class="tag2 ok">sober</span>' : ''}${c.again ? ' <span class="tag2">2nd run</span>' : ''}</td><td class="r num">${F(c.t)}</td><td class="r num">${p === 1 ? 'Leader' : '+' + (c.t - lead).toFixed(1)}</td></tr>`;
      if (g.cut && p === g.cut) rows += '<tr class="cutrow"><td colspan="4"><div>CUT LINE. EVERYONE BELOW IS OUT</div></td></tr>';
    });
    st.pend.forEach((c) => { rows += `<tr class="outrow"><td class="pos">-</td><td>${esc(c.name)} <span class="tag2">on a lap</span></td><td class="r num">--</td><td class="r num"></td></tr>`; });
    return `<table class="rkt"><thead><tr><th>Pos</th><th>Driver</th><th class="r">Time</th><th class="r">Gap</th></tr></thead><tbody>${rows}</tbody></table>`;
  }
  function liveFeed(r, st) {
    const F = X().fmtT;
    if (!st.feed.length) return '<p class="note" style="margin:0">Nothing yet. Cars are still out on track.</p>';
    return st.feed.slice(0, 6).map((z) => `<div class="line" style="align-items:flex-start"><span style="flex:1">${esc(z.e.c.name)} ${z.e.kind === 'set' ? 'sets' : 'improves to'} <span class="num">${F(z.e.t)}</span>${z.after !== z.before ? `<br><b style="color:${z.after > z.before ? 'var(--down)' : 'var(--glow2)'};font-weight:500">You go P${z.before} to P${z.after}</b>` : ''}</span></div>`).join('');
  }
  function liveState2(r, st) {
    const g = st.g; let txt, col;
    if (g.cut) { txt = st.safe ? (st.pos >= g.cut - 1 ? 'P' + st.pos + '. In the cut, but only just' : 'P' + st.pos + '. Safe for now') : 'P' + st.pos + '. Out of the cut'; col = st.safe ? (st.pos >= g.cut - 1 ? 'var(--amber)' : 'var(--glow2)') : 'var(--down)'; }
    else { txt = st.pos === 1 ? 'P1. Provisional pole' : 'P' + st.pos; col = st.pos === 1 ? 'var(--glow2)' : 'var(--text)'; }
    return { txt, col };
  }
  function liveAct(r, st) {
    if (!st.ended) return '<button class="btn ghost" data-act="rkSkip">Skip to the end</button>';
    const can = canRetry(r, st);
    if (can) return `<p class="note" style="margin:0">The session is over. You are P${st.pos}. You have time for one more run on fresh questions at the same difficulty. Your best of the two counts.</p><div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn" data-act="rkAgain">Go again</button><button class="btn ghost" data-act="rkKeep">Keep this time</button></div>`;
    return `<p class="note" style="margin:0">The session is over. ${r.seg === 1 ? 'No second run in Q2.' : r.attempt === 0 && !r.segs[r.seg].alt && !st.safe ? 'There are not enough questions in the bank for a second run here.' : ''}</p><button class="btn" data-act="rkKeep">See the classification</button>`;
  }
  function liveView(r) {
    const st = liveState(r), s2 = liveState2(r, st), left = Math.max(0, Math.ceil((r.live.dur - st.now) / 1000));
    return `<div class="rkgrid"><div class="panel scroll"><span class="label">Q${r.seg + 1} live timing. ${st.ended ? 'Session over' : 'Waiting for the end of Q' + (r.seg + 1)}</span><div id="lv-board" style="margin-top:10px">${liveBoard(r, st)}</div></div>
      <div class="panel" style="align-self:start;gap:12px"><span class="label">Your time</span><div class="num" style="font-size:30px">${X().fmtT(st.you)}</div><div id="lv-state" class="rkmsg" style="color:${s2.col};font-size:22px">${s2.txt}</div><span class="mono muted" id="lv-left">${st.ended ? 'Chequered flag' : left + 's left in the session'}</span>
        <span class="label">Feed</span><div id="lv-feed" style="display:flex;flex-direction:column;gap:6px">${liveFeed(r, st)}</div><div id="lv-act" data-end="${st.ended ? 1 : 0}" style="display:flex;flex-direction:column;gap:10px;margin-top:6px">${liveAct(r, st)}</div></div></div>`;
  }
  function liveMount(r) {
    const tick = () => {
      if (R() !== r || r.phase !== 'live') return; const st = liveState(r), s2 = liveState2(r, st), $ = (i) => document.getElementById(i);
      if (!$('lv-board')) return;
      $('lv-board').innerHTML = liveBoard(r, st); $('lv-feed').innerHTML = liveFeed(r, st);
      const sEl = $('lv-state'); sEl.textContent = s2.txt; sEl.style.color = s2.col;
      $('lv-left').textContent = st.ended ? 'Chequered flag' : Math.max(0, Math.ceil((r.live.dur - st.now) / 1000)) + 's left in the session';
      const act = $('lv-act'); if (act.dataset.end !== (st.ended ? '1' : '0')) { act.dataset.end = st.ended ? '1' : '0'; act.innerHTML = liveAct(r, st); }
    };
    A.ui.intervals.push(setInterval(tick, 250));
  }
  A.acts.rkSkip = () => { const r = R(); if (r && r.phase === 'live') { r.live.t0 -= r.live.dur * 2; A.render(); } };
  A.acts.rkKeep = () => { const r = R(); if (r && r.phase === 'live' && liveNow(r) >= r.live.dur) closeSeg(r); };
  A.acts.rkAgain = () => {
    const r = R(); if (!r || r.attempt !== 0 || !r.segs[r.seg].alt) return;
    if (r.phase === 'live') { if (liveNow(r) < r.live.dur || !canRetry(r, liveState(r))) return; } else if (r.phase !== 'dnf') return;
    beginRun(r, 1); window.scrollTo(0, 0); A.render();
  };
  A.acts.rkQuit = () => { const r = R(); if (r && r.phase === 'dnf') quitDnf(r); };

  /* ---------- the stepper ---------- */
  const stepper = (r) => `<div class="rkstep">${[0, 1, 2].map((k) => {
    const z = r.res[k]; let cls = 'rks', st = 'To come';
    if (z) { cls += z.adv ? (k === 2 && z.pos === 1 ? ' pole' : ' safe') : ' out'; st = z.adv ? (k === 2 ? (z.pos === 1 ? 'Pole' : 'P' + z.pos) : 'Safe P' + z.pos) : (z.dnf ? 'DNF' : 'Out P' + z.pos); }
    else if (r.seg === k && !r.done) { cls += ' cur'; st = 'Now'; }
    return `<div class="${cls}"><span class="mono">Q${k + 1}</span><b>${st}</b></div>`;
  }).join('')}</div>`;

  A.routes['quali/ranked'] = {
    render() {
      const r = R();
      if (!r) return '<section class="panel"><h2 class="label">No ranked weekend running</h2><a class="btn" href="#/">Home</a></section>';
      const t = A.topic(r.topicId), g = G(r), head = `<section><div class="label">Ranked. ${esc(t ? t.topic.name : '')}${r.sub ? '. ' + esc(r.sub) : ''}</div></section>${stepper(r)}`;
      if (r.phase === 'dnf') {
        const again = r.attempt === 0 && r.segs[r.seg].alt && !r.res[r.seg];
        return head + `<div class="panel" style="text-align:center;padding:48px 20px;align-items:center"><span class="label">Time limit reached</span><div class="rkbig" style="color:var(--down)">${again ? 'NO TIME SET' : 'DNF'}</div><p class="note" style="max-width:440px">${again ? 'You did not finish Q' + (r.seg + 1) + ' inside ' + X().fmtT(g.limit).replace(/\.\d$/, '') + '. You have no time on the board, but you can go out again on fresh questions. This is your last run.' : 'You did not finish Q' + (r.seg + 1) + ' inside ' + X().fmtT(g.limit).replace(/\.\d$/, '') + '. You are out of qualifying.'}</p>${again ? '<div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center"><button class="btn" data-act="rkAgain">Go again</button><button class="btn ghost" data-act="rkQuit">Give up</button></div>' : '<a class="btn" href="#/">Home</a>'}</div>`;
      }
      if (r.phase === 'steward') return head + stewardView(r);
      if (r.phase === 'live') return head + liveView(r);
      if (r.phase === 'result') return head + resultView(r);
      // the lap
      const q = g.qs[r.run.cur], n = g.qs.length;
      let body = '';
      if (q.type === 'mcq') body = `<div class="opts">${q.options.map((o, i) => `<button class="opt" data-act="rkMcq" data-i="${i}"><b>${String.fromCharCode(65 + i)}</b><span>${A.questionMath(o, q.subjectId)}</span></button>`).join('')}</div>`;
      else if (q.type === 'num' || q.type === 'short') body = `<form data-form="rkAns" style="display:flex;flex-wrap:wrap;gap:12px"><input name="a" autocomplete="off" required ${q.type === 'num' ? 'inputmode="decimal"' : ''} aria-label="Your answer" placeholder="Your answer" style="flex:1 1 240px"><button class="btn" type="submit">Lock in</button></form>`;
      else body = `<div><button class="btn" data-act="rkDone">Done</button></div><p class="note">Work on paper. The mark scheme stays hidden until the lap ends.</p>`;
      const ex = Number(X().PREF().extra) || 0;
      return head + `<section class="panel" style="gap:12px"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap"><div><span class="label">Lap clock${r.attempt ? '. Second attempt' : ''}. Question ${r.run.cur + 1} of ${n}</span><div class="timer" id="rk-clk" style="font-size:clamp(44px,8vw,78px);color:var(--glow2)">0:00.0</div></div><div style="text-align:right"><span class="label">Limit</span><div class="num" style="font-size:22px">${X().fmtT(g.limit).replace(/\.\d$/, '')}</div></div></div>
        <div class="gauge" id="rk-gauge"><i id="rk-fill"></i><u id="rk-cut"><span>CUT</span></u></div><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap"><span class="mono" id="rk-proj">Projected P1</span><span class="mono" id="rk-cutlab"></span></div>${ex ? `<span class="mono muted">Extra time ${ex}% applied to the limit and the ranking</span>` : ''}</section>
        <section class="panel" style="gap:16px">${A.qBody(q, r.run.cur + 1)}${body}</section>`;
    },
    mount() {
      const r = R(); if (!r) return;
      if (r.phase === 'live') { liveMount(r); return; }
      if (r.phase !== 'lap') return;
      const tick = () => {
        const g = G(r), e = elapsed(r), f = X().factor(), clk = document.getElementById('rk-clk'); if (!clk || r.phase !== 'lap') return;
        clk.textContent = X().fmtT(e);
        const cutNom = cutTime(r) * f, answered = r.run.cur, L = g.limit;
        const penNow = r.fmt === 'mcq' ? r.run.results.reduce((a, z) => a + (z.ok ? 0 : X().PEN_MCQ), 0) : 0;
        const remain = g.qs.length - answered, avg = answered ? e / answered : g.par / g.qs.length;
        const effNow = (r.fmt === 'mcq' ? e + remain * avg : e) / f + penNow, list = rivalTimes(r), pos = 1 + list.filter((z) => z.t < effNow).length;
        const danger = g.cut ? pos > g.cut - 2 : false, out = g.cut ? pos > g.cut : false;
        document.getElementById('rk-fill').style.width = Math.min(100, (e / L) * 100) + '%'; document.getElementById('rk-cut').style.left = Math.min(100, (cutNom / L) * 100) + '%';
        document.getElementById('rk-gauge').className = 'gauge' + (out ? ' bad' : danger ? ' am' : '');
        const pj = document.getElementById('rk-proj'); pj.textContent = 'Projected P' + pos + (r.fmt === 'exam' ? ' with full marks' : '') + (out ? '. Out' : danger ? '. Danger zone' : ''); pj.style.color = out ? 'var(--down)' : danger ? 'var(--amber)' : '';
        document.getElementById('rk-cutlab').textContent = (g.cut ? 'Cut line ' : 'Pole time ') + X().fmtT(cutNom);
        if (e >= L) dnf(r);
      };
      tick(); A.ui.intervals.push(setInterval(tick, 100));
    }
  };

  /* ---------- answering ---------- */
  function advance(r) {
    r.run.cur++;
    if (r.run.cur < G(r).qs.length) { A.render(); return; }
    r.run.lap = elapsed(r);
    if (r.fmt === 'exam') { r.phase = 'steward'; r.run.ticks = G(r).qs.map(() => ({})); A.render(); } else finishAttempt(r);
  }
  A.acts.rkMcq = (el) => { const r = R(); if (!r || r.phase !== 'lap') return; const q = G(r).qs[r.run.cur], i = +el.dataset.i, ok = i === q.answer; r.run.results.push({ ok, ans: q.options[i] }); advance(r); };
  A.forms.rkAns = (f) => { const r = R(); if (!r || r.phase !== 'lap') return; const q = G(r).qs[r.run.cur], ok = A.checkAnswer(q, f.a.value); r.run.results.push({ ok, ans: f.a.value.trim() }); advance(r); };
  A.acts.rkDone = () => { const r = R(); if (!r || r.phase !== 'lap') return; r.run.splits[r.run.cur] = elapsed(r); r.run.results.push({ ok: null }); advance(r); };
  function dnf(r) {
    r.tries[r.seg].push({ eff: Infinity, dnf: true, att: r.attempt });
    if (bestTry(r)) { closeSeg(r); return; }          // the first attempt stands
    if (r.attempt === 0 && r.segs[r.seg].alt) { ensureLive(r); r.phase = 'dnf'; A.render(); return; }
    quitDnf(r);
  }
  function quitDnf(r) { r.res[r.seg] = { adv: false, pos: r.segs[r.seg].cars, dnf: true }; r.phase = 'dnf'; endWeekend(r, r.seg + 1); A.render(); }

  function stewardView(r) {
    const g = G(r);
    return `<div class="rkgrid"><div class="panel" style="gap:14px"><span class="label">Stewards. Tick the marks you earned</span>${g.qs.map((q, qi) => `<div class="rkq"><div class="ppr ppr-solo">${A.paperQ(q, qi + 1)}</div><div style="display:flex;flex-direction:column;gap:8px">${A.qSchemeRows(q, r.run.ticks[qi], 'rkTick').replace(/data-i="(\d+)"/g, (m, i) => 'data-i="' + i + '" data-qi="' + qi + '"')}</div></div>`).join('')}</div>
      <div class="panel" style="align-self:start;gap:10px"><span class="label">Your lap</span><div class="line"><span style="flex:1">Clock</span><span class="num">${X().fmtT(r.run.lap)}</span></div><div class="line"><span style="flex:1">Ranked time, extra time applied</span><span class="num">${X().fmtT(r.run.lap / X().factor())}</span></div><div class="line"><span style="flex:1">Marks</span><span class="num" id="rk-mk">${marksNow(r)} / ${g.marks}</span></div><div class="line"><span style="flex:1">Penalty</span><span class="num" id="rk-pn">+${(g.marks - marksNow(r)) * penSec() + g.qs.reduce((a, q, qi) => a + X().blankPen(q, A.earned(q, r.run.ticks[qi] || {})), 0)}s</span></div>
        <button class="btn" data-act="rkSubmit">Submit to the stewards</button><p class="note">Once submitted, the marks are final.</p></div></div>`;
  }
  const marksNow = (r) => G(r).qs.reduce((a, q, qi) => a + A.earned(q, r.run.ticks[qi] || {}), 0);
  A.acts.rkTick = (el) => { const r = R(), qi = +el.dataset.qi, i = +el.dataset.i; r.run.ticks[qi][i] = !r.run.ticks[qi][i]; const y = window.scrollY; A.render(); window.scrollTo(0, y); };
  A.acts.rkSubmit = () => { const r = R(); if (r.phase !== 'steward') return; finishAttempt(r); };

  /* ---------- finishing an attempt, then the segment ---------- */
  function finishAttempt(r) {
    const g = G(r), f = X().factor(), units = r.fmt === 'exam' ? g.marks : g.qs.length;
    let missed, got = 0, blank = 0, answers = [];
    if (r.fmt === 'exam') {
      g.qs.forEach((q, qi) => { const e = A.earned(q, r.run.ticks[qi] || {}); got += e; blank += X().blankPen(q, e); answers.push({ q, score: e / A.qMarks(q), got: e }); });
      missed = g.marks - got;
    } else { r.run.results.forEach((z, i) => { got += z.ok ? 1 : 0; answers.push({ q: g.qs[i], score: z.ok ? 1 : 0, got: z.ok ? 1 : 0 }); }); missed = units - got; }
    r.answers[r.seg] = r.answers[r.seg].concat(answers);   // every question you answered counts towards your rating
    r.tries[r.seg].push({ eff: r.run.lap / f + missed * unitPenOf(r) + blank, got, tot: units, att: r.attempt });
    if (r.attempt === 1) closeSeg(r); else enterLive(r);
  }
  function closeSeg(r) {
    ensureLive(r);
    const g = r.segs[r.seg], b = bestTry(r), tries = r.tries[r.seg].slice();
    const cars = rivalTimes(r).map((z) => ({ name: z.name, t: z.t, id: z.id, mood: z.mood })); cars.push({ name: 'You', t: b.eff, you: true });
    cars.sort((a, c) => a.t - c.t);
    const pos = cars.findIndex((c) => c.you) + 1, adv = g.cut ? pos <= g.cut : true, last = r.seg === 2;
    r.res[r.seg] = { adv, pos, eff: b.eff, got: b.got, tot: b.tot }; r.cars = cars; r.phase = 'result';
    r.board = { cars, pos, adv, g, last, eff: b.eff, got: b.got, units: b.tot, tries, elimSnap: r.elim.slice() };
    if (last || !adv) endWeekend(r, adv ? 0 : r.seg + 1);
    A.render();
    if (last && pos === 1) fx('pole', { eff: b.eff, cars, pts: r.pts }); else if (!adv) fx('out', { seg: g, n: r.seg + 1, cars, pos, eff: b.eff, got: b.got, tot: b.tot });
  }
  function endWeekend(r, outSeg) {
    if (r.done) return; r.done = true;
    const now = Date.now(), games = [];
    // exam questions count by their marks too (A.markW in elo.js)
    r.answers.forEach((seg) => seg.forEach((a) => games.push({ opp: A.qRating(a.q), score: a.score, w: A.retryW(a.q) * (r.fmt === 'exam' ? A.markW(A.qMarks(a.q)) : 1) })));
    const last = r.res[r.res.length - 1], finalPos = last && !last.dnf ? last.pos : 0, pole = r.seg === 2 && last && last.adv && last.pos === 1;
    r.pts = pole || (r.seg === 2 && last && last.adv) ? Math.max(0, 11 - finalPos) : 0;
    if (games.length) {
      const before = A.topicNow(r.topicId).r, res = A.play(r.topicId, games, now);
      A.lapDone(r.topicId); r.answers.forEach((seg) => seg.forEach((a) => A.markQuestion(a.q, before, a.score)));
      r.rating = { before: res.before, after: res.after, delta: res.after - res.before };
      const tg = A.topicGrade(r.topicId); r.grade = tg ? tg.g : '';
      const fractional = games.reduce((a, g) => a + g.score, 0), correct = Math.round(fractional);
      A.state.matches.push({ id: A.uid(), ts: now, subjectId: r.subjectId, topicId: r.topicId, n: games.length, correct, band: 'mixed', opp: games.reduce((a, g) => a + g.opp, 0) / games.length, before: res.before, after: res.after, delta: res.after - res.before, minutes: 1, tyre: '', source: 'ranked', size: r.size, sessionScore: fractional / games.length, laps: '' });
    }
    const L = (A.state.ranked = A.state.ranked || []); L.forEach((z) => { if (z.grid && now - z.ts > A.DAY) delete z.grid; }); // the whole grid is only needed for the day's races
    L.push({ id: A.uid(), ts: now, subjectId: r.subjectId, topicId: r.topicId, sub: r.sub, fmt: r.fmt, finalPos, pole: !!pole, out: outSeg, pts: r.pts, grid: r.order || orderOf(r) });
    A.snapshot(now); A.save();
  }
  // every car's name from pole to last, with You in it. After a DNF you are last of the cars still in
  const orderOf = (r) => (r.phase === 'dnf' ? rivalTimes(r).map((c) => c.name).concat('You') : r.board.cars.map((c) => c.name)).concat(r.elim.map((c) => c.name));
  A.qualiKeep = endWeekend; // the Race sim keeps its qualifying the same way (sim/app.js)
  // the quali that sets the grid for a race in this subject: today's latest in it, or else today's latest in any subject
  A.qualiToday = (sid) => { const t0 = A.fc.dayStart(), l = (A.state.ranked || []).filter((z) => z.ts >= t0).sort((a, b) => b.ts - a.ts); return l.find((z) => z.subjectId === sid) || l[0] || null; };

  /* ---------- the board ---------- */
  function resultView(r) {
    const b = r.board, g = b.g, cars = b.cars, best = cars[0].t, last = b.last;
    let rows = '';
    cars.forEach((c, k) => {
      const p = k + 1, danger = g.cut && p >= g.cut - 2 && p <= g.cut, cls = c.you ? 'you' : danger ? 'am' : '';
      rows += `<tr class="${cls}"><td class="pos">${p}</td><td>${esc(c.name)}${c.mood === 'hammered' ? ' <span class="tag2 am">hammered</span>' : c.mood === 'sober' ? ' <span class="tag2 ok">sober</span>' : ''}${c.you && danger && b.adv ? ' <span class="tag2 am">danger zone</span>' : ''}</td><td class="r num">${X().fmtT(c.t)}</td><td class="r num">${p === 1 ? 'Leader' : '+' + (c.t - best).toFixed(1)}</td></tr>`;
      if (g.cut && p === g.cut) rows += '<tr class="cutrow"><td colspan="4"><div>CUT LINE. EVERYONE BELOW IS OUT</div></td></tr>';
    });
    b.elimSnap.forEach((e, k) => { rows += `<tr class="outrow"><td class="pos">${cars.length + k + 1}</td><td>${esc(e.name)} <span class="tag2">${e.q}</span></td><td class="r num">${X().fmtT(e.t)}</td><td class="r num"></td></tr>`; });
    let msg, sub;
    if (last) { msg = b.pos === 1 ? 'Pole position.' : 'P' + b.pos + ' on the grid.'; sub = b.pos === 1 ? 'You beat every benchmark in the shoot-out.' : 'Pole was ' + esc(cars[0].name) + ' on ' + X().fmtT(best) + '. You were ' + (b.eff - best).toFixed(1) + 's off.'; }
    else if (b.adv) { msg = 'Through to Q' + (r.seg + 2) + '.'; sub = 'P' + b.pos + ' in Q' + (r.seg + 1) + '. ' + (b.pos >= g.cut - 2 ? 'That was close.' : ''); }
    else { msg = 'Knocked out in Q' + (r.seg + 1) + '.'; sub = 'P' + b.pos + ', ' + (b.eff - cars[g.cut - 1].t).toFixed(1) + 's off the cut. ' + b.got + ' of ' + b.units + (r.fmt === 'exam' ? ' marks.' : ' correct.'); }
    const tl = b.tries.length > 1 ? `<div class="line"><span style="flex:1">Attempts</span><span class="num">${b.tries.map((z) => (z.dnf ? 'DNF' : X().fmtT(z.eff))).join(' / ')}</span></div><p class="note" style="margin:0">Your best time counts.</p>` : '';
    const ended = r.done, btn = ended ? '<a class="btn" href="#/">Home</a>' : `<button class="btn" data-act="rkNext">Enter Q${r.seg + 2}</button>`;
    return `<div class="rkgrid"><div class="panel scroll"><span class="label">Q${r.seg + 1} classification</span><table class="rkt" style="margin-top:10px"><thead><tr><th>Pos</th><th>Driver</th><th class="r">Time</th><th class="r">Gap</th></tr></thead><tbody>${rows}</tbody></table></div>
      <div class="panel" style="align-self:start;gap:10px"><div class="rkmsg" style="color:${b.adv ? 'var(--glow2)' : 'var(--down)'}">${msg}</div><p class="note">${sub}</p>
        <div class="line"><span style="flex:1">${r.fmt === 'exam' ? 'Marks, best run' : 'Correct, best run'}</span><span class="num">${b.got} / ${b.units}</span></div><div class="line"><span style="flex:1">Your ranked time</span><span class="num">${X().fmtT(b.eff)}</span></div>${tl}
        ${ended && r.rating ? `<div class="line"><span style="flex:1">${esc((A.topic(r.topicId) || { topic: { name: 'Topic' } }).topic.name)} rating</span><span class="num ${r.rating.delta >= 0 ? 'up' : 'down'}">${A.signed(r.rating.delta)}</span></div>${r.grade ? `<div class="line"><span style="flex:1">Topic grade</span>${A.rankBadge(r.grade)}</div><p class="note" style="margin:0">Laps move the rating. Papers move the grade.</p>` : ''}` : ''}${ended && last ? `<div class="line"><span style="flex:1">Championship points</span><span class="num">+${r.pts}</span></div>` : ''}
        ${ended ? '<p class="note">Rating comes from your marks against question difficulty. Points come from where you finish.</p>' : ''}<div style="margin-top:8px">${btn}</div></div></div>`;
  }
  A.acts.rkNext = () => {
    const r = R(); if (!r || r.done || r.phase !== 'result') return; const b = r.board, g = b.g;
    const surv = b.cars.slice(0, g.cut).filter((c) => !c.you).map((c) => c.id);
    b.cars.slice(g.cut).forEach((c) => r.elim.unshift({ name: c.name, t: c.t, q: 'Q' + (r.seg + 1) }));
    r.ai = surv; r.seg++; beginRun(r, 0); window.scrollTo(0, 0); A.render();
  };

  // what the V4 Qualifying page (v4/quali.js) draws from
  A.rkx = { G, elapsed, cutTime, rivalTimes, liveNow, liveState, canRetry, bestTry, marksNow, penSec, dnf };

  /* ---------- pole and knocked-out animations ---------- */
  let confRaf = null, confTimer = null;
  function confetti(cv) {
    const ctx = cv.getContext('2d'), W = (cv.width = window.innerWidth), H = (cv.height = window.innerHeight), cols = ['#F0A89F', '#F7D6CF', '#FBE7A6', '#E8C170', '#ffffff', '#7FD4B5'], P = [], t0 = Date.now();
    for (let i = 0; i < 170; i++) P.push({ x: W / 2 + (Math.random() - 0.5) * 120, y: H * 0.42, vx: (Math.random() - 0.5) * 16, vy: -Math.random() * 15 - 4, w: 5 + Math.random() * 7, h: 3 + Math.random() * 5, r: Math.random() * 6, vr: (Math.random() - 0.5) * 0.4, c: cols[i % cols.length] });
    (function frame() {
      const age = Date.now() - t0; ctx.clearRect(0, 0, W, H);
      P.forEach((p) => { p.vy += 0.32; p.vx *= 0.992; p.x += p.vx; p.y += p.vy; p.r += p.vr; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.globalAlpha = Math.max(0, 1 - age / 5200); ctx.fillStyle = p.c; ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h); ctx.restore(); });
      if (age < 5200) confRaf = requestAnimationFrame(frame); else ctx.clearRect(0, 0, W, H);
    })();
  }
  function fx(kind, d) {
    const old = document.querySelector('.fx'); if (old) old.remove();
    const ov = document.createElement('div'), calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches, F = X().fmtT;
    ov.className = 'fx ' + kind; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-label', kind === 'pole' ? 'Pole position' : 'Knocked out');
    if (kind === 'pole') ov.innerHTML = `<canvas></canvas><div class="fxin"><span class="mono">Qualifying complete</span><div class="polebig" aria-label="Pole"><span>P</span><span>O</span><span>L</span><span>E</span></div><div class="ptime num">${F(d.eff)}</div><p class="sub">Fastest of all ${d.cars.length} cars in Q3. Championship points +${d.pts || 10}.</p><button class="btn" id="fxok">See the classification</button></div>`;
    else {
      const cut = d.seg.cut, up = d.cars[cut - 2], pass = d.cars[cut - 1];
      ov.innerHTML = `<div class="fxin"><span class="mono">Qualifying Q${d.n}</span><div class="outbig">OUT</div><div class="mini"><div class="mr top"><span>${cut - 1}</span><b>${esc(up.name)}</b><i>${F(up.t)}</i></div><div class="mr you"><span id="yl">${cut}</span><b>You</b><i>${F(d.eff)}</i></div><div class="mline">CUT LINE</div><div class="mr pass"><span id="pl">${cut + 1}</span><b>${esc(pass.name)}</b><i>${F(pass.t)}</i></div></div><p class="sub">P${d.pos}. ${(d.eff - pass.t).toFixed(1)}s off the cut line, with ${d.got} of ${d.tot} ${R() && R().fmt === 'exam' ? 'marks' : 'correct'}.</p><button class="btn" id="fxok">See the classification</button></div>`;
    }
    document.body.appendChild(ov);
    if (kind === 'out') setTimeout(() => { const y = document.getElementById('yl'), q = document.getElementById('pl'); if (y) y.textContent = d.pos; if (q) q.textContent = d.seg.cut; }, 1900);
    if (kind === 'pole' && !calm) { confetti(ov.querySelector('canvas')); confTimer = setTimeout(() => { const c = ov.querySelector('canvas'); if (c) confetti(c); }, 1400); }
    document.getElementById('fxok').onclick = () => { if (confRaf) cancelAnimationFrame(confRaf); clearTimeout(confTimer); ov.remove(); };
    document.getElementById('fxok').focus();
  }
})();
