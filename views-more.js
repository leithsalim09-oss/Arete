/* Qualifying, Standings, Cards (with review) and Settings. */
(function () {
  const A = window.A;

  /* ---------- QUALIFYING ---------- */
  const lastOf = (mode) => A.state.qualis.filter((q) => q.mode === mode).sort((a, b) => b.ts - a.ts)[0];
  const poleOf = (q) => (q ? A.qualiGrid(A.qualiKey(q))[0] : null);

  function modeCard(o) {
    const last = lastOf(o.mode), pole = poleOf(last);
    const gap = last && pole ? last.total - pole.total : null;
    const f = (q) => (q ? (o.mode === 'exam' ? (q.total / 60000 / q.marks).toFixed(2) + ' min/mark' : A.time(q.total)) : '--');
    const poleLbl = o.mode === 'exam' ? 'TARGET' : 'POLE';
    const poleVal = o.mode === 'exam' ? '1.20 min/mark' : f(pole);
    let delta = '--', dcol = 'var(--soft)';
    if (last && o.mode === 'exam') { const d = last.total / 60000 / last.marks - 1.2; delta = (d > 0 ? '+' : '') + d.toFixed(2); dcol = d > 0.02 ? 'var(--yellow)' : 'var(--up)'; }
    else if (gap != null) { delta = gap > 0 ? '+' + (gap / 1000).toFixed(3) : 'POLE'; dcol = gap > 0 ? 'var(--yellow)' : 'var(--up)'; }
    return `<div class="panel col" style="flex:1 1 320px"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;align-items:center"><h2 style="font-size:24px;font-weight:700;letter-spacing:-0.02em">${o.name}</h2><span class="mono" style="font-size:12px;font-weight:700;letter-spacing:0.12em;color:${o.color}">${o.tag}</span></div>
      <p class="note" style="font-size:15px">${o.desc}</p>
      <div class="fr" style="gap:12px">${[[poleLbl, poleVal], ['LAST', f(last)], ['DELTA', delta]].map((x, i) => `<div style="flex:1 1 120px;padding:12px 16px;border-radius:6px;background:var(--bg);border:1px solid var(--line);${i === 2 ? 'border-bottom:4px solid ' + dcol : ''}"><div class="label" style="font-size:11px;letter-spacing:0.14em">${x[0]}</div><div class="mono" style="font-size:20px;font-weight:700;margin-top:2px;${i === 2 ? 'color:' + dcol : ''}">${x[1]}</div></div>`).join('')}</div>
      <div><a class="btn" ${o.act ? `href="#" data-act="${o.act}"` : `href="#/quali/run?mode=${o.mode}"`}>${o.cta}</a></div></div>`;
  }

  A.routes.quali = {
    render(q) {
      const done = q.done && A.state.qualis.find((x) => x.id === q.done);
      let banner = '';
      if (done) {
        const grid = A.qualiGrid(A.qualiKey(done)), pos = grid.findIndex((x) => x.id === done.id) + 1, pole = grid[0];
        const isExam = done.mode === 'exam';
        banner = `<section class="panel out" style="gap:8px"><div class="label">Lap complete</div><div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:16px"><span class="timer" style="font-size:clamp(44px,8vw,80px)">${isExam ? (done.total / 60000 / done.marks).toFixed(2) + ' min/mark' : A.time(done.total)}</span>${!isExam && pole.id !== done.id ? `<span class="mono warn" style="font-size:20px;font-weight:700">+${((done.total - pole.total) / 1000).toFixed(3)}</span>` : ''}${!isExam && pole.id === done.id ? '<span class="mono up" style="font-size:20px;font-weight:700">NEW POLE</span>' : ''}</div>
          <div class="note">${isExam ? `${done.scored} of ${done.marks} marks in ${(done.total / 60000).toFixed(1)} minutes. Target is 1.20 minutes per mark.` : `P${pos} of ${grid.length} on your own grid.${done.wrong ? ' Includes +' + done.wrong * 5 + 's for ' + done.wrong + ' wrong.' : ''}`}</div>${A.qReview ? A.qReview(done) : ''}</section>`;
      }
      const modes = [
        { mode: 'topic', name: 'Topic lap', tag: 'ANY TOPIC', color: 'var(--red)', desc: 'Real questions from your question bank, with a time limit on each. Wrong answers and timeouts add 5 seconds. Your topic rating moves too.', cta: 'Start topic lap' },
        { mode: 'cards', name: 'Card sprint', tag: 'FLASHCARDS', color: 'var(--blue)', desc: 'Clear up to 20 due cards as fast as you can. Again adds 5 seconds and Hard adds 2. No credits needed.', cta: 'Start card sprint', act: 'sprint' },
        { mode: 'exam', name: 'Exam pace', tag: 'PAST PAPERS', color: 'var(--amber)', desc: 'Do one past-paper question at exam speed. Your target is 1.2 minutes per mark, the same pace as the real exam.', cta: 'Start exam pace' }
      ].map(modeCard).join('');
      // exam pace chart
      const ex = A.state.qualis.filter((x) => x.mode === 'exam').sort((a, b) => a.ts - b.ts).slice(-8);
      let chart = '<p class="note">Run exam pace laps to see your minutes per mark here.</p>';
      if (ex.length >= 2) {
        const v = ex.map((x) => x.total / 60000 / x.marks), mx = Math.max(2, Math.ceil(Math.max.apply(null, v) * 5) / 5), mn = 1.0;
        const Y = (n) => 210 - ((n - mn) / (mx - mn)) * 150;
        const pts = v.map((n, i) => (40 + (i * 650) / (v.length - 1)).toFixed(1) + ',' + Y(n).toFixed(1)).join(' ');
        chart = `<svg viewBox="0 0 700 240" width="100%" role="img" aria-label="Minutes per mark across your last ${ex.length} exam pace laps, against the 1.2 target" style="display:block;height:auto"><g stroke="var(--line)"><line x1="40" y1="210" x2="690" y2="210"/><line x1="40" y1="135" x2="690" y2="135"/><line x1="40" y1="60" x2="690" y2="60"/></g><line x1="40" y1="${Y(1.2)}" x2="690" y2="${Y(1.2)}" stroke="#3BE08A" stroke-width="2" stroke-dasharray="6 6"/><polyline fill="none" stroke="var(--accent)" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" points="${pts}"/><text x="44" y="${Y(1.2) - 8}" fill="#3BE08A" text-anchor="start" font-family="JetBrains Mono,monospace" font-size="11" font-weight="700">TARGET 1.2</text></svg>`;
      }
      // pole board
      const keys = {};
      A.state.qualis.forEach((x) => { const k = A.qualiKey(x); if (!keys[k] || x.total < keys[k].total) keys[k] = x; });
      const poles = Object.keys(keys).map((k) => keys[k]).filter((x) => x.mode !== 'exam').sort((a, b) => b.ts - a.ts).slice(0, 8).map((x) => {
        const t = x.topicId && A.topic(x.topicId);
        return `<div class="line"><span style="width:10px;height:10px;border-radius:3px;background:${t ? t.subject.color : 'var(--muted)'}"></span><span style="flex:1 1 220px;font-size:16px;font-weight:600">${A.esc(t ? t.topic.name : x.label)}</span><span class="mono muted" style="font-size:12px">${x.mode === 'cards' ? 'CARD SPRINT' : 'TOPIC LAP'}</span><span class="mono" style="min-width:90px;text-align:right;font-size:16px;font-weight:700">${A.time(x.total)}</span><span class="mono muted" style="min-width:80px;text-align:right;font-size:12px">${A.ago(x.ts).toUpperCase()}</span></div>`;
      }).join('');
      // grid for latest topic lap
      const lt = lastOf('topic');
      const grid = lt ? A.qualiGrid(A.qualiKey(lt)).slice(0, 6) : [];
      const gridHtml = grid.map((g, i) => `<div style="display:flex;align-items:center;gap:12px;padding:12px 10px;border-radius:10px;border-top:1px solid var(--line);${g.id === lt.id ? 'background:var(--hover)' : ''}"><span class="mono muted" style="flex:0 0 28px;font-size:15px;font-weight:700">P${i + 1}</span><div style="flex:1;min-width:0"><div style="font-size:15px;font-weight:600">${g.id === lt.id ? 'Latest' : A.ago(g.ts)}</div><div class="mono muted" style="font-size:11px">${g.wrong} WRONG</div></div><div style="text-align:right"><div class="mono" style="font-size:14px;font-weight:700">${A.time(g.total)}</div><div class="mono muted" style="font-size:12px">${i === 0 ? 'POLE' : '+' + ((g.total - grid[0].total) / 1000).toFixed(3)}</div></div></div>`).join('');
      return `<section><h1 class="h1">Qualifying</h1><p class="soft" style="font-size:16px;line-height:1.5;margin-top:10px;max-width:560px">Qualifying is a timed benchmark you can run on almost anything. Your time sets a pole to beat, and you are always racing your own earlier laps.</p><div style="margin-top:14px"><a class="btn ghost sm" href="#/questions">Question bank (${A.state.questions.length})</a></div></section>
        ${banner}<section class="row">${modes}</section>
        <section class="row"><div class="panel col" style="flex:3 1 520px"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><h2 class="label">Exam pace. Minutes per mark</h2><span class="mono muted" style="font-size:12px">TARGET 1.2</span></div>${chart}<p class="note">Running out of time costs marks in the real exam. This tracks how long you take per mark.</p></div>
        <div class="panel col" style="flex:2 1 320px"><h2 class="label">Grid. ${lt ? A.esc((A.topic(lt.topicId) || { topic: { name: lt.label } }).topic.name) : 'Topic laps'}</h2>${gridHtml || '<p class="note">Run a topic lap to start your grid.</p>'}</div></section>
        <section class="panel"><h2 class="label">Pole times. Your personal bests</h2>${poles || '<p class="note">No laps yet.</p>'}</section>`;
    }
  };
  A.acts.sprint = () => { A.startReview(true); };

  A.routes['quali/run'] = {
    render(q) {
      const a = A.state.activeQ;
      const mode = (a && a.mode) || q.mode || 'topic';
      const sug = A.suggest(), sid = sug ? sug.subject.id : A.state.subjects[0].id;
      if (!a) {
        return `<section><div class="label">Qualifying</div><h1 class="h1" style="margin-top:6px">${mode === 'exam' ? 'Exam pace' : 'Topic lap'}</h1></section>
          <form class="panel" data-form="qstart" style="gap:18px"><input type="hidden" name="mode" value="${mode}"><div class="fr"><label class="f">Subject<select name="subjectId" data-topics="#qt">${A.subjectOptions(sid)}</select></label><label class="f" style="flex:2 1 300px">Topic<select name="topicId" id="qt">${A.topicOptions(sid, sug ? sug.topic.id : '')}</select></label>
          ${mode === 'exam' ? '<label class="f">Marks available<input name="marks" type="number" min="1" max="30" value="8" required inputmode="numeric"></label>' : ''}</div>
          <p class="note">${mode === 'exam' ? 'Pick a past-paper question, press start, and answer it as you would in the exam. Stop the clock when you are done.' : 'Get 10 questions ready on this topic. Press start, work through all 10, then stop the clock and say how many you got wrong.'}</p>
          <div><button class="btn" type="submit">Lights out</button></div></form>`;
      }
      const t = A.topic(a.topicId);
      if (a.stopped) {
        const raw = a.stopped - a.start;
        return `<section><div class="label">Qualifying</div><h1 class="h1" style="margin-top:6px">Chequered flag</h1></section>
          <form class="panel" data-form="qfinish" style="gap:18px"><div class="timer" style="font-size:clamp(48px,9vw,96px)">${A.time(raw)}</div>
          ${a.mode === 'exam' ? `<label class="f" style="max-width:260px">Marks you scored (out of ${a.marks})<input name="scored" type="number" min="0" max="${a.marks}" value="${a.marks}" required inputmode="numeric"></label>` : '<label class="f" style="max-width:260px">Wrong answers<input name="wrong" type="number" min="0" max="10" value="0" required inputmode="numeric"></label><p class="note">Each wrong answer adds 5 seconds to your lap.</p>'}
          <div><button class="btn" type="submit">Save lap</button></div></form>`;
      }
      return `<section><div class="label" style="color:${t ? t.subject.color : 'inherit'}">${a.mode === 'exam' ? 'Exam pace' : 'Topic lap'}. ${A.esc(t ? t.topic.name : '')}</div></section>
        <section class="panel" style="align-items:flex-start;gap:20px"><div class="timer" id="qt-time" style="font-size:clamp(64px,14vw,160px)">0:00.000</div>${a.mode === 'exam' ? `<div class="note" id="qt-target">Target ${a.marks} marks at 1.2 min/mark: ${A.clock(a.marks * 72000)}</div>` : ''}
        <div style="display:flex;flex-wrap:wrap;gap:12px"><button class="btn bigbtn" style="min-height:72px" data-act="qstop">Stop the clock</button><button class="btn ghost" data-act="qcancel">Cancel</button></div></section>`;
    },
    mount() {
      const a = A.state.activeQ;
      if (!a || a.stopped) return;
      const el = document.getElementById('qt-time');
      if (!el) return;
      const t = () => { el.textContent = A.time(Date.now() - a.start); };
      t();
      A.ui.intervals.push(setInterval(t, 47));
    }
  };
  A.forms.qstart = (f) => {
    A.state.activeQ = { mode: f.mode.value, subjectId: f.subjectId.value, topicId: f.topicId.value, marks: f.marks ? parseInt(f.marks.value, 10) : 0, start: Date.now() };
    A.save(); A.render();
  };
  A.acts.qstop = () => { A.state.activeQ.stopped = Date.now(); A.save(); A.render(); };
  A.acts.qcancel = () => { A.state.activeQ = null; A.save(); location.hash = '#/quali'; };
  A.forms.qfinish = (f) => {
    const a = A.state.activeQ, raw = a.stopped - a.start, t = A.topic(a.topicId);
    const wrong = f.wrong ? parseInt(f.wrong.value, 10) || 0 : 0;
    const q = { id: A.uid(), ts: Date.now(), mode: a.mode, subjectId: a.subjectId, topicId: a.topicId, label: t ? t.topic.name : '', time: raw, wrong, total: raw + wrong * 5000, marks: a.marks, scored: f.scored ? parseInt(f.scored.value, 10) : 0 };
    A.state.qualis.push(q); A.state.activeQ = null; A.markActive(Date.now()); A.save();
    location.hash = '#/quali?done=' + q.id;
  };

  /* ---------- STANDINGS ---------- */
  A.routes.standings = {
    render() {
      const scopes = [['all', 'Overall']].concat(A.state.subjects.map((s) => [s.id, s.name]));
      if (!scopes.find((s) => s[0] === A.ui.scope)) A.ui.scope = 'all';
      const sc = A.ui.scope, st = A.standings(sc);
      const tabs = scopes.map((s) => `<button class="chip ${s[0] === sc ? 'on' : ''}" data-act="scope" data-v="${s[0]}" aria-pressed="${s[0] === sc}">${A.esc(s[1])}</button>`).join('');
      const head = `<section style="display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px"><div><h1 class="h1">Driver standings</h1></div><div class="soft" style="max-width:420px;font-size:16px;line-height:1.5">Every driver on the grid is a version of you. Climb the table by getting better than the people you used to be.</div></section>`;
      if (!st.rows.length) return head + `<section class="panel"><p class="soft">Log a session to put yourself on the grid.</p><div><a class="btn" href="#/log">Log a session</a></div></section>`;
      const lead = st.rows[0].r;
      const rows = st.rows.map((r, i) => {
        const me = r.key === 'you';
        return `<div class="srow ${me ? 'me' : ''}"><span class="p">P${i + 1}</span><span class="tg" style="background:${r.tag}"></span><div style="flex:1;min-width:0"><div style="font-size:19px;font-weight:600">${r.name}</div><div class="muted" style="font-size:13px;margin-top:2px">${r.sub}${me && st.cur >= st.peak - 0.5 && st.rows.length > 1 ? '. New personal peak' : ''}</div></div><div style="text-align:right"><div class="mono" style="font-size:22px;font-weight:700">${A.fmt(r.r)}</div><div class="mono muted" style="font-size:12px">${i === 0 ? 'LEADER' : '−' + A.fmt(lead - r.r)}</div></div></div>`;
      }).join('');
      const toPeak = Math.ceil(st.peak - st.cur), toPace = st.pace != null ? Math.ceil(st.pace - st.cur) : null;
      const stats = [
        ['Your position', 'P' + st.you, 'var(--accent)', 'Out of ' + st.rows.length + ' versions of you'],
        ['To beat Peak You', toPeak > 0 ? '+' + toPeak : 'NEW PEAK', toPeak > 0 ? 'var(--yellow)' : 'var(--up)', toPeak > 0 ? 'Rating points to go' : 'You are your own best'],
        ['To reach Pace Car', toPace == null ? 'SET DATE' : toPace > 0 ? '+' + toPace : 'AHEAD', toPace == null ? 'var(--muted)' : toPace > 0 ? 'var(--yellow)' : 'var(--up)', toPace == null ? 'Add an exam date in Settings' : toPace > 0 ? 'Behind the pace for your target' : 'Ahead of your target pace']
      ].map((s) => `<div class="stat"><div class="label" style="font-size:11px">${s[0]}</div><div class="mono" style="font-size:36px;font-weight:700;letter-spacing:-0.03em;margin-top:4px;color:${s[2]}">${s[1]}</div><div class="soft" style="font-size:14px;margin-top:2px">${s[3]}</div></div>`).join('');
      const ch = A.championship();
      const mx = Math.max(25, ...ch.weeks.map((w) => w.pts));
      const wk = ch.weeks.map((w, i) => `<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px;height:100%"><span class="mono muted" style="font-size:11px">${w.pts}</span><div style="width:100%;height:${Math.max(4, Math.round((w.pts / mx) * 60))}px;border-radius:4px;background:${i === ch.weeks.length - 1 ? 'var(--accent)' : 'var(--line2)'}"></div></div>`).join('');
      const hh = A.headToHead();
      const top = hh.slice(0, 4).concat(hh.slice(-4).filter((x) => hh.indexOf(x) >= 4));
      const maxd = Math.max(40, ...top.map((t) => Math.abs(t.delta)));
      const h2 = top.map((t) => `<div style="display:flex;align-items:center;gap:14px;min-height:36px"><span style="flex:0 0 190px;font-size:15px;font-weight:500">${A.esc(t.name)}</span><div class="diverge"><div class="l"><i style="width:${t.delta < 0 ? Math.round((-t.delta / maxd) * 100) : 0}%;background:#FF9A7A;border-radius:3px 0 0 3px"></i></div><span class="mid"></span><div><i style="width:${t.delta > 0 ? Math.round((t.delta / maxd) * 100) : 0}%;background:#5FD3A0;border-radius:0 3px 3px 0"></i></div></div><span class="mono ${t.delta >= 0 ? 'up' : 'down'}" style="flex:0 0 64px;text-align:right;font-size:14px;font-weight:700">${A.signed(t.delta)}</span></div>`).join('');
      return head + `<section class="row">${stats}</section>
        <section class="row" style="align-items:flex-start"><div class="panel col" style="flex:3 1 580px" aria-label="Standings"><div style="display:flex;flex-wrap:wrap;gap:8px" role="group" aria-label="Choose standings view">${tabs}</div><div>${rows}</div><p class="note" style="color:var(--muted)">Pace Car is the rating you would need today to stay on course for your target grade. It needs an exam date in Settings.</p></div>
        <div class="panel col" style="flex:2 1 340px" aria-label="Championship"><h2 class="label">Season championship</h2><div style="display:flex;align-items:baseline;gap:12px"><span class="num" style="font-size:64px;line-height:1;color:var(--accent)">${ch.total}</span><span class="soft">points</span></div>
          ${ch.weeks.length ? `<div style="display:flex;align-items:flex-end;gap:10px;height:96px">${wk}</div><div style="display:flex;gap:10px">${ch.weeks.map((w) => `<span class="mono muted" style="flex:1;text-align:center;font-size:11px">${w.label}</span>`).join('')}</div>` : '<p class="note">Points start after your first full week.</p>'}
          <p class="note">Each week you race your past weeks. Compare this week's rating gain with every earlier week: P1 scores 25 points, P2 18, P3 15, then 12, 10 and 8.${ch.pos ? ' This week you are P' + ch.pos + '.' : ''}</p></div></section>
        <section class="panel" aria-label="Head to head"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px"><h2 class="label">Head to head. You vs you, 4 weeks ago</h2><span class="mono muted" style="font-size:12px">TOPIC RATING CHANGE</span></div>${h2 || '<p class="note">Needs a few weeks of sessions.</p>'}<p class="note">Red means last month's you was better. Those topics are where time has quietly cost you points.</p></section>`;
    }
  };
  A.acts.scope = (el) => { A.ui.scope = el.dataset.v; A.render(); };

  /* ---------- CARDS ---------- */
  A.routes.cards = {
    render(q) {
      const total = A.state.cards.length, due = A.dueCards().length;
      const sid = A.state.subjects[0].id;
      const decks = A.state.subjects.map((s) => {
        const c = A.state.cards.filter((x) => x.subjectId === s.id), d = c.filter((x) => x.due <= Date.now()).length;
        return `<div class="line"><span style="width:10px;height:10px;border-radius:3px;background:${s.color}"></span><span style="flex:1;font-size:16px;font-weight:600">${A.esc(s.name)}</span><span class="mono muted" style="font-size:12px">${c.length} CARDS</span><span class="mono" style="min-width:40px;text-align:right;font-size:15px;font-weight:700">${d}</span></div>`;
      }).join('');
      const filter = q.s || '';
      const list = A.state.cards.filter((c) => !filter || c.subjectId === filter).slice().sort((a, b) => b.created - a.created).slice(0, 40).map((c) => {
        const t = A.topic(c.topicId);
        return `<div class="line"><span class="tag" style="background:${A.color(c.subjectId)}">${c.type === 'scheme' ? 'SCHEME' : 'BASIC'}</span><div style="flex:1 1 260px;min-width:0"><div style="font-size:15px;font-weight:600">${A.esc(c.front)}</div><div class="mono muted" style="font-size:11px;margin-top:2px">${A.esc(t ? t.topic.name : 'No topic')}. ${c.due <= Date.now() ? '<span style="color:var(--yellow)">DUE</span>' : 'DUE ' + A.ago(c.due).toUpperCase()}</div></div><button class="btn ghost sm" data-act="delCard" data-id="${c.id}" aria-label="Delete card">Delete</button></div>`;
      }).join('');
      return `<section style="display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:16px"><div><div class="label" style="letter-spacing:0.2em">Cards</div><h1 class="h1" style="margin-top:6px">${due} due today</h1></div>
        <div style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn" data-act="review" ${due ? '' : 'disabled'}>Review ${due} cards</button><button class="btn ghost" data-act="sprint" ${due ? '' : 'disabled'}>Card sprint</button></div></section>
        <section class="row" style="align-items:flex-start"><div class="panel col" style="flex:2 1 320px"><h2 class="label">Decks</h2>${decks}<p class="note">${total} cards in total.</p></div>
        <form class="panel col" style="flex:3 1 460px;gap:16px" data-form="cardAdd"><h2 class="label">Add a card</h2><div class="fr"><label class="f">Subject<select name="subjectId" data-topics="#ct">${A.subjectOptions(sid)}</select></label><label class="f" style="flex:2 1 220px">Topic<select name="topicId" id="ct">${A.topicOptions(sid, '')}</select></label><label class="f">Type<select name="type"><option value="basic">Basic. Front and back</option><option value="scheme">Mark scheme. Tick the points</option></select></label></div>
          <label class="f">Front. The question<textarea name="front" required rows="2" maxlength="600" placeholder="Describe how a merge sort works. (4 marks)"></textarea></label>
          <label class="f">Back, or one mark point per line<textarea name="back" required rows="4" maxlength="2000" placeholder="For a mark scheme card, put each mark point on its own line"></textarea></label><div><button class="btn sm" type="submit">Add card</button></div></form></section>
        <form class="panel" data-form="cardBulk" style="gap:14px"><h2 class="label">Add lots at once</h2><div class="fr"><label class="f">Subject<select name="subjectId" data-topics="#cbt">${A.subjectOptions(sid)}</select></label><label class="f" style="flex:2 1 220px">Topic<select name="topicId" id="cbt">${A.topicOptions(sid, '')}</select></label></div>
          <label class="f">One card per line, written as: front | back<textarea name="lines" required rows="5" placeholder="State the product rule. | d/dx(uv) = u v' + v u'"></textarea></label><div><button class="btn sm" type="submit">Add all</button></div></form>
        <section class="panel"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px"><h2 class="label">Your cards</h2><div style="display:flex;flex-wrap:wrap;gap:8px"><a class="chip ${!filter ? 'on' : ''}" href="#/cards" style="text-decoration:none">All</a>${A.state.subjects.map((s) => `<a class="chip ${filter === s.id ? 'on' : ''}" href="#/cards?s=${s.id}" style="text-decoration:none">${A.esc(s.name)}</a>`).join('')}</div></div>${list || '<p class="note">No cards yet. Add some above, or load the sample data in Settings.</p>'}</section>`;
    }
  };
  A.forms.cardAdd = (f) => {
    const type = f.type.value, back = f.back.value.trim();
    const card = { id: A.uid(), subjectId: f.subjectId.value, topicId: f.topicId.value, type, front: f.front.value.trim(), back: type === 'basic' ? back : '', points: type === 'scheme' ? back.split('\n').map((x) => x.trim()).filter(Boolean) : [], created: Date.now(), due: Date.now(), ivl: 0, ease: 2.5, reps: 0, lapses: 0 };
    if (!card.front || (type === 'scheme' && !card.points.length)) return;
    A.state.cards.push(card); A.save(); A.render(); A.toast('Card added');
  };
  A.forms.cardBulk = (f) => {
    let n = 0;
    f.lines.value.split('\n').forEach((line) => {
      const i = line.indexOf('|');
      if (i < 1) return;
      const front = line.slice(0, i).trim(), back = line.slice(i + 1).trim();
      if (!front || !back) return;
      A.state.cards.push({ id: A.uid(), subjectId: f.subjectId.value, topicId: f.topicId.value, type: 'basic', front, back, points: [], created: Date.now(), due: Date.now(), ivl: 0, ease: 2.5, reps: 0, lapses: 0 });
      n++;
    });
    A.save(); A.render(); A.toast(n ? n + ' cards added' : 'No lines in the form "front | back" found');
  };
  A.acts.delCard = (el) => { A.state.cards = A.state.cards.filter((c) => c.id !== el.dataset.id); A.save(); A.render(); };
  A.acts.review = () => A.startReview(false);

  A.startReview = (sprint) => {
    const due = A.dueCards().slice(0, sprint ? 20 : 50);
    if (!due.length) { A.toast('No cards are due'); return; }
    A.ui.review = { ids: due.map((c) => c.id), i: 0, flipped: false, got: [], sprint, start: Date.now(), again: 0, hard: 0, good: 0, done: false };
    location.hash = '#/cards/review';
    if (location.hash === '#/cards/review') A.render();
  };

  A.routes['cards/review'] = {
    render() {
      const r = A.ui.review;
      if (!r) return `<section class="panel"><h1 class="h1">Nothing to review</h1><div><a class="btn" href="#/cards">Back to cards</a></div></section>`;
      if (r.done) {
        const raw = r.end - r.start, total = raw + r.again * 5000 + r.hard * 2000;
        let extra = '';
        if (r.sprint) {
          const last = A.state.qualis.find((x) => x.id === r.qid), grid = A.qualiGrid('cards:Card sprint'), pole = grid[0];
          extra = `<div class="mono ${last && pole && last.id === pole.id ? 'up' : 'warn'}" style="font-size:20px;font-weight:700">${last && pole && last.id === pole.id ? 'NEW POLE' : '+' + ((total - pole.total) / 1000).toFixed(3)}</div>`;
        }
        return `<section><div class="label">${r.sprint ? 'Card sprint' : 'Review'} complete</div><h1 class="h1" style="margin-top:6px">${r.ids.length} cards done</h1></section>
          <section class="panel" style="gap:12px">${r.sprint ? `<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:16px"><span class="timer" style="font-size:clamp(44px,8vw,80px)">${A.time(total)}</span>${extra}</div><div class="note">${A.time(raw)} on the clock, plus ${r.again * 5 + r.hard * 2} seconds in penalties.</div>` : ''}
          <div class="fr" style="gap:12px">${[['AGAIN', r.again, 'var(--down)'], ['HARD', r.hard, 'var(--yellow)'], ['GOOD OR EASY', r.good, 'var(--up)']].map((x) => `<div class="stat" style="flex:1 1 140px"><div class="label" style="font-size:11px">${x[0]}</div><div class="mono" style="font-size:36px;font-weight:700;color:${x[2]}">${x[1]}</div></div>`).join('')}</div>
          <div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn" href="#/cards">Back to cards</a><a class="btn ghost" href="#/">Home</a></div></section>`;
      }
      const c = A.state.cards.find((x) => x.id === r.ids[r.i]);
      if (!c) { r.i++; if (r.i >= r.ids.length) return A.finishReview(), A.routes['cards/review'].render(); return A.routes['cards/review'].render(); }
      const t = A.topic(c.topicId);
      let body = '';
      if (r.flipped) {
        if (c.type === 'scheme') {
          body = `<div style="display:flex;flex-direction:column;gap:10px;border-top:1px solid var(--line);padding-top:16px"><div class="label" style="font-size:11px">Mark scheme. Tap the points you had</div>${c.points.map((p, i) => `<button class="point ${r.got[i] ? 'on' : ''}" data-act="tick" data-i="${i}" aria-pressed="${!!r.got[i]}"><span class="box">${r.got[i] ? '1' : ''}</span><span>${A.esc(p)}</span></button>`).join('')}</div>`;
        } else {
          body = `<div style="border-top:1px solid var(--line);padding-top:16px"><div class="label" style="font-size:11px;margin-bottom:8px">Answer</div><div style="font-size:22px;line-height:1.45;white-space:pre-wrap">${A.esc(c.back)}</div></div>`;
        }
      }
      let sug = -1;
      if (r.flipped && c.type === 'scheme') { const k = r.got.filter(Boolean).length; sug = k === c.points.length ? 2 : k === 0 ? 0 : 1; }
      const grades = r.flipped ? `<div class="grades">${[['Again', 'var(--down)'], ['Hard', 'var(--yellow)'], ['Good', 'var(--up)'], ['Easy', 'var(--blue)']].map((g, i) => `<button data-act="grade" data-g="${i}" style="border-color:${g[1]};color:${g[1]};${i === sug ? 'box-shadow:0 0 0 3px ' + g[1] + '55' : ''}">${g[0]}<span>${A.ivlLabel(c, i)}</span></button>`).join('')}</div>` : `<button class="btn" style="min-height:56px;font-size:17px" data-act="flip">Show answer</button>`;
      return `<section style="display:flex;align-items:center;gap:14px"><a class="icon-btn" href="#/cards" aria-label="Close review">&times;</a><div class="bar" style="flex:1" role="img" aria-label="Card ${r.i + 1} of ${r.ids.length}"><i style="width:${(r.i / r.ids.length) * 100}%"></i></div><span class="mono muted" style="font-size:12px;font-weight:700">${r.i + 1}/${r.ids.length}</span>${r.sprint ? '<span class="timer" id="rv-time" style="font-size:18px">0:00</span>' : ''}</section>
        <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label" style="color:${A.color(c.subjectId)}">${A.esc(t ? t.subject.name + '. ' + t.topic.name : 'Card')}</span><span class="mono muted" style="font-size:12px">${c.type === 'scheme' ? c.points.length + ' MARKS' : ''}</span></div>
        <section class="panel revcard"><div class="q">${A.esc(c.front)}</div>${body}</section>${grades}`;
    },
    mount() {
      const r = A.ui.review;
      if (!r || r.done || !r.sprint) return;
      const el = document.getElementById('rv-time');
      if (!el) return;
      const t = () => { el.textContent = A.clock(Date.now() - r.start); };
      t();
      A.ui.intervals.push(setInterval(t, 500));
    }
  };
  A.acts.flip = () => { A.ui.review.flipped = true; A.render(); };
  A.acts.tick = (el) => { const r = A.ui.review; r.got[+el.dataset.i] = !r.got[+el.dataset.i]; A.render(); };
  A.acts.grade = (el) => {
    const r = A.ui.review, g = +el.dataset.g, c = A.state.cards.find((x) => x.id === r.ids[r.i]);
    if (c) { Object.assign(c, A.sched(c, g)); A.cardPlay(c, g); }
    if (g === 0) r.again++; else if (g === 1) r.hard++; else r.good++;
    r.i++; r.flipped = false; r.got = [];
    if (r.i >= r.ids.length) A.finishReview();
    A.save(); A.render();
  };
  A.finishReview = () => {
    const r = A.ui.review;
    r.done = true; r.end = Date.now();
    A.snapshot(Date.now());
    if (r.sprint) {
      const raw = r.end - r.start, q = { id: A.uid(), ts: Date.now(), mode: 'cards', subjectId: null, topicId: '', label: 'Card sprint', time: raw, wrong: r.again + r.hard, total: raw + r.again * 5000 + r.hard * 2000 };
      A.state.qualis.push(q); r.qid = q.id;
    }
    A.save();
  };

  /* ---------- SETTINGS ---------- */
  A.routes.settings = {
    mount(q) { if (q.sync) { const el = document.querySelector('#syncanchor input'); if (el) el.focus({ preventScroll: false }); } },
    render() {
      const subs = A.state.subjects.map((s) => `<div class="fr" style="align-items:flex-end;padding:14px 0;border-top:1px solid var(--line)"><div style="flex:1 1 140px;font-size:18px;font-weight:600;color:${s.color};align-self:center">${A.esc(s.name)}<div class="mono muted" style="font-size:11px">${A.esc(s.board)}</div></div>
        <label class="f">First exam date<input type="date" data-act="setExam" data-id="${s.id}" value="${s.examDate || ''}"></label>
        <label class="f">Target grade<select data-act="setTarget" data-id="${s.id}">${A.GRADE_ORDER.map((g) => `<option ${g === s.target ? 'selected' : ''}>${g}</option>`).join('')}</select></label></div>`).join('');
      return `<section><div class="label">Settings</div><h1 class="h1" style="margin-top:6px">Settings</h1></section>
        <div id="syncanchor">${A.syncPanel ? A.syncPanel() : ''}</div>
        <section class="panel"><h2 class="label">Qualifying</h2><div class="fr"><label class="f">Extra time in exams<select data-act="setPref" data-k="extra">${[0, 10, 25, 50, 100].map((n) => `<option value="${n}" ${n === (Number((A.state.prefs || {}).extra) || 0) ? 'selected' : ''}>${n ? n + '%' : 'None'}</option>`).join('')}</select></label><label class="f">Penalty for each missed mark<select data-act="setPref" data-k="pen">${[60, 72, 90, 120].map((n) => `<option value="${n}" ${n === A.qx.penExam() ? 'selected' : ''}>${n} seconds</option>`).join('')}</select></label>${A.state.subjects.map((s) => `<label class="f">Repeat ${A.esc(s.name)} questions after<select data-act="setCool" data-id="${s.id}">${[[14, '2 weeks'], [7, '1 week'], [3, '3 days'], [1, '1 day'], [0, 'Straight away']].map((o) => `<option value="${o[0]}" ${o[0] === A.coolDays(s.id) ? 'selected' : ''}>${o[1]}</option>`).join('')}</select></label>`).join('')}</div><p class="note">Repeat after is how long before a question you got right can come back. A question you missed can come back straight away, and a Retry missed option on the Qualifying page serves only those. A question you saw in the last two weeks counts for less towards your rating. Extra time lengthens the limits in Ranked and is divided out of your clock before you are ranked, so the board stays fair. The penalty is added for every mark you miss in an exam question, and a wrong multiple choice answer costs 60 seconds. Both cost more than the time it takes to earn the mark, so a fast lap with marks skipped cannot beat a slower lap with the marks earned.</p></section>
        <section class="panel"><h2 class="label">Question bank</h2><p class="note">${A.state.questions.length} ${A.state.questions.length === 1 ? 'question' : 'questions'} in your bank. Qualifying draws from it. You add questions here, not in Qualifying.</p><div><a class="btn ghost sm" href="#/questions">Open the question bank</a></div></section>
        <section class="panel"><h2 class="label">You</h2><label class="f" style="max-width:360px">Driver name on your tickets<input data-act="setName" value="${A.esc(A.state.name || '')}" maxlength="24"></label></section>
        <section class="panel"><h2 class="label">Exams and targets</h2><p class="note">Exam dates power your Pace Car and projected grade. Targets decide what rating you need. Add every paper, and your results day, on the Telos page (the hourglass at the top).</p>${subs}</section>
        <section class="panel"><h2 class="label">Your data</h2><p class="note">Your data is saved on this device first. If you are signed in to cloud sync above, it is also copied to your Supabase database. Export a backup now and then as a safety net.</p>
          <div style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn ghost sm" data-act="export">Export backup</button><label class="btn ghost sm" style="cursor:pointer">Import backup<input type="file" accept="application/json,.json" data-act="import" style="display:none"></label><button class="btn ghost sm" data-act="demo">Load sample data</button><button class="btn ghost sm" data-act="wipe" style="color:var(--down)">Erase everything</button></div></section>`;
    }
  };
})();
