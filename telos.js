/* Telos: the Greek word for "end goal". A calm countdown page: days to each exam, the gaps between
   exams, and the day results come out. It is reached from the hourglass in the top bar. */
(function () {
  const A = window.A;

  const LINES = [
    'You are not racing anyone else. You are racing the version of you from last month.',
    'Small laps, every day. That is how the gap to your target closes.',
    'Results day is a date on a calendar. Today is the only part you can change.',
    'Every session between now and the exams is one more rep your future self does not have to do under pressure.',
    'The distance to your target is just a number of good sessions. Go and do one.',
    'Rust is only the price of time off. One lap on a topic and it starts to come back.',
    'Calm is a skill. It comes from having done the work. So do the work.'
  ];

  const fmtDate = (k) => {
    const d = new Date(A.fromKey(k));
    return d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });
  };
  const todayKey = () => A.dayKey(Date.now());
  const daysTo = (k) => A.daysBetweenKeys(todayKey(), k);
  const dword = (n) => (n === 1 ? 'day' : 'days');

  A.routes.telos = {
    render() {
      const exams = (A.state.exams || []).slice().sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0));
      const res = A.state.resultsDate;
      const subs = A.state.subjects;
      const upcoming = exams.filter((e) => daysTo(e.date) >= 0);
      const first = upcoming[0], last = upcoming[upcoming.length - 1] || exams[exams.length - 1];
      const line = LINES[Math.floor(A.fromKey(todayKey()) / A.DAY) % LINES.length];

      // season progress: from the day you started to results day (or the last exam)
      const startKey = (A.state.snaps[0] && A.state.snaps[0].d) || A.dayKey(A.state.created);
      const endKey = res || (last && last.date) || '';
      let progress = '';
      if (endKey && A.daysBetweenKeys(startKey, endKey) > 0) {
        const total = A.daysBetweenKeys(startKey, endKey), done = A.clamp(A.daysBetweenKeys(startKey, todayKey()), 0, total);
        const pct = Math.round((done / total) * 100);
        progress = `<div class="panel sm" style="gap:10px"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label">The road so far</span><span class="mono muted" style="font-size:12px">${done} OF ${total} DAYS. ${pct}%</span></div><div class="bar" style="height:12px" role="img" aria-label="${pct} percent of the way to ${res ? 'results day' : 'your last exam'}"><i style="width:${pct}%"></i></div></div>`;
      }

      // the road: every exam in order, with the gap since the one before
      let road = '';
      exams.forEach((e, i) => {
        const sub = A.subject(e.subjectId), d = daysTo(e.date), prev = exams[i - 1];
        const gap = prev ? A.daysBetweenKeys(prev.date, e.date) : null;
        if (prev) road += `<div style="display:flex;align-items:center;gap:14px;padding:2px 0 2px 5px"><span style="width:2px;height:34px;background:var(--line2);margin-right:11px"></span><span class="mono muted" style="font-size:12px;letter-spacing:0.08em">${gap === 0 ? 'SAME DAY' : gap + ' ' + dword(gap).toUpperCase() + ' BETWEEN'}</span></div>`;
        const past = d < 0, today = d === 0;
        road += `<div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap"><span style="width:12px;height:12px;border-radius:50%;background:${past ? 'var(--line2)' : sub ? sub.color : 'var(--accent)'};flex:0 0 12px;margin-left:0"></span>
          <div style="flex:1 1 220px;min-width:0"><div style="font-size:17px;font-weight:600;${past ? 'color:var(--muted)' : ''}"><span style="color:${past ? 'var(--muted)' : sub ? sub.color : 'inherit'}">${A.esc(sub ? sub.name : '')}</span> ${A.esc(e.name)}</div><div class="mono muted" style="font-size:12px;margin-top:2px">${fmtDate(e.date).toUpperCase()}</div></div>
          <div class="mono" style="font-size:18px;font-weight:700;min-width:96px;text-align:right;${past ? 'color:var(--muted)' : ''}">${today ? 'TODAY' : past ? 'DONE' : d + ' ' + dword(d).toUpperCase()}</div>
          ${past ? '' : `<a class="btn ghost sm" href="#/countdown?id=${e.id}">${(e.topicIds || []).length ? 'Countdown' : 'Pick topics'}</a>`}<button class="btn ghost sm" data-act="delExam" data-id="${e.id}" aria-label="Remove ${A.esc(e.name)}">Remove</button></div>`;
      });
      if (res) {
        const lastDate = exams.length ? exams[exams.length - 1].date : null, d = daysTo(res), after = lastDate ? A.daysBetweenKeys(lastDate, res) : null;
        if (lastDate) road += `<div style="display:flex;align-items:center;gap:14px;padding:2px 0 2px 5px"><span style="width:2px;height:34px;background:var(--line2);margin-right:11px"></span><span class="mono muted" style="font-size:12px;letter-spacing:0.08em">${after} ${dword(after).toUpperCase()} AFTER YOUR LAST EXAM</span></div>`;
        road += `<div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;padding:16px 18px;border-radius:6px;border:1.5px solid var(--accent);margin-top:6px"><span style="width:14px;height:14px;border-radius:50%;background:var(--accent);flex:0 0 14px"></span><div style="flex:1 1 220px"><div style="font-size:20px;font-weight:700">Results day</div><div class="mono muted" style="font-size:12px;margin-top:2px">${fmtDate(res).toUpperCase()}</div></div><div class="mono" style="font-size:22px;font-weight:700;color:var(--accent)">${d <= 0 ? (d === 0 ? 'TODAY' : 'IT HAPPENED') : d + ' ' + dword(d).toUpperCase()}</div></div>`;
      }

      // hero numbers
      const big = first ? daysTo(first.date) : (res ? daysTo(res) : null);
      const bigLabel = first ? 'until ' + (A.subject(first.subjectId) ? A.subject(first.subjectId).name + ' ' : '') + first.name : res ? 'until results day' : '';
      const stats = [
        first ? ['First exam', daysTo(first.date) + ' ' + dword(daysTo(first.date)), fmtDate(first.date)] : null,
        last && last.date >= todayKey() ? ['Last exam', daysTo(last.date) + ' ' + dword(daysTo(last.date)), fmtDate(last.date)] : null,
        res ? ['Results day', Math.max(0, daysTo(res)) + ' ' + dword(Math.max(0, daysTo(res))), fmtDate(res)] : null,
        first && last && last !== first ? ['Exam season', A.daysBetweenKeys(first.date, last.date) + ' ' + dword(A.daysBetweenKeys(first.date, last.date)), 'First to last paper'] : null
      ].filter(Boolean).map((s) => `<div class="stat"><div class="label" style="font-size:11px">${s[0]}</div><div class="mono" style="font-size:30px;font-weight:700;letter-spacing:-0.03em;margin-top:4px">${s[1]}</div><div class="soft" style="font-size:13px;margin-top:2px">${s[2]}</div></div>`).join('');

      // what the pace of work so far adds up to
      const perDay = A.studyMs(28) / 28 / 3600000;
      const pace = first && perDay > 0 ? `<p class="soft" style="font-size:16px;line-height:1.6">At the pace you have kept over the last 4 weeks (${perDay.toFixed(1)} hours of focus time a day), you will put in about <b>${Math.round(perDay * Math.max(0, daysTo(first.date)))} more hours</b> before your first exam.</p>` : '';

      // distance to target per subject
      const targets = subs.map((s) => {
        const r = A.subjectRating(s), p = A.projected(s), tgt = A.gradeMin(s.target), d = A.exam(s);
        const gap = r != null ? tgt - r : null;
        return `<div class="line"><span style="width:10px;height:10px;border-radius:3px;background:${s.color}"></span><span style="flex:1 1 140px;font-size:16px;font-weight:600">${A.esc(s.name)}</span><span class="mono muted" style="font-size:12px">TARGET ${s.target}</span><span class="mono" style="font-size:14px;font-weight:700;min-width:90px;text-align:right">${p ? 'ON TRACK FOR ' + p.grade : '--'}</span><span class="mono ${gap != null && gap > 0 ? 'warn' : 'up'}" style="font-size:13px;font-weight:700;min-width:90px;text-align:right">${gap == null ? '--' : gap > 0 ? A.fmt(gap) + ' TO GO' : 'ON TARGET'}</span></div>`;
      }).join('');

      const empty = !exams.length && !res;
      return `<section style="display:flex;flex-direction:column;gap:6px"><div class="label" style="letter-spacing:0.2em">Telos. Your end goal</div>
          ${big != null ? `<div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:18px"><span class="big" style="font-size:clamp(96px,18vw,200px)">${Math.max(0, big)}</span><span style="font-size:clamp(20px,3vw,30px);font-weight:600;max-width:420px;line-height:1.2">${dword(Math.max(0, big))} ${A.esc(bigLabel)}</span></div>` : '<h1 class="h1">Set the date</h1>'}</section>
        <section class="panel out" style="gap:10px"><p style="font-size:clamp(20px,2.6vw,26px);font-weight:600;line-height:1.35;letter-spacing:-0.01em;max-width:820px">${A.esc(line)}</p>${pace}</section>
        ${empty ? '<section class="panel"><p class="soft" style="font-size:16px">Add your exam dates below and this page turns into a countdown. Add your results day too, so you can see the whole road.</p></section>' : ''}
        ${stats ? `<section class="row">${stats}</section>` : ''}${progress}
        ${road ? `<section class="panel" aria-label="The road to results day"><h2 class="label">The road</h2>${road}</section>` : ''}
        ${targets ? `<section class="panel"><h2 class="label">Distance to your targets</h2>${targets}<p class="note" style="color:var(--muted)">Targets and grades come from Settings and your ratings.</p></section>` : ''}
        <section class="row" style="align-items:flex-start"><form class="panel col" data-form="examAdd" style="flex:3 1 420px;gap:14px"><h2 class="label">Add an exam</h2><div class="fr"><label class="f">Subject<select name="subjectId">${A.subjectOptions(A.state.subjects[0].id)}</select></label><label class="f" style="flex:2 1 160px">Paper<input name="name" required maxlength="40" placeholder="Paper 1" value="Paper 1"></label><label class="f">Date<input name="date" type="date" required></label></div><label style="display:flex;gap:8px;align-items:center;font-size:14px"><input type="checkbox" name="test"> A school test (it gets a countdown, but grade projections still aim at the real exams)</label><div><button class="btn sm" type="submit">Add exam</button></div></form>
        <div class="panel col" style="flex:2 1 300px;gap:14px"><h2 class="label">Results day</h2><label class="f">Date<input type="date" data-act="setResults" value="${res || ''}"></label><p class="note">Add the day results come out and it joins the end of the road.</p></div></section>`;
    }
  };

  A.forms.examAdd = (f) => {
    const date = f.date.value, name = f.name.value.trim();
    if (!date || !name) return;
    const e = { id: A.uid(), subjectId: f.subjectId.value, name, date, topicIds: [] };
    if (f.test && f.test.checked) e.test = true;
    A.state.exams.push(e);
    A.save(); location.hash = '#/countdown?id=' + e.id; A.toast('Added. Pick its topics');
  };
  A.acts.delExam = (el) => { A.state.exams = A.state.exams.filter((e) => e.id !== el.dataset.id); A.save(); A.render(); };
  A.acts.setResults = (el) => { A.state.resultsDate = el.value; A.save(); A.render(); A.toast('Results day saved'); };
})();
