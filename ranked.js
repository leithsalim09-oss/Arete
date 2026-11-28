/* Ranked qualifying: three knockout laps, Q1, Q2 and Q3, against 19 simulated benchmark drivers.
   Your clock is divided by your extra time factor before it is ranked, so the board stays fair. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const X = () => A.qx;
  const penSec = () => Number(X().PREF().pen) || 15;
  const R = () => A.ui.rk;
  const speed = () => A.ui.speed || 1;
  const elapsed = (r) => ((Date.now() - r.run.t0) / 1000) * speed();
  const unitPenOf = (r) => (r.fmt === 'exam' ? penSec() : X().PEN_MCQ);
  const unitsOf = (r, s) => (r.fmt === 'exam' ? r.segs[s].marks : r.segs[s].qs.length);

  A.startRanked = () => {
    const x = A.ui.qsel, pool = A.qPool({ subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: x.fmt, noTrace: true }), plan = A.rankedPlan(pool, x.fmt, x.rsize);
    if (plan.error) { A.toast(plan.error); return; }
    const weekend = A.rollWeekend(x.subject, A.subjectRating(A.subject(x.subject)) || 1500, 'wk' + Date.now());
    A.ui.rk = { subjectId: x.subject, topicId: x.topic, sub: x.sub, fmt: x.fmt, segs: plan.segs, seg: 0, phase: 'lap', weekend, ai: weekend.cars.map((c) => c.id), elim: [], res: [], answers: [[], [], []], run: null, done: false, rating: null };
    beginSeg();
    location.hash = '#/quali/ranked';
  };
  function beginSeg() { const r = R(); r.run = { t0: Date.now(), cur: 0, splits: [], ticks: [], results: [], lap: 0, pen: 0 }; r.phase = 'lap'; }
  const aiList = (r) => A.fieldLaps(r.weekend, r.ai, r.segs[r.seg].qs, r.seg, penSec(), X().PEN_MCQ, X().parOf).sort((a, b) => a.t - b.t);
  const cutTime = (r) => { const g = r.segs[r.seg], L = aiList(r); return g.cut ? L[g.cut - 1].t : L[0].t; };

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
      if (!r) return '<section class="panel"><h2 class="label">No ranked weekend running</h2><a class="btn" href="#/quali">Back to Qualifying</a></section>';
      const t = A.topic(r.topicId), g = r.segs[r.seg], head = `<section><div class="label">Ranked. ${esc(t ? t.topic.name : '')}${r.sub ? '. ' + esc(r.sub) : ''}</div></section>${stepper(r)}`;
      if (r.phase === 'dnf') return head + `<div class="panel" style="text-align:center;padding:48px 20px;align-items:center"><span class="label">Time limit reached</span><div class="rkbig" style="color:var(--down)">DNF</div><p class="note" style="max-width:420px">You did not finish Q${r.seg + 1} inside ${X().fmtT(g.limit).replace(/\.\d$/, '')}. You are out of qualifying.</p><a class="btn" href="#/quali">Back to Qualifying</a></div>`;
      if (r.phase === 'steward') return head + stewardView(r);
      if (r.phase === 'result') return head + resultView(r);
      // the lap
      const q = g.qs[r.run.cur], n = g.qs.length;
      let body = '';
      if (q.type === 'mcq') body = `<div class="opts">${q.options.map((o, i) => `<button class="opt" data-act="rkMcq" data-i="${i}"><b>${String.fromCharCode(65 + i)}</b><span>${A.mathHtml(o)}</span></button>`).join('')}</div>`;
      else if (q.type === 'num' || q.type === 'short') body = `<form data-form="rkAns" style="display:flex;flex-wrap:wrap;gap:12px"><input name="a" autocomplete="off" required ${q.type === 'num' ? 'inputmode="decimal"' : ''} aria-label="Your answer" placeholder="Your answer" style="flex:1 1 240px"><button class="btn" type="submit">Lock in</button></form>`;
      else body = `<div><button class="btn" data-act="rkDone">Done</button></div><p class="note">Work on paper. The mark scheme stays hidden until the lap ends.</p>`;
      const ex = Number(X().PREF().extra) || 0;
      return head + `<section class="panel" style="gap:12px"><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap"><div><span class="label">Lap clock. Question ${r.run.cur + 1} of ${n}</span><div class="timer" id="rk-clk" style="font-size:clamp(44px,8vw,78px);color:var(--glow2)">0:00.0</div></div><div style="text-align:right"><span class="label">Limit</span><div class="num" style="font-size:22px">${X().fmtT(g.limit).replace(/\.\d$/, '')}</div></div></div>
        <div class="gauge" id="rk-gauge"><i id="rk-fill"></i><u id="rk-cut"><span>CUT</span></u></div><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap"><span class="mono" id="rk-proj">Projected P1</span><span class="mono" id="rk-cutlab"></span></div>${ex ? `<span class="mono muted">Extra time ${ex}% applied to the limit and the ranking</span>` : ''}</section>
        <section class="panel" style="gap:16px">${A.qBody(q)}${body}</section>`;
    },
    mount() {
      const r = R(); if (!r || r.phase !== 'lap') return;
      const tick = () => {
        const g = r.segs[r.seg], e = elapsed(r), f = X().factor(), clk = document.getElementById('rk-clk'); if (!clk || r.phase !== 'lap') return;
        clk.textContent = X().fmtT(e);
        const cutNom = cutTime(r) * f, answered = r.run.cur, L = g.limit;
        const penNow = r.fmt === 'mcq' ? r.run.results.reduce((a, z) => a + (z.ok ? 0 : X().PEN_MCQ), 0) : 0;
        const remain = g.qs.length - answered, avg = answered ? e / answered : g.par / g.qs.length;
        const effNow = (r.fmt === 'mcq' ? e + remain * avg : e) / f + penNow, list = aiList(r), pos = 1 + list.filter((z) => z.t < effNow).length;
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
    if (r.run.cur < r.segs[r.seg].qs.length) { A.render(); return; }
    r.run.lap = elapsed(r);
    if (r.fmt === 'exam') { r.phase = 'steward'; r.run.ticks = r.segs[r.seg].qs.map(() => ({})); A.render(); } else finishSeg(r);
  }
  A.acts.rkMcq = (el) => { const r = R(); if (!r || r.phase !== 'lap') return; const q = r.segs[r.seg].qs[r.run.cur], i = +el.dataset.i, ok = i === q.answer; r.run.results.push({ ok, ans: q.options[i] }); advance(r); };
  A.forms.rkAns = (f) => { const r = R(); if (!r || r.phase !== 'lap') return; const q = r.segs[r.seg].qs[r.run.cur], ok = A.checkAnswer(q, f.a.value); r.run.results.push({ ok, ans: f.a.value.trim() }); advance(r); };
  A.acts.rkDone = () => { const r = R(); if (!r || r.phase !== 'lap') return; r.run.splits[r.run.cur] = elapsed(r); r.run.results.push({ ok: null }); advance(r); };
  function dnf(r) { r.res[r.seg] = { adv: false, pos: r.segs[r.seg].cars, dnf: true }; r.phase = 'dnf'; endWeekend(r, 0); A.render(); }

  function stewardView(r) {
    const g = r.segs[r.seg];
    return `<div class="rkgrid"><div class="panel" style="gap:14px"><span class="label">Stewards. Tick the marks you earned</span>${g.qs.map((q, qi) => `<div class="rkq"><span class="mono">Question ${qi + 1} [${A.qMarks(q)}]</span><div class="qtext" style="font-size:22px">${A.mathHtml(q.q)}</div>${q.parts ? q.parts.map((p) => `<div class="qpart"><b>(${esc(p.label)})</b> ${A.mathHtml(p.q)}</div>`).join('') : ''}<div style="display:flex;flex-direction:column;gap:8px;margin-top:10px">${A.qSchemeRows(q, r.run.ticks[qi], 'rkTick').replace(/data-i="(\d+)"/g, (m, i) => 'data-i="' + i + '" data-qi="' + qi + '"')}</div></div>`).join('')}</div>
      <div class="panel" style="align-self:start;gap:10px"><span class="label">Your lap</span><div class="line"><span style="flex:1">Clock</span><span class="num">${X().fmtT(r.run.lap)}</span></div><div class="line"><span style="flex:1">Ranked time, extra time applied</span><span class="num">${X().fmtT(r.run.lap / X().factor())}</span></div><div class="line"><span style="flex:1">Marks</span><span class="num" id="rk-mk">${marksNow(r)} / ${g.marks}</span></div><div class="line"><span style="flex:1">Penalty</span><span class="num" id="rk-pn">+${(g.marks - marksNow(r)) * penSec()}s</span></div>
        <button class="btn" data-act="rkSubmit">Submit to the stewards</button><p class="note">Once submitted, the marks are final.</p></div></div>`;
  }
  const marksNow = (r) => r.segs[r.seg].qs.reduce((a, q, qi) => a + A.earned(q, r.run.ticks[qi] || {}), 0);
  A.acts.rkTick = (el) => { const r = R(), qi = +el.dataset.qi, i = +el.dataset.i; r.run.ticks[qi][i] = !r.run.ticks[qi][i]; const y = window.scrollY; A.render(); window.scrollTo(0, y); };
  A.acts.rkSubmit = () => { const r = R(); if (r.phase !== 'steward') return; finishSeg(r); };

  /* ---------- finishing a segment ---------- */
  function finishSeg(r) {
    const g = r.segs[r.seg], f = X().factor(), units = unitsOf(r, r.seg);
    let missed, got = 0, answers = [];
    if (r.fmt === 'exam') {
      g.qs.forEach((q, qi) => { const e = A.earned(q, r.run.ticks[qi] || {}); got += e; answers.push({ q, score: e / A.qMarks(q), got: e }); });
      missed = g.marks - got;
    } else { r.run.results.forEach((z, i) => { got += z.ok ? 1 : 0; answers.push({ q: g.qs[i], score: z.ok ? 1 : 0, got: z.ok ? 1 : 0 }); }); missed = units - got; }
    r.answers[r.seg] = answers;
    const eff = r.run.lap / f + missed * unitPenOf(r);
    const cars = aiList(r).map((z) => ({ name: z.name, t: z.t, id: z.id, mood: z.mood })); cars.push({ name: 'You', t: eff, you: true });
    cars.sort((a, b) => a.t - b.t);
    const pos = cars.findIndex((c) => c.you) + 1, adv = g.cut ? pos <= g.cut : true, last = r.seg === 2;
    r.res[r.seg] = { adv, pos, eff, got, tot: units }; r.cars = cars; r.phase = 'result';
    r.board = { cars, pos, adv, g, last, eff, got, units, elimSnap: r.elim.slice() };
    if (last || !adv) endWeekend(r, adv ? 0 : r.seg + 1);
    A.render();
    if (last && pos === 1) fx('pole', { eff, cars, pts: r.pts }); else if (!adv) fx('out', { seg: g, n: r.seg + 1, cars, pos, eff, got, tot: units });
  }
  function endWeekend(r, outSeg) {
    if (r.done) return; r.done = true;
    const now = Date.now(), games = [];
    r.answers.forEach((seg) => seg.forEach((a) => games.push({ opp: A.qRating(a.q), score: a.score })));
    const last = r.res[r.res.length - 1], finalPos = last && !last.dnf ? last.pos : 0, pole = r.seg === 2 && last && last.adv && last.pos === 1;
    r.pts = pole || (r.seg === 2 && last && last.adv) ? Math.max(0, 11 - finalPos) : 0;
    if (games.length) {
      const before = A.topicNow(r.topicId).r, res = A.play(r.topicId, games, now);
      r.answers.forEach((seg) => seg.forEach((a) => A.markQuestion(a.q, before, a.score)));
      r.rating = { before: res.before, after: res.after, delta: res.after - res.before };
      const correct = Math.round(games.reduce((a, g) => a + g.score, 0));
      A.state.matches.push({ id: A.uid(), ts: now, subjectId: r.subjectId, topicId: r.topicId, n: games.length, correct, band: 'mixed', opp: games.reduce((a, g) => a + g.opp, 0) / games.length, before: res.before, after: res.after, delta: res.after - res.before, minutes: 1, tyre: '', source: 'ranked', laps: '' });
    }
    (A.state.ranked = A.state.ranked || []).push({ id: A.uid(), ts: now, subjectId: r.subjectId, topicId: r.topicId, sub: r.sub, fmt: r.fmt, finalPos, pole: !!pole, out: outSeg, pts: r.pts });
    A.snapshot(now); A.save();
  }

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
    const ended = r.done, btn = ended ? '<a class="btn" href="#/quali">Back to Qualifying</a>' : `<button class="btn" data-act="rkNext">Enter Q${r.seg + 2}</button>`;
    return `<div class="rkgrid"><div class="panel scroll"><span class="label">Q${r.seg + 1} classification</span><table class="rkt" style="margin-top:10px"><thead><tr><th>Pos</th><th>Driver</th><th class="r">Time</th><th class="r">Gap</th></tr></thead><tbody>${rows}</tbody></table></div>
      <div class="panel" style="align-self:start;gap:10px"><div class="rkmsg" style="color:${b.adv ? 'var(--glow2)' : 'var(--down)'}">${msg}</div><p class="note">${sub}</p>
        <div class="line"><span style="flex:1">${r.fmt === 'exam' ? 'Marks this lap' : 'Correct'}</span><span class="num">${b.got} / ${b.units}</span></div><div class="line"><span style="flex:1">Your ranked time</span><span class="num">${X().fmtT(b.eff)}</span></div>
        ${ended && r.rating ? `<div class="line"><span style="flex:1">${esc((A.topic(r.topicId) || { topic: { name: 'Topic' } }).topic.name)} rating</span><span class="num ${r.rating.delta >= 0 ? 'up' : 'down'}">${A.signed(r.rating.delta)}</span></div>` : ''}${ended && last ? `<div class="line"><span style="flex:1">Championship points</span><span class="num">+${r.pts}</span></div>` : ''}
        ${ended ? '<p class="note">Rating comes from your marks against question difficulty. Points come from where you finish.</p>' : ''}<div style="margin-top:8px">${btn}</div></div></div>`;
  }
  A.acts.rkNext = () => {
    const r = R(); if (!r || r.done || r.phase !== 'result') return; const b = r.board, g = b.g;
    const surv = b.cars.slice(0, g.cut).filter((c) => !c.you).map((c) => c.id);
    b.cars.slice(g.cut).forEach((c) => r.elim.unshift({ name: c.name, t: c.t, q: 'Q' + (r.seg + 1) }));
    r.ai = surv; r.seg++; beginSeg(); window.scrollTo(0, 0); A.render();
  };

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
