/* Old Qualifying links, Standings, Cards (with review) and Settings. */
(function () {
  const A = window.A;

  /* ---------- QUALIFYING ---------- */
  // The Qualifying page and Ranked weekends live in quali2.js and ranked.js. The old stopwatch laps and Normal laps
  // were removed in December 2026: old links land on the Qualifying page, on the same topic when the link names one.
  A.routes['quali/run'] = { render(q) { setTimeout(() => { location.hash = '#/quali' + (q.topic ? '?topic=' + encodeURIComponent(q.topic) : ''); }, 0); return ''; } };
  A.acts.sprint = () => { A.startReview(true); };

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

  /* ---------- SETTINGS ---------- */
  A.routes.settings = {
    mount(q) { if (q.sync) { const el = document.querySelector('#syncanchor input'); if (el) el.focus({ preventScroll: false }); } },
    render() {
      const subs = A.state.subjects.map((s) => `<div class="fr" style="align-items:flex-end;padding:14px 0;border-top:1px solid var(--line)"><div style="flex:1 1 140px;font-size:18px;font-weight:600;color:${s.color};align-self:center">${A.esc(s.name)}<div class="mono muted" style="font-size:11px">${A.esc(s.board)}</div></div>
        <label class="f">First exam date<input type="date" data-act="setExam" data-id="${s.id}" value="${s.examDate || ''}"></label>
        <label class="f">Target grade<select data-act="setTarget" data-id="${s.id}">${A.GRADE_ORDER.map((g) => `<option ${g === s.target ? 'selected' : ''}>${g}</option>`).join('')}</select></label></div>`).join('');
      return `<section><div class="label">Settings</div><h1 class="h1" style="margin-top:6px">Settings</h1></section>
        <div id="syncanchor">${A.syncPanel ? A.syncPanel() : ''}</div>
        <section class="panel"><h2 class="label">Qualifying</h2><div class="fr"><label class="f">Extra time in exams<select data-act="setPref" data-k="extra">${[0, 10, 25, 50, 100].map((n) => `<option value="${n}" ${n === (Number((A.state.prefs || {}).extra) || 0) ? 'selected' : ''}>${n ? n + '%' : 'None'}</option>`).join('')}</select></label><label class="f">Penalty for each missed mark<select data-act="setPref" data-k="pen">${[60, 72, 90, 120].map((n) => `<option value="${n}" ${n === A.qx.penExam() ? 'selected' : ''}>${n} seconds</option>`).join('')}</select></label>${A.state.subjects.map((s) => `<label class="f">Repeat ${A.esc(s.name)} questions after<select data-act="setCool" data-id="${s.id}">${[[14, '2 weeks'], [7, '1 week'], [3, '3 days'], [1, '1 day'], [0, 'Straight away']].map((o) => `<option value="${o[0]}" ${o[0] === A.coolDays(s.id) ? 'selected' : ''}>${o[1]}</option>`).join('')}</select></label>`).join('')}</div><p class="note">Repeat after is how long before a question you got right can come back. A question you missed rests first: it skips your next 2 laps on that topic and at least a day, then comes back near the front. Miss it again and it rests longer (3 laps and 3 days, then 4 laps and a week). Ranked weekends follow these rules. A question you saw in the last two weeks counts for less towards your rating. Extra time lengthens the limits in Ranked and is divided out of your clock before you are ranked, so the board stays fair. The penalty is added for every mark you miss in an exam question, and a wrong multiple choice answer costs 60 seconds. Both cost more than the time it takes to earn the mark, so a fast lap with marks skipped cannot beat a slower lap with the marks earned. An exam question left on 0 marks also adds its par time, 72 seconds a mark, for you and for the rivals.</p></section>
        <section class="panel"><h2 class="label">Question bank</h2><p class="note">${A.state.questions.length} ${A.state.questions.length === 1 ? 'question' : 'questions'} in your bank. Qualifying draws from it. You add questions here, not in Qualifying.</p><div><a class="btn ghost sm" href="#/questions">Open the question bank</a></div></section>
        <section class="panel"><h2 class="label">You</h2><label class="f" style="max-width:360px">Driver name on your tickets<input data-act="setName" value="${A.esc(A.state.name || '')}" maxlength="24"></label></section>
        <section class="panel"><h2 class="label">Exams and targets</h2><p class="note">Exam dates power your Pace Car and projected grade. Targets decide what rating you need. Add every paper, and your results day, on the Telos page (the hourglass at the top).</p>${subs}</section>
        <section class="panel"><h2 class="label">Your data</h2><p class="note">Your data is saved on this device first. If you are signed in to cloud sync above, it is also copied to your Supabase database. Export a backup now and then as a safety net.</p>
          <div style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn ghost sm" data-act="export">Export backup</button><label class="btn ghost sm" style="cursor:pointer">Import backup<input type="file" accept="application/json,.json" data-act="import" style="display:none"></label><button class="btn ghost sm" data-act="demo">Load sample data</button><button class="btn ghost sm" data-act="wipe" style="color:var(--down)">Erase everything</button></div></section>`;
    }
  };
})();
