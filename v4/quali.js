/* Qualifying on one screen: the timing tower, the question with room to write, and your lap on the track.
   Three sessions, rivals, penalties and ratings are ranked.js; this draws them and splits a lap into sectors. */
(function () {
  const A = window.A, V = A.v4, esc = A.esc, $ = V.$, $$ = V.$$, X = A.rkx, F = (t) => A.qx.fmtT(t);
  const PART = ['Set it up', 'Work it through', 'Finish it'], HUE = { p1: '#b35cff', p2: '#2fbf6b', p3: '#e8bd2e' };
  const R = () => A.ui.rk, short = (t) => F(t).replace(/\.\d$/, '');

  /* ---------- sectors: one per question, or three stages of a single question that you end yourself ---------- */
  const solo = (r) => X.G(r).qs.length === 1;
  const sectors = (r) => {
    const g = X.G(r), f = A.qx.factor();
    return solo(r) ? PART.map((n, i) => ({ n, par: g.par * f * [0.25, 0.5, 0.25][i] })) : g.qs.map((q, i) => ({ n: 'Question ' + (i + 1), par: A.qx.parOf(q) * f }));
  };
  const splits = (r) => (solo(r) ? (r.run.cuts || []).concat(r.run.lap ? [r.run.lap] : []) : r.run.splits);
  // which stage of the question each row of its mark scheme belongs to, by where its marks fall
  const stageOf = (q) => {
    const rows = A.qRows(q), w = rows.map((x) => (/^ALT\b/i.test(x[0] || '') ? 0 : A.qx.rowMarks(x))), all = w.reduce((a, b) => a + b, 0) || 1; let n = 0;
    return rows.map((x, i) => { const s = Math.min(2, Math.floor(n / all * 3)); n += w[i]; return s; });
  };
  const colours = (r) => {
    const g = X.G(r), S = sectors(r), T = splits(r);
    const full = solo(r) ? [0, 1, 2].map((s) => { const q = g.qs[0], st = stageOf(q), all = A.earned(q, r.run.ticks[0] || {}) >= A.qMarks(q); return all || !A.qRows(q).some(A.levelRow) && A.qRows(q).every((x, i) => st[i] !== s || !A.qx.rowMarks(x) || /^ALT\b/i.test(x[0] || '') || r.run.ticks[0][i]); }) : g.qs.map((q, i) => A.earned(q, r.run.ticks[i] || {}) >= A.qMarks(q));
    return S.map((s, i) => (!full[i] ? 'p3' : (T[i] == null ? r.run.lap : T[i]) - (i ? T[i - 1] || 0 : 0) <= s.par * 0.8 ? 'p1' : 'p2'));
  };

  /* ---------- the frame ---------- */
  const steps = (r) => `<div class="steps">${[0, 1, 2].map((i) => { const d = r && r.res[i]; return `<div class="${d ? (d.adv ? 'safe' : 'out') : r && r.seg === i && !r.done ? 'cur' : ''}">Q${i + 1}<b>${d ? (d.dnf ? 'DNF' : 'P' + d.pos) : r && r.seg === i && !r.done ? 'Now' : ''}</b></div>`; }).join('')}</div>`;
  const top = (r, id) => `<div class="qtop"><a class="ghost" href="#/">Leave</a>${r && r.phase === 'lap' && !r.done ? V.views([['page', 'Full page'], ['split', 'Split view'], ['race', 'With the race']]) : ''}<h1>${esc(V.tname(id))}</h1><p id="mini" aria-hidden="true"></p>${steps(r)}</div>`;
  const row = (c) => `<div class="r${c.you ? ' me' : ''}" data-n="${esc(c.id || 'you')}" style="--c:${c.you ? '#f7d6cf' : c.c}"><b></b><i></i><span>${esc(c.name)}</span><em></em></div>`;
  const car = (c) => Object.assign({}, c, { c: (A.TEAMS[(A.driverById(c.id) || { team: 'arete' }).team] || [])[1] || '#8a8780' });
  const frame = (r, cars, clock, state, sheet, side, cls = '') => {
    const n = cars.length, cut = r && r.segs[r.seg].cut;
    return `${top(r, r ? r.topicId : A.ui.qsel.topic)}<div class="lap3"><aside class="tw"><div class="twh"><strong id="clock" role="timer">${clock}</strong><span id="lapst">${state}</span></div><div class="tower" id="tower" style="height:calc(${n} * var(--row))">${cars.map(row).join('')}${cut && n > cut ? `<div class="cutl" style="top:calc(${cut} * var(--row) - 1px)"></div>` : ''}</div></aside>
      <article class="paper sheet3 in" id="sheet">${sheet}</article><aside class="lm ${cls}"><svg id="map" role="img" aria-label="Track map: your lap in pink, the cut line in grey"></svg><div class="sect" id="sect"></div><div id="lside">${side}</div></aside></div>`;
  };
  // rows slide to their places. list: [{id|you, t, wait}] in order
  const order = (list, cut, lead) => list.forEach((c, i) => {
    const el = $$('#tower .r').find((x) => x.dataset.n === (c.you ? 'you' : c.id)); if (!el) return;
    el.style.transform = `translateY(calc(${i} * var(--row)))`; el.classList.toggle('out', !!c.wait || (!!cut && i >= cut)); $('b', el).textContent = c.wait ? '' : i + 1; $('em', el).textContent = c.wait ? 'On a lap' : lead(c, i);
  });

  /* ---------- the track ---------- */
  const N = 900; let pts = null;
  const path = (a, b) => { let s = ''; for (let i = a; i <= b; i += 3) s += (s ? 'L' : 'M') + pts[Math.min(i, N)].map((v) => v.toFixed(1)); return s; };
  const drawMap = (n, cols) => {
    const el = $('#map'); if (!el) return; const C = window.Circuit, W = C.VIEW, len = N / n;
    if (!pts) pts = Array.from({ length: N + 1 }, (_, i) => { const p = C.at(i); return [p[0] - W.x, p[1] - W.y]; });
    const cross = (i, s, w) => { const a = pts[i], b = pts[i + 3], l = Math.hypot(b[0] - a[0], b[1] - a[1]), x = -(b[1] - a[1]) / l * 9, y = (b[0] - a[0]) / l * 9; return `<path d="M${a[0] + x} ${a[1] + y}L${a[0] - x} ${a[1] - y}" stroke="${s}" stroke-width="${w}"/>`; };
    const label = (i) => { const k = Math.round((i + 0.5) * len), p = pts[k], a = pts[k - 2], b = pts[k + 2], l = Math.hypot(b[0] - a[0], b[1] - a[1]), far = (q) => Math.min(...pts.map((z) => Math.hypot(z[0] - q[0], z[1] - q[1]))), o = [24, -24].map((e) => [p[0] - (b[1] - a[1]) / l * e, p[1] + (b[0] - a[0]) / l * e]).sort((m, q) => far(q) - far(m))[0]; return `<text x="${o[0]}" y="${o[1] + 5}">S${i + 1}</text>`; };
    const S = Array.from({ length: n }, (_, i) => i);
    el.setAttribute('viewBox', `0 0 ${W.w} ${W.h}`);
    el.innerHTML = `<image href="${V.img('circuit')}" width="${W.w}" height="${W.h}"/>${cols ? S.map((i) => `<path d="${path(Math.round(i * len) + 5, Math.round((i + 1) * len) - 5)}" stroke="${HUE[cols[i]]}" stroke-width="3.4"/>`).join('') : ''}${S.map((i) => cross(Math.round(i * len), i ? '#bdbab4' : '#fff', i ? 1.5 : 3)).join('')}<path id="drv" stroke="#f7d6cf" stroke-width="3"/><g id="cars"></g><circle id="gh" r="6" fill="#9a9da5" stroke="#18191b" stroke-width="2" style="display:none"/><circle id="me" r="8" fill="#f7d6cf" stroke="#18191b" stroke-width="3" style="display:none"/>${S.map(label).join('')}`;
  };
  const put = (c, i) => { const p = pts[Math.max(0, Math.min(N - 1, Math.round(i)))]; if (!c) return; c.style.display = ''; c.setAttribute('cx', p[0]); c.setAttribute('cy', p[1]); };
  const sect = (S, T, cols, live) => {
    const el = $('#sect'); if (!el) return; el.style.setProperty('--n', Math.min(3, S.length));
    el.innerHTML = S.map((s, i) => { const t = T[i] == null ? null : T[i] - (i ? T[i - 1] : 0), d = t == null ? 0 : t - s.par, c = cols ? cols[i] : t != null ? (d <= 0 ? 'p2' : 'p3') : live && i === T.length ? 'now' : ''; return `<div class="${c}">${esc(s.n)}<b>${V.mmss(t == null ? s.par : t)}</b><small>${t == null ? 'Target' : (d <= 0 ? '−' : '+') + V.mmss(Math.abs(d))}</small></div>`; }).join('');
  };
  const stat = (l) => l.map(([a, b]) => `<div class="stat">${a}<b>${b}</b></div>`).join('');

  /* ---------- before Q1 ---------- */
  A.routes.quali = {
    render() {
      if (R() && !R().done) { setTimeout(() => location.replace('#/quali/ranked'), 0); return ''; }
      if (!A.ui.qGate) { const q = V.plan().q; if (!q) return '<div class="head"><h1>Nothing to <i>qualify on.</i></h1></div><p class="acts"><a class="go" href="#/">Home</a></p>'; A.acts.qtStart({ dataset: { t: q.topicId, z: q.size } }); }
      const x = A.ui.qsel, plan = A.rankedPlan(A.qualiPool(x), A.examShare(x.topic)), ok = plan.segs;
      const cars = A.season.standings().filter((c) => c.id !== 'you').map((c) => car({ id: c.id, name: c.id === 'ghost' ? 'You, last month' : c.name })), lessons = A.lessonLinks ? A.lessonLinks(x.topic, x.sub) : '';
      const how = ok ? ok.map((g, i) => `<li><b>Q${i + 1}</b><span>${g.cars} cars, ${g.cut ? `top ${g.cut} go through` : 'fastest takes pole'}</span><em>${V.plural(g.marks, 'mark')}</em></li>`).join('') : '';
      // one row for each subject. The subject you came in on keeps its topic, the others show the best one to do
      const day = V.qualiDay(), picks = V.qualiPicks(), pick = V.subjects().map((s) => { const p = s.id === x.subject ? { topicId: x.topic } : picks.find((z) => z.subjectId === s.id); return p ? `<button data-act="v4qsub" data-t="${esc(p.topicId)}" aria-pressed="${s.id === x.subject}"><b>${esc(s.name)}</b><span>${esc(V.tname(p.topicId))}</span></button>` : ''; }).join('');
      return frame(null, cars.concat([{ you: true, name: 'You' }]), '0:00', 'Out lap', `<div class="mid"><p>${day.left ? `Quali ${day.done + 1} of ${day.all} today` : 'An extra one. Today’s qualis are done'}${day.left && day.why ? `<br><small>${esc(day.why)}</small>` : ''}</p><h2>One question each session</h2><div class="qsubs" role="group" aria-label="Subject">${pick}</div>${ok ? `<ol class="fmt">${how}</ol><p>Your time starts when you enter. Each mark you drop adds ${X.penSec()} seconds.${plan.retry.q1 || plan.retry.q3 ? ` You get a second lap in ${[plan.retry.q1 && 'Q1', plan.retry.q3 && 'Q3'].filter(Boolean).join(' and ')} if you need one.` : ''}</p><p class="acts"><button class="go" data-act="qGo">Enter Q1</button></p>` : `<p>${esc(plan.error)}</p><p class="acts"><a class="go" href="#/questions">Question bank</a></p>`}${lessons ? `<div class="less">${lessons}</div>` : ''}</div>`, '');
    },
    mount() { if (!$('#tower')) return; drawMap(3); order($$('#tower .r').map((el) => (el.dataset.n === 'you' ? { you: true } : { id: el.dataset.n })), 0, () => ''); }
  };

  A.acts.v4qsub = (el) => { A.acts.qtStart(el); A.render(); };

  /* ---------- the lap ---------- */
  const cars = (r) => X.rivalTimes(r).map(car);
  const book = (r) => V.book('quali');
  const padKey = (r, i) => [r.weekend.seed, r.seg, r.attempt, i].join();
  const lap = (r) => {
    const g = X.G(r), i = r.run.cur, q = g.qs[i], last = i === g.qs.length - 1, one = solo(r), cut = X.cutTime(r) * A.qx.factor();
    return frame(r, cars(r).concat([{ you: true, name: 'You' }]), '0:00', r.attempt ? 'Second lap running' : 'Lap running',
      `<div class="qsplit"><div class="zm-box"><div class="qz"><div class="qq"><div class="qi">${V.question(q, i + 1)}</div></div><div class="qw"><div class="pad"><p>Write here with a pen or mouse, or use paper</p></div></div></div></div><div class="sheetact">${V.TOOLS}<button class="plain" data-act="v4taller">Add more lines</button>${one ? '<button class="plain secb" data-act="v4split"></button>' : ''}<button class="go" data-act="rkDone">${last ? 'Finish the lap' : 'Next question'}</button></div></div>`,
      `${one ? '<button class="go secb" data-act="v4split"></button>' : ''}<h2 id="proj"></h2><p class="soft">The grey car is on ${g.cut ? 'the cut' : 'pole pace'}, ${short(cut)}. Time limit ${short(g.limit)}.</p>`);
  };
  const progress = (r, S, T, e) => { const n = S.length, len = N / n, k = T.length, from = k ? T[k - 1] : 0; return k >= n ? N - 1 : k * len + (len - 8) * (1 - Math.exp(-1.6 * (e - from) / S[k].par)); };
  const runLap = (r) => {
    const S = sectors(r), g = X.G(r), f = A.qx.factor(), rivals = X.rivalTimes(r), cut = X.cutTime(r) * f; let seen = -1;
    const v = V.view(); $('.lap3').classList.toggle('split', v !== 'race'); $('.lap3').classList.toggle('full', v === 'page');
    if (v === 'page') { $('.zm-box').classList.add('on'); window.BIGPAGE($('.qz'), { finger: V.fingerOn }); }
    drawMap(S.length); V.pad($('#sheet .pad'), book(r), padKey(r, r.run.cur)); V.over($('#sheet .qi'), book(r), padKey(r, r.run.cur)); V.tools();
    $('#cars').innerHTML = rivals.slice(0, 5).map((c) => `<circle r="4.5" fill="${car(c).c}" stroke="#101011" stroke-width="1.5"/>`).join('');
    const beat = () => {
      if (R() !== r || r.phase !== 'lap' || !$('#clock')) return;
      const e = X.elapsed(r), T = splits(r), now = e / f, list = rivals.concat([{ you: true, t: now }]).sort((a, b) => a.t - b.t), pos = 1 + list.findIndex((c) => c.you), out = g.cut && pos > g.cut;
      $('#clock').textContent = V.mmss(e); order(list, g.cut, (c, i) => (c.you ? V.mmss(now) : i ? (c.t < now ? '−' : '+') + Math.abs(c.t - now).toFixed(1) : V.mmss(c.t)));
      $('#mini').innerHTML = `<b>${V.mmss(e)}</b>P${pos}`; $('#mini').classList.toggle('late', !!out);
      const p = $('#proj'); p.textContent = out ? `P${pos}, below the cut` : `P${pos} with full marks`; p.style.color = out ? '#ff9a94' : '';
      if (T.length !== seen) { seen = T.length; sect(S, T, null, true); $$('.secb').forEach((b) => { b.textContent = `End sector ${seen + 1}`; b.hidden = seen > 1; }); }
      const d = progress(r, S, T, e); put($('#me'), d); put($('#gh'), Math.min(N - 1, e / cut * N)); $('#drv').setAttribute('d', path(0, Math.max(3, Math.round(d)))); $$('#cars circle').forEach((c, i) => put(c, ((now + (i + 1) * 47) / rivals[i].t % 1) * (N - 1)));
      if (e >= g.limit) X.dnf(r);
    };
    beat(); A.ui.intervals.push(setInterval(beat, 200));
  };
  // one big page, or the question on the left and room to write on the right, both with the live race hidden, or the race beside it. The clock keeps
  // running, and in a paper you stay at the same question
  A.acts.v4view = (el) => {
    if (V.view() === el.dataset.v) return; const l = $$('[data-leaf]'), at = l.filter((q) => q.getBoundingClientRect().top < innerHeight / 2).length - 1;
    V.setView(el.dataset.v); A.render(); const q = at > 0 && $$('[data-leaf]')[at]; if (q) q.scrollIntoView({ block: 'start' }); const b = $(`[data-act=v4view][data-v="${el.dataset.v}"]`); if (b) b.focus({ preventScroll: true });
  };
  A.acts.v4split = () => { const r = R(); if (!r || r.phase !== 'lap') return; const c = (r.run.cuts = r.run.cuts || []); if (c.length < 2) c.push(X.elapsed(r)); };

  /* ---------- the stewards ---------- */
  const rows = (r, qi) => A.qSchemeRows(X.G(r).qs[qi], r.run.ticks[qi], 'rkTick', ` data-qi="${qi}"`, null, qi + 1);
  const penalty = (r) => { const g = X.G(r); return (g.marks - X.marksNow(r)) * X.penSec() + g.qs.reduce((a, q, i) => a + A.qx.blankPen(q, A.earned(q, r.run.ticks[i] || {})), 0); };
  const mine = (r) => stat([['Clock', F(r.run.lap)], ['Marks', `${X.marksNow(r)} / ${X.G(r).marks}`], ['Penalty', '+' + V.mmss(penalty(r))]]);
  const steward = (r) => {
    const g = X.G(r);
    return frame(r, cars(r).concat([{ you: true, name: 'You' }]), '', 'With penalties', `${g.qs.map((q, i) => `<div class="qi" data-i="${i}">${V.question(q, i + 1)}</div><div class="pad seen" data-i="${i}" hidden></div><div class="ms3" data-ms="${i}">${rows(r, i)}</div>`).join('')}<div class="sheetact"><button class="plain" data-act="v4copy">Copy page</button><button class="plain" data-act="v4all">Full marks</button><button class="go" data-act="rkSubmit">Submit to the stewards</button></div>`, `<div id="mine">${mine(r)}</div>`);
  };
  const settle = (r) => {
    const t = r.run.lap / A.qx.factor() + penalty(r), g = X.G(r); $('#mine').innerHTML = mine(r); $('#clock').textContent = V.mmss(t);
    order(X.rivalTimes(r).concat([{ you: true, t }]).sort((a, b) => a.t - b.t), g.cut, (c, i) => (c.you ? V.mmss(t) : i ? (c.t < t ? '−' : '+') + Math.abs(c.t - t).toFixed(1) : V.mmss(c.t)));
  };
  const runSteward = (r) => {
    drawMap(sectors(r).length); sect(sectors(r), splits(r)); settle(r);
    $$('#sheet .qi').forEach((h) => V.over(h, book(r), padKey(r, +h.dataset.i), { read: true }));
    // your own working, only as tall as what you wrote
    $$('.pad.seen').forEach((h) => { const S = book(r).pads[padKey(r, +h.dataset.i)]; if (!S || !S.length) return; h.hidden = false; const z = h.clientWidth / 1000; h.style.height = Math.max(102, Math.ceil((Math.max(...S.map((s) => Math.max(...s.map((q) => q[1])))) * z + 24) / 34) * 34) + 'px'; V.pad(h, book(r), padKey(r, +h.dataset.i), { read: true }); });
  };
  const again = (r, i, key) => { const b = $(`.ms3[data-ms="${i}"]`); b.innerHTML = rows(r, i); A.mountQuestionMath(b); settle(r); const f = key && $(key, b); if (f) f.focus({ preventScroll: true }); };
  A.acts.rkTick = (el) => { const r = R(), q = +el.dataset.qi, i = +el.dataset.i; if (!r || r.phase !== 'steward') return; r.run.ticks[q][i] = !r.run.ticks[q][i]; again(r, q, `[data-i="${i}"]`); };
  // a mark typed in: only the numbers change, so the box keeps its focus
  A.acts.rkMark = (el) => { const r = R(); if (!r || r.phase !== 'steward') return; const n = A.clamp(Math.round(+el.value) || 0, 0, +el.max); r.run.ticks[+el.dataset.qi][+el.dataset.i] = n; if (el.value !== '') el.value = n; el.closest('.point').classList.toggle('on', n > 0); settle(r); };
  A.acts.v4all = () => { const r = R(); if (!r || r.phase !== 'steward') return; X.G(r).qs.forEach((q, qi) => { const t = (r.run.ticks[qi] = {}); A.qRows(q).forEach((x, i) => { if (A.qx.rowMarks(x) && !/^ALT\b/i.test(x[0] || '')) t[i] = true; }); again(r, qi); }); };
  const submit = A.acts.rkSubmit;
  A.acts.rkSubmit = () => {
    const r = R(); if (!r || r.phase !== 'steward') return;
    (r.laps = r.laps || []).push({ seg: r.seg, att: r.attempt, S: sectors(r), T: splits(r).slice(), cols: colours(r) }); submit();
  };
  const lapOf = (r, seg) => { const b = (r.tries[seg] || []).filter((z) => !z.dnf).sort((a, c) => a.eff - c.eff)[0]; return b && (r.laps || []).find((l) => l.seg === seg && l.att === b.att); };

  /* ---------- waiting for the rest of the session ---------- */
  const feed = (st) => st.feed.slice(0, 4).map((z) => `<li>${esc(z.e.c.name)} ${z.e.kind === 'set' ? 'sets' : 'improves to'} ${F(z.e.t)}${z.after !== z.before ? `<b>You go P${z.before} to P${z.after}</b>` : ''}</li>`).join('');
  const word = (st) => (st.g.cut ? (st.safe ? (st.pos >= st.g.cut - 1 ? 'In the cut, only just' : 'Safe for now') : 'Out of the cut') : st.pos === 1 ? 'Provisional pole' : 'Chasing pole');
  const liveActs = (r, st) => (!st.ended ? '<button class="plain" data-act="rkSkip">Skip to the end</button>' : X.canRetry(r, st) ? '<button class="go" data-act="rkAgain">Go again on a fresh question</button><button class="plain" data-act="rkKeep">Keep this time</button>' : '<button class="go" data-act="rkKeep">See the classification</button>');
  const live = (r) => {
    const st = X.liveState(r);
    return frame(r, r.live.cars.map(car).concat([{ you: true, name: 'You' }]), V.mmss(st.you), 'Your time', `<div class="mid big3"><p id="lvw"></p><h2 id="lvp"></h2><p id="lvl"></p><ul class="feed" id="lvf"></ul><p class="acts" id="lva"></p></div>`, '<p class="soft">Purple is full marks and fast. Green is full marks. Yellow dropped a mark.</p>');
  };
  const showLap = (r, seg) => { const l = lapOf(r, seg); if (l) { drawMap(l.S.length, l.cols); sect(l.S, l.T, l.cols); } else drawMap(3); };
  const runLive = (r) => {
    showLap(r, r.seg); let end = null;
    const beat = () => {
      if (R() !== r || r.phase !== 'live' || !$('#lvp')) return; const st = X.liveState(r), lead = st.all[0].t;
      order(st.all.concat(st.pend.map((c) => Object.assign({ wait: true }, c))), st.g.cut, (c, i) => (i ? '+' + (c.t - lead).toFixed(1) : V.mmss(c.t)));
      $('#lvp').textContent = 'P' + st.pos; $('#lvw').textContent = word(st); $('#lvl').textContent = st.ended ? 'The session is over.' : `${Math.ceil((r.live.dur - st.now) / 1000)} seconds left in Q${r.seg + 1}`; $('#lvf').innerHTML = feed(st);
      if (end !== st.ended) { end = st.ended; $('#lva').innerHTML = liveActs(r, st); }
    };
    beat(); A.ui.intervals.push(setInterval(beat, 250));
  };

  /* ---------- through, out, or the final classification ---------- */
  const board = (r) => r.board.cars.map((c) => (c.you ? { you: true, name: 'You', t: c.t } : car(c)));
  const result = (r) => {
    const b = r.board, lost = b.units - b.got;
    if (!r.done) return frame(r, board(r), V.mmss(b.eff), 'Final time', `<div class="mid big3"><p>Through to Q${r.seg + 2}</p><h2>P${b.pos}</h2><p>${F(b.eff)}. ${lost ? `${V.plural(lost, 'mark')} dropped cost you ${V.mmss(lost * X.penSec())}.` : 'Full marks, no penalty.'}</p><p class="acts"><button class="go" data-act="rkNext">Go to Q${r.seg + 2}</button></p></div>`, '<p class="soft">Purple is full marks and fast. Green is full marks. Yellow dropped a mark.</p>');
    const runs = r.res.map((x, i) => ({ x, i, l: lapOf(r, i) })), got = runs.reduce((a, z) => a + (z.x.got || 0), 0), of = runs.reduce((a, z) => a + (z.x.tot || 0), 0), last = r.res[r.res.length - 1], place = last.dnf ? 'DNF' : 'P' + (b.last || b.adv ? b.pos : last.pos), nx = V.legs().find((l) => l.score == null && l.k !== 'q');
    const say = [of ? `${got} marks out of ${of}.` : '', last.dnf ? `You ran out of time in Q${r.res.length}.` : !last.adv ? `Out in Q${r.res.length}, ${(b.eff - b.cars[b.g.cut - 1].t).toFixed(1)} seconds off the cut.` : b.pos === 1 ? 'Fastest of everyone in Q3.' : `${(b.eff - b.cars[0].t).toFixed(1)} seconds off pole.`, r.pts ? `Plus ${V.plural(r.pts, 'championship point')}.` : ''].filter(Boolean).join(' ');
    return `${top(r, r.topicId)}<div class="res"><section class="panel rs1"><p class="mono">${last.dnf ? 'Qualifying' : 'You start'}</p><p class="posbig">${place}</p><p class="rsay">${say}</p>${r.rating ? stat([[esc(V.tname(r.topicId)) + ' rating', `${A.fmt(r.rating.after)} <em class="${r.rating.delta >= 0 ? 'up' : 'dn'}">${A.signed(r.rating.delta)}</em>`]]) : ''}<p class="acts">${nx ? `<button class="go" data-act="v4leg" data-k="${nx.k}">Next: ${esc(nx.long)}</button>` : `<a class="go" href="#/days">Today's grade</a>`}<button class="ghost" data-act="v4leg" data-k="q">${V.qualiDay().left ? `Qualify again, ${V.qualiDay().left} left today` : 'Another quali'}</button><a class="ghost" href="#/papers">${last.dnf ? 'Race sim' : `Race from ${place}`}</a><a class="ghost" href="#/wheel?t=${encodeURIComponent(r.topicId)}">See it on Topics</a></p></section>
      <section class="panel rs2"><h2>Where the marks and time went</h2>${runs.map(({ x, i, l }) => `<div><div class="stat"><span>Q${i + 1}${x.dnf ? ', no time' : `, ${x.got} of ${x.tot} marks`}</span><b>${x.dnf ? 'DNF' : F(x.eff)}</b></div>${l ? `<div class="sect" style="--n:${Math.min(3, l.S.length)}">${l.S.map((s, j) => `<div class="${l.cols[j]}">${esc(s.n)}</div>`).join('')}</div>` : ''}</div>`).join('')}<p class="soft">Purple is full marks and fast. Green is full marks. Yellow dropped a mark.</p></section></div>`;
  };
  const dnf = (r) => {
    if (r.done) return result(Object.assign({}, r, { board: r.board && r.board.g === r.segs[r.seg] ? r.board : { cars: [], pos: 0, adv: false, last: false, g: {}, eff: 0 } }));
    return frame(r, cars(r).concat([{ you: true, name: 'You' }]), V.mmss(X.G(r).limit), 'Out of time', `<div class="mid big3"><p>You ran out of time</p><h2>No time set</h2><p>You can go out once more in Q${r.seg + 1}, on a fresh question.</p><p class="acts"><button class="go" data-act="rkAgain">Go again</button><button class="plain" data-act="rkQuit">Give up</button></p></div>`, '');
  };

  A.routes['quali/ranked'] = {
    render() { const r = R(); if (!r) { setTimeout(() => location.replace('#/quali'), 0); return ''; } return ({ lap, steward, live, result, dnf })[r.phase](r); },
    mount() {
      const r = R(); if (!r || !$('#tower')) return;
      if (r.phase === 'lap') runLap(r); else if (r.phase === 'steward') runSteward(r); else if (r.phase === 'live') runLive(r);
      else if (r.phase === 'result') { const L = board(r), lead = L[0].t; showLap(r, r.seg); order(L, r.board.g.cut, (c, i) => (i ? '+' + (c.t - lead).toFixed(1) : V.mmss(c.t))); } else { drawMap(3); order(X.rivalTimes(r).concat([{ you: true, wait: true }]), X.G(r).cut, (c, i) => V.mmss(c.t)); }
    }
  };
})();
