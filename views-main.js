/* Home, Topics, Sessions (ticket, live race, result, manual log). */
(function () {
  const A = window.A;

  /* ---------- shared: record a block of questions as a "match" ---------- */
  A.recordMatch = (o) => {
    const band = A.BANDS.find((b) => b.id === o.band) || A.BANDS[1];
    const games = [];
    for (let i = 0; i < o.n; i++) games.push({ opp: band.opp, score: i < o.correct ? 1 : 0 });
    const ts = o.ts || Date.now();
    const res = A.play(o.topicId, games, ts);
    const m = { id: A.uid(), ts, subjectId: o.subjectId, topicId: o.topicId, n: o.n, correct: o.correct, band: band.id, opp: band.opp, before: res.before, after: res.after, delta: res.after - res.before, minutes: o.minutes || 0, tyre: o.tyre || '', source: o.source || 'manual', laps: o.laps || '' };
    A.state.matches.push(m);
    A.snapshot(ts);
    A.save();
    return m;
  };
  const resultOf = (m) => (m.delta > 3 ? 'WIN' : m.delta < -3 ? 'LOSS' : 'DRAW');
  const resultColor = (r) => (r === 'WIN' ? 'var(--up)' : r === 'LOSS' ? 'var(--down)' : 'var(--soft)');
  A.matchResult = resultOf;

  const matchRow = (m) => {
    const tp = A.topic(m.topicId), sub = A.subject(m.subjectId), r = resultOf(m);
    const acc = m.n ? Math.round((m.correct / m.n) * 100) : 0;
    return `<div class="line"><span class="tag" style="background:${resultColor(r)};min-width:58px;text-align:center">${r}</span>
      <div style="flex:1 1 220px;min-width:0"><div style="font-size:16px;font-weight:600"><span style="color:${sub ? sub.color : 'inherit'}">${A.esc(sub ? sub.name : '')}</span> ${A.esc(tp ? tp.topic.name : 'Topic')}</div>
      <div class="mono muted" style="font-size:12px;margin-top:2px">OPPONENT ${A.fmt(m.opp)}. ${A.ago(m.ts).toUpperCase()}${m.minutes ? '. ' + m.minutes + ' MIN' : ''}</div></div>
      <span class="mono soft" style="font-size:13px">${m.correct}/${m.n} ${acc}%</span>
      <span class="mono ${m.delta >= 0 ? 'up' : 'down'}" style="min-width:52px;text-align:right;font-size:15px;font-weight:700">${A.signed(m.delta)}</span></div>`;
  };
  A.matchRow = matchRow;

  /* ---------- HOME ---------- */
  const QUOTE = '\u201CIf you want to take the island, burn the boats.\u201D';
  const QUOTE_BY = 'After Hern\u00e1n Cort\u00e9s, 1519';
  A.routes.home = {
    render() {
      const now = Date.now(), subs = A.state.subjects, has = A.hasData();
      const sessions = A.state.studies.length;
      const dateLine = new Date().toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' }).toUpperCase();
      const hero = `<section class="hero sm"><div class="heroin"><div><span class="mono">${dateLine}</span>
          <h1 class="h1" style="margin-top:12px">Welcome<em>.</em></h1>
          <p class="quote">${QUOTE}</p><span class="mono" style="display:block;margin-top:10px">${QUOTE_BY}</span>
          ${has ? '' : sessions ? '<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:24px"><a class="btn" href="#/quali">Qualify on a topic</a><a class="btn ghost" href="#/papers">Sit a race sim</a></div>' : '<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:24px"><a class="btn" href="#/papers">Sit a race sim</a><button class="btn ghost" data-act="demo">Load sample data</button></div>'}</div>
        <div class="photo short"><img src="hero.jpg" alt="A person working alone at a computer in a dark hall, lit by one spotlight" width="900" height="720"><span class="mono">Late session</span></div></div></section>`;
      if (!has) {
        const S = A.state, done = [(S.prefs && S.prefs.extra > 0), S.questions.length > 0, (S.papers || []).length > 0, S.qualis.length > 0, (S.notes || []).length > 0, (S.exams || []).length > 0];
        const items = [['Set your extra time', 'Settings, under Qualifying. Rankings use it.', '#/settings'], ['Add questions to the bank', 'Ask your Claude for some, paste them in Settings, under Question bank.', '#/questions'], ['Sit your first race sim', 'A paper on any topics. Its time is your race sim time.', '#/papers'], ['Enter a Ranked weekend', 'Qualifying sets your first topic rating.', '#/quali'], ['Add the starter notes to your Brain', 'The paper guide, topic map and test notes.', '#/brain'], ['Set your exam dates', 'Telos counts down to every paper.', '#/telos']];
        const nd = done.filter(Boolean).length;
        return `${syncBanner()}${A.seasonBannerHtml ? A.seasonBannerHtml() : ''}${hero}
        <section class="kpis" aria-label="At a glance"><div><span class="label">Exams rating</span><b class="muted">--</b></div><div><span class="label">Mind rating</span><b class="muted">--</b></div><div><span class="label">Race sim time this week</span><b>${A.focusText(A.studyMs(7))}</b></div><div><span class="label">Race sims</span><b>${(S.papers || []).length}</b></div></section>
        <section class="row" style="align-items:stretch"><div class="panel col" style="flex:2 1 460px"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><h2 class="label">Get started</h2><span class="mono muted" style="font-size:12px">${nd} OF ${items.length} DONE</span></div><div class="steps">${items.map((it, i) => `<a class="step ${done[i] ? 'done' : ''}" href="${it[2]}"><span class="tick">${done[i] ? '&#10003;' : ''}</span><span><span class="t" style="font-size:16px">${it[0]}</span><span class="note" style="display:block;margin:2px 0 0">${it[1]}</span></span><span class="go">${done[i] ? '' : 'Open'}</span></a>`).join('')}</div></div>
          <div class="panel col" style="flex:1 1 280px"><h2 class="label">How it works</h2><p class="note" style="margin:0;font-size:15px;line-height:1.6">Areté rates you on every topic like a chess player. Race sims (papers) set your rating and are the only time that counts. Sprints before each school test and Qualifying score championship points. Topics you leave alone go rusty. The championship pits you against 21 rivals and your past self.</p>${S.studies.length ? `<div style="margin-top:6px"><span class="label">Recent sessions</span>${A.sessionRows(3)}</div>` : ''}<button class="btn ghost sm" data-act="demo" style="align-self:flex-start">Load sample data</button></div></section>`;
      }
      const ov = A.overall(), rk = A.rank(ov), week = A.valueAgo('all', 7), dWeek = week != null ? ov - week : null;
      const ser = A.series('all'), peak = Math.max(ov, ...ser.map((p) => p.v));
      const spark = A.spark(A.down(ser.map((p) => p.v).concat([ov]), 30), 'var(--accent)', 'Overall rating over time');
      const withExam = subs.filter((s) => A.examDateOf(s)).sort((a, b) => A.exam(a) - A.exam(b))[0] || subs[0];
      const proj = A.projected(withExam), sug = A.suggest(), cnt = A.fc ? A.fc.counts('') : { new: 0, learn: 0, review: 0 }, due = cnt.new + cnt.learn + cnt.review;
      let rusty = 0; subs.forEach((s) => s.topics.forEach((t) => { const st = A.tstate(t.id); if (st.n > 0 && A.eff(st, now).rd > 140) rusty++; }));
      const exDays = A.exam(withExam);
      // the Qualifying card shows your latest Ranked weekend (Normal laps were removed in December 2026)
      const lastW = (A.state.ranked || []).slice().sort((a, b) => b.ts - a.ts)[0];
      let qHtml = '<span class="label">Qualifying</span><span class="h3">Enter your first Ranked weekend</span><span class="note">Three knockout segments against 21 rivals and your ghost.</span>';
      if (lastW) {
        const t = A.topic(lastW.topicId);
        qHtml = `<span class="label">Qualifying</span><span class="num" style="font-size:30px">${lastW.pole ? 'POLE' : lastW.finalPos ? 'P' + lastW.finalPos : 'OUT Q' + lastW.out}</span><span class="note">Your last Ranked weekend${t ? ', ' + A.esc(t.topic.name) : ''}. ${lastW.pole ? 'Defend it.' : 'Go again and climb the grid.'}</span>`;
      }
      const lanes = subs.map((s) => {
        const r = A.subjectRating(s), sr = A.series(s.id).map((p) => p.v), w = A.valueAgo(s.id, 7), d = r != null && w != null ? r - w : null;
        return `<a class="panel sm lane col" href="#/topics?s=${s.id}" style="text-decoration:none;gap:10px"><div style="display:flex;justify-content:space-between"><span class="label" style="color:${s.color}">${A.esc(s.name)}</span><span class="mono muted" style="font-size:12px">${A.esc(s.board).toUpperCase()}</span></div>
          <div class="num">${r != null ? A.fmt(r) : '--'}</div>
          <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span style="font-size:16px">${r != null ? A.rank(r).name : 'Unrated'}</span><span style="display:flex;gap:10px;flex-wrap:wrap">${A.subjectRust(s) >= 1 ? `<span class="mono warn" style="font-size:13px" title="Rating points lost because you have not revised for a while">&minus;${Math.round(A.subjectRust(s))} RUST</span>` : ''}${d != null ? `<span class="mono ${d >= 0 ? 'up' : 'down'}" style="font-size:13px">${A.signed(d)} WEEK</span>` : ''}</span></div>
          ${A.spark(A.down(sr.concat(r != null ? [r] : []), 24), s.color, s.name + ' rating over time')}</a>`;
      }).join('');
      const recent = A.state.matches.slice().sort((a, b) => b.ts - a.ts).slice(0, 4).map(matchRow).join('');
      const wins = A.state.matches.filter((m) => resultOf(m) === 'WIN').length, losses = A.state.matches.filter((m) => resultOf(m) === 'LOSS').length, draws = A.state.matches.length - wins - losses;
      const stand = A.standings('all');
      const tip = sug && sug.e ? `Your weakest or rustiest topic right now is <b>${A.esc(sug.topic.name)}</b> (${A.esc(sug.subject.name)}), rated ${A.fmt(sug.e.r)}${sug.e.days > 14 ? ', untouched for ' + Math.round(sug.e.days) + ' days' : ''}.` : 'Log a session to get a recommendation.';
      const gradeNote = A.examDateOf(withExam) ? `Target ${withExam.target}. ${proj && proj.rating < A.gradeMin(withExam.target) ? 'You need about <b style="color:var(--text)">+' + A.fmt(A.gradeMin(withExam.target) - proj.rating) + '</b> more than your current trend.' : 'You are on pace for your target.'}` : 'Set an exam date in Settings for a proper projection.';
      return `${syncBanner()}${A.seasonBannerHtml ? A.seasonBannerHtml() : ''}${hero}
      ${A.qtodayHtml ? A.qtodayHtml() : ''}
      ${A.homeFocusHtml ? A.homeFocusHtml() : ''}
      <section class="row">
        <div class="panel col" style="flex:3 1 560px;padding:34px" aria-label="Overall rating">
          <div class="label">Overall rating</div>
          <div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:16px"><span class="big">${A.fmt(ov)}</span>${dWeek != null ? `<span class="mono ${dWeek >= 0 ? 'up' : 'down'}" style="font-size:15px">${A.signed(dWeek)} WEEK</span>` : ''}</div>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:14px"><span class="h3" style="font-size:26px">${rk.name}</span><span class="mono muted" style="font-size:12px;text-transform:uppercase">${rk.next ? A.fmt(rk.next.min - ov) + ' to ' + rk.next.name + '. ' : ''}Peak ${A.fmt(peak)}. ${A.hours(A.studyMs(7))} h race sim time this week</span></div>
          ${spark}
          <div class="trio"><div><span class="label">Exams</span><div class="num">${A.fmt(ov)}</div></div><div><span class="label">Mind</span><div class="num muted">--</div></div><div><span class="label">Rusty topics</span><div class="num ${rusty ? 'rustc' : ''}">${rusty}</div></div></div>
        </div>
        <div class="col" style="flex:1 1 280px;display:flex;flex-direction:column;gap:20px">
          <div class="panel" style="flex:1" aria-label="Projected grade"><div class="label">Projected grade. ${A.esc(withExam.name)}</div>
            <div style="display:flex;align-items:baseline;gap:14px"><span class="ph">${proj ? proj.grade : '--'}</span><span class="soft" style="font-size:15px">${exDays != null ? 'by exam day' : 'in 90 days'}</span></div>
            <div class="note">${gradeNote}</div>
            ${exDays != null && exDays >= 0 ? `<div style="margin-top:auto;display:flex;justify-content:space-between"><span class="label">${A.esc(withExam.name)} exam</span><span class="num" style="font-size:13px">${exDays} ${exDays === 1 ? 'day' : 'days'}</span></div>` : ''}</div>
          <a class="btn" href="#/papers" style="min-height:60px;font-size:17px">Sit a race sim</a>
        </div>
      </section>
      <section class="row" aria-label="Today">
        ${A.sprint && A.sprint.next() ? (() => { const x = A.sprint.next(), sb = A.subject(x.subjectId), op = A.sprint.isOpen(x); return `<a class="cardlink" href="#/pitwall"><span class="label" style="color:${sb ? sb.color : 'inherit'}">Next sprint. ${sb ? A.esc(sb.name) : ''}</span><span class="h3">${op ? 'Open now' : A.esc(A.sprint.fmt(A.sprint.opens(x)))}</span><span class="note">${A.esc(A.sprint.title(x))}. ${x.marks} marks. Top eight score points.</span></a>`; })() : `<a class="cardlink" href="#/quali?topic=${sug ? sug.topic.id : ''}"><span class="label" style="color:${sug ? sug.subject.color : 'inherit'}">Next lap. ${sug ? A.esc(sug.subject.name) : ''}</span><span class="h3">${sug ? A.esc(sug.topic.name) : 'Pick a topic'}</span><span class="note">Your weakest spot right now. Qualify on it.</span></a>`}
        <a class="cardlink" href="#/quali">${qHtml}</a>
        <a class="cardlink" href="#/papers"><span class="label">Race sim time this week</span><span class="h3">${A.focusText(A.studyMs(7))}</span><span class="note">${A.focusText(A.studyMs(1))} today. Only time on papers counts.</span></a>
        <a class="cardlink" href="#/cards"><span class="label">Cards today</span><span class="h3">${due} ${due === 1 ? 'card' : 'cards'}</span><span class="note">${due ? cnt.review + ' to review, ' + cnt.learn + ' learning, ' + cnt.new + ' new. About ' + Math.max(1, Math.round(due / 4)) + ' minutes.' : 'All caught up.'}</span></a>
      </section>
      <section class="row" aria-label="Subjects">${lanes}</section>
      <section class="row">
        <div class="panel col" style="flex:3 1 560px" aria-label="Recent matches"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px"><h2 class="label">Recent matches</h2><span class="mono muted" style="font-size:12px">RECORD ${wins} W / ${draws} D / ${losses} L</span></div>${recent || '<p class="note">No matches yet.</p>'}<p class="note" style="color:var(--muted)">Win, draw or loss compares your score with what your rating predicted for those questions.</p></div>
        <div class="panel out col" style="flex:2 1 340px" aria-label="Your next move"><h2 class="label">Your next move</h2><p style="font-size:19px;line-height:1.5;font-weight:500">${tip}</p>
          <div class="mono muted" style="font-size:12px">WORKED OUT FROM YOUR RATINGS</div></div>
      </section>
      <a class="cardlink" href="#/standings" style="flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;flex:none;padding:18px 24px"><span class="label">Driver standings</span><span class="soft" style="font-size:15px">You are P${stand.you} of ${stand.rows.length} against past versions of you.${stand.peak > stand.cur + 0.5 ? ' Beat Peak You with +' + Math.ceil(stand.peak - stand.cur) + ' rating.' : ''}</span><span style="font-size:14px;color:var(--accent)">Open</span></a>`;
    }
  };

  function syncBanner() {
    if (!A.sync || A.sync.signedIn()) return '';
    return `<a class="cardlink" href="#/settings?sync=1" style="flex:none;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;padding:16px 22px;border-radius:6px;border-color:var(--accent)"><span style="font-size:15px;font-weight:600">Sign in to keep your data safe and in step across your devices</span><span style="font-size:14px;font-weight:700;color:var(--accent)">Sign in</span></a>`;
  }
  /* ---------- TOPICS ---------- */
  A.routes.topics = {
    render(q) {
      const subs = A.state.subjects;
      const cur = A.subject(q.s) || subs[0];
      const now = Date.now();
      const tabs = subs.map((s) => `<a class="chip ${s.id === cur.id ? 'on' : ''}" href="#/topics?s=${s.id}" style="text-decoration:none">${A.esc(s.name)}</a>`).join('');
      const groups = {};
      cur.topics.forEach((t) => { (groups[t.group || 'Topics'] = groups[t.group || 'Topics'] || []).push(t); });
      const html = Object.keys(groups).map((g) => {
        const rows = groups[g].map((t) => {
          const s = A.tstate(t.id), e = A.eff(s, now), studied = s.n > 0 || !!s.g, tg = A.topicGrade(t.id, now);
          const meta = studied ? 'LAST ' + A.ago(s.last).toUpperCase() + '. ' + s.n + ' QUESTIONS. RATED ' + A.fmt(e.r) + (tg.slip ? '. <span style="color:var(--yellow)">SLIPPED FROM ' + tg.base + '</span>' : e.rust >= 1 ? '. <span style="color:var(--yellow)">RUST &minus;' + Math.round(e.rust) + '</span>' : '') : 'NO GRADE YET. YOUR FIRST PAPER OR LAP SETS IT';
          const head = `<div style="flex:1 1 240px;min-width:0"><div style="font-size:16px;font-weight:600">${A.esc(t.name)}</div><div class="mono muted" style="font-size:12px;margin-top:2px">${meta}</div></div>
            ${A.gradeRing(tg)}${studied ? A.gradeBar(tg) : ''}
            <a class="btn ghost sm" href="#/quali?topic=${t.id}">Qualify</a>${t.custom ? `<button class="btn ghost sm" data-act="delTopic" data-id="${t.id}" aria-label="Delete ${A.esc(t.name)}">Delete</button>` : ''}`;
          if (!studied) return `<div class="line trow">${head}</div>`;
          // open the row for the sub-topic breakdown and what to do next
          const subs = A.subStats(t.id).map((z) => { const pc = z.pct == null ? null : Math.round(z.pct * 100); return `<div class="sbar"><span class="sn">${A.esc(z.name)}</span><span class="bar"><i class="${pc == null ? '' : pc >= 70 ? 'ok' : pc < 40 ? 'bad' : 'am'}" style="width:${pc == null ? 0 : Math.max(3, pc)}%"></i></span><span class="mono sp">${pc == null ? 'NOT TRIED' : pc + '%'}</span><span class="mono muted sc">${z.seen}/${z.total}</span></div>`; }).join('');
          const ng = tg.next || tg.g;
          return `<details class="trow"><summary class="line">${head}<span class="chev" aria-hidden="true"></span></summary>
            <div class="tdet"><p class="note" style="margin:0;color:var(--text)">${A.esc(A.gradeTip(tg))} <span class="muted">${Math.round(tg.conf * 100)}% sure of the rating.</span></p>
              ${subs ? `<div class="label" style="margin-top:4px">Sub-topics. Last score on each question you have done</div>${subs}` : '<p class="note" style="margin:0">No questions in the bank for this topic yet.</p>'}
              <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn sm" data-act="gPaper" data-s="${cur.id}" data-ids="${t.id}" data-g="${ng}" data-m="25">Sit ${/^[AE]/.test(ng) ? 'an' : 'a'} ${A.esc(ng)} paper</button>${tg.slip || tg.below ? `<button class="btn ghost sm" data-act="gPaper" data-s="${cur.id}" data-ids="${t.id}" data-g="${tg.g}" data-m="25">Defend ${A.esc(tg.g)}</button>` : ''}</div></div></details>`;
        }).join('');
        const gs = groups[g].map((t) => A.topicGrade(t.id, now)).filter(Boolean);
        const avgs = gs.map((x) => x.r);
        const mid = gs.length ? A.TOPIC_LADDER[Math.round(gs.reduce((a, x) => a + A.gradeIdx(x.g), 0) / gs.length)] : '';
        const avg = mid ? 'AVERAGE ' + mid : '--';
        return `<details class="panel sm" ${avgs.length ? 'open' : ''}><summary style="cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:44px;list-style:none"><span style="font-size:18px;font-weight:600">${A.esc(g)}</span><span class="mono muted" style="font-size:13px">${groups[g].length} topics. ${gs.length} graded. ${avg}</span></summary>${rows}</details>`;
      }).join('');
      return `<section><div class="label">Topics</div><h1 class="h1" style="margin-top:6px">${A.esc(cur.name)}</h1><p class="note" style="margin-top:8px">${A.esc(cur.board)}. Every topic has a grade, E to S, the same ladder as Papers. Pass a paper at the next grade to move up. The ring is how sure the rating is, the bar is how close you are to the next grade, and a topic left alone for 4 weeks slips a grade. Tap a topic for its sub-topics.</p></section>
        <div style="display:flex;flex-wrap:wrap;gap:8px">${tabs}</div>${html}
        <form class="panel sm" data-form="addTopic"><h2 class="label">Add a topic to ${A.esc(cur.name)}</h2><input type="hidden" name="subjectId" value="${cur.id}"><div class="fr">
          <label class="f" style="flex:2 1 260px">Topic name<input name="name" required maxlength="80" placeholder="e.g. 1.8.7 Differential equations in context"></label>
          <label class="f">Group<input name="group" maxlength="60" placeholder="Optional" list="groups"></label></div>
          <datalist id="groups">${Object.keys(groups).map((g) => `<option value="${A.esc(g)}">`).join('')}</datalist><div><button class="btn sm" type="submit">Add topic</button></div></form>`;
    }
  };
  A.forms.addTopic = (f) => {
    const sub = A.subject(f.subjectId.value), name = f.name.value.trim();
    if (!sub || !name) return;
    sub.topics.push({ id: sub.id + '-x-' + A.uid(), name, group: f.group.value.trim() || 'My topics', custom: true });
    A.save(); A.render(); A.toast('Topic added');
  };
  A.acts.delTopic = (el) => {
    const t = A.topic(el.dataset.id);
    if (!t || !confirm('Delete "' + t.topic.name + '"? Its rating history is removed too.')) return;
    t.subject.topics = t.subject.topics.filter((x) => x.id !== el.dataset.id);
    delete A.state.ratings[el.dataset.id];
    A.save(); A.render();
  };

  /* ---------- SESSIONS: book a ticket ---------- */
  function bookState(q) {
    if (!A.ui.book) {
      const sug = A.suggest();
      A.ui.book = { subjectId: sug ? sug.subject.id : A.state.subjects[0].id, topicId: sug ? sug.topic.id : '', tyre: 'medium', band: 'standard' };
    }
    if (q && q.topic) { const t = A.topic(q.topic); if (t) { A.ui.book.subjectId = t.subject.id; A.ui.book.topicId = t.topic.id; } }
    const b = A.ui.book, sub = A.subject(b.subjectId);
    if (!sub.topics.find((t) => t.id === b.topicId)) b.topicId = sub.topics[0] ? sub.topics[0].id : '';
    return b;
  }
  const ticketNo = (id) => { let h = 0; for (let i = 0; i < id.length; i++) h = (h * 31 + id.charCodeAt(i)) >>> 0; return String(h).padStart(10, '0').slice(0, 10); };
  const barcode = (no) => {
    const w = [2, 1, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 2, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 2, 1, 1, 2, 1, 3, 1, 2, 1, 1, 2, 1, 3];
    return w.map((x, i) => `<span style="flex:${((x + Number(no[i % 10])) % 3) + 1};background:${i % 2 ? 'transparent' : '#14120E'}"></span>`).join('');
  };
  function ticketHtml(o) {
    const sub = A.subject(o.subjectId), tp = sub.topics.find((t) => t.id === o.topicId), ty = A.TYRES.find((t) => t.id === o.tyre);
    const studied = sub.topics.filter((t) => A.tstate(t.id).n > 0).sort((a, b) => A.eff(A.tstate(b.id), Date.now()).r - A.eff(A.tstate(a.id), Date.now()).r);
    const pos = studied.findIndex((t) => t.id === o.topicId);
    const grid = (pos >= 0 ? pos + 1 : studied.length + 1), of = Math.max(studied.length + (pos < 0 ? 1 : 0), 1);
    const d = new Date(o.ts || Date.now());
    const no = ticketNo(o.id || (o.subjectId + o.topicId));
    return `<div class="ticketwrap"><div class="ticket" role="img" aria-label="Session ticket. ${A.esc(tp ? tp.name : '')} Grand Prix. Grid P${grid} of ${of}. ${ty.name} tyre, ${ty.minutes} minutes, ${ty.laps} laps.">
      <div class="main"><div style="display:flex;justify-content:space-between;align-items:center;gap:12px"><div style="display:flex;align-items:center;gap:10px"><div style="display:flex;gap:3px;transform:skewX(-18deg)"><span style="width:5px;height:20px;background:#E5322D"></span><span style="width:5px;height:20px;background:#14120E"></span></div><span class="v" style="font-size:22px">Areté Grand Prix</span></div><span class="k">Admit one</span></div>
        <div style="height:3px;background:repeating-linear-gradient(90deg,#14120E 0 12px,#F2EDE0 12px 24px)"></div>
        <div><div class="k">Event</div><div class="ev">${A.esc(tp ? tp.name.replace(/^[\d.]+\s/, '') : 'Session')}<br>Grand Prix</div></div>
        <div class="grid3"><div><div class="k">Driver</div><div class="v">${A.esc(A.state.name || 'You')}</div></div><div><div class="k">Grid</div><div class="v">P${grid} / ${of}</div></div><div><div class="k">Gate</div><div class="v">${sub.name.charAt(0).toUpperCase()}${(Number(no.slice(-2)) % 9) + 1}</div></div>
          <div><div class="k">Tyre</div><div class="v"><span class="tyre" style="border-color:${ty.color === '#F4F4F6' ? '#14120E' : ty.color}"></span>${ty.name}</div></div><div><div class="k">Duration</div><div class="v">${ty.minutes} min</div></div><div><div class="k">Laps</div><div class="v">${ty.laps} laps</div></div>
          <div><div class="k">Date</div><div class="v">${d.getDate()} ${d.toLocaleString('en-GB', { month: 'short' })} ${d.getFullYear()}</div></div><div><div class="k">Start</div><div class="v">${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}</div></div><div><div class="k">Class</div><div class="v">${A.esc(sub.name)}</div></div></div>
        <div style="display:flex;justify-content:space-between;gap:12px;border-top:1.5px dashed #B8B09C;padding-top:12px;flex-wrap:wrap"><span class="k">Valid for one session. Not transferable.</span><span class="k">Practice ticket. Not an official event ticket.</span></div></div>
      <div class="perf"></div>
      <div class="stub"><div class="k">Boarding stub</div><div class="v" style="font-size:26px">Grid P${grid}<br>Gate ${sub.name.charAt(0).toUpperCase()}${(Number(no.slice(-2)) % 9) + 1}</div><div class="bars" aria-hidden="true">${barcode(no)}</div><div class="k" style="text-align:center">${no.replace(/(\d{4})(\d{4})(\d{2})/, '$1 $2 $3')}</div><div class="k" style="margin-top:auto">Scan to start timer</div></div>
      <div class="notch" style="left:calc(100% - 222px - 14px);top:-14px"></div><div class="notch" style="left:calc(100% - 222px - 14px);bottom:-14px"></div></div></div>`;
  }

  A.routes.book = {
    render(q) {
      const b = bookState(q), sub = A.subject(b.subjectId);
      const subs = A.state.subjects.map((s) => `<button class="chip ${s.id === b.subjectId ? 'on' : ''}" data-act="bookSet" data-k="subjectId" data-v="${s.id}">${A.esc(s.name)}</button>`).join('');
      const tyres = A.TYRES.map((t) => `<button class="opt ${t.id === b.tyre ? 'on' : ''}" data-act="bookSet" data-k="tyre" data-v="${t.id}" aria-pressed="${t.id === b.tyre}"><span class="tyre" style="border-color:${t.color}"></span><span><span style="display:block;font-size:16px;font-weight:600">${t.name}</span><span class="mono muted" style="font-size:11px">${t.minutes} MIN. ${t.laps} LAPS</span></span></button>`).join('');
      const live = A.state.active ? `<div class="panel out" style="flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between"><span>You have a session in progress.</span><a class="btn sm" href="#/live">Resume</a></div>` : '';
      return `<section><div class="label">Sessions</div><h1 class="h1" style="margin-top:6px">Book a session</h1></section>${live}
        <section class="panel" style="gap:18px"><div class="fr"><label class="f" style="flex:2 1 300px">Subject<div style="display:flex;flex-wrap:wrap;gap:8px;text-transform:none;letter-spacing:0;font-family:inherit">${subs}</div></label>
          <label class="f" style="flex:3 1 300px">Topic<select data-bind="book.topicId" aria-label="Topic">${A.topicOptions(b.subjectId, b.topicId)}</select></label></div>
          <div class="label">Tyre. Sets the length</div><div style="display:flex;flex-wrap:wrap;gap:10px">${tyres}</div></section>
        ${ticketHtml({ id: b.subjectId + b.topicId + b.tyre, subjectId: b.subjectId, topicId: b.topicId, tyre: b.tyre })}
        <div style="display:flex;flex-wrap:wrap;gap:12px"><button class="btn" data-act="startLive">Lights out. Start session</button><a class="btn ghost" href="#/log">Log results from elsewhere</a></div>
        <p class="note">Start the clock and revise. The car runs laps while you work, and your focus time is logged. Your rating changes in Qualifying, and when you log results from revision you did elsewhere.</p>
        <section class="row" style="align-items:stretch"><div class="panel col" style="flex:2 1 420px"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><h2 class="label">Session log</h2><span class="mono muted" style="font-size:12px">${A.state.studies.length} SESSIONS SAVED</span></div>${A.sessionRows(10) || '<p class="note">No sessions yet. Your first one will appear here the moment you finish it.</p>'}</div>
          <div class="panel col" style="flex:1 1 260px"><h2 class="label">Focus time</h2><div class="line" style="border-top:0"><span style="flex:1">Today</span><span class="num">${A.focusText(A.studyMs(1))}</span></div><div class="line"><span style="flex:1">Last 7 days</span><span class="num">${A.focusText(A.studyMs(7))}</span></div><div class="line"><span style="flex:1">Last 30 days</span><span class="num">${A.focusText(A.studyMs(30))}</span></div>${A.state.subjects.map((s) => `<div class="line"><span style="flex:1;color:${s.color}">${A.esc(s.name)}</span><span class="num muted">${A.focusText(A.studyMs(7, s.id))}</span></div>`).join('')}<p class="note">Subjects show the last 7 days.</p></div></section>`;
    }
  };
  A.acts.bookSet = (el) => { A.ui.book[el.dataset.k] = el.dataset.v; if (el.dataset.k === 'subjectId') A.ui.book.topicId = ''; A.render(); };
  /* ---------- RESULT ---------- */
  A.routes.result = {
    render(q, args) {
      const m = A.state.matches.find((x) => x.id === args[0]);
      if (!m) return `<section class="panel"><h1 class="h1">Result not found</h1><div><a class="btn" href="#/">Home</a></div></section>`;
      const tp = A.topic(m.topicId), r = resultOf(m), acc = Math.round((m.correct / m.n) * 100);
      const rk0 = A.rank(m.before), rk1 = A.rank(m.after);
      const laps = (m.laps || '').split('').map((c, i) => `<span class="tag" style="background:${c === '1' ? 'var(--up)' : 'var(--down)'};min-width:34px;text-align:center">${i + 1}</span>`).join(' ');
      return `<section><div class="label" style="color:${tp ? tp.subject.color : 'inherit'}">${A.esc(tp ? tp.subject.name : '')}. ${A.esc(tp ? tp.topic.name : '')}</div><h1 class="h1" style="margin-top:6px;color:${resultColor(r)}">${r}</h1></section>
        <section class="row"><div class="panel col" style="flex:2 1 400px"><div class="label">Topic rating</div><div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:14px"><span class="big" style="font-size:clamp(72px,12vw,120px)">${A.fmt(m.after)}</span><span class="mono ${m.delta >= 0 ? 'up' : 'down'}" style="font-size:24px;font-weight:700">${A.signed(m.delta)}</span></div>
          <div class="note">Up from ${A.fmt(m.before)}. ${rk1.name}${rk1.idx > rk0.idx ? '. Rank up!' : ''}${rk1.idx < rk0.idx ? '. Rank down.' : ''}</div></div>
        <div class="panel col" style="flex:1 1 300px"><div class="label">Match</div><div class="num" style="font-size:56px">${acc}%</div><div class="note">${m.correct} of ${m.n} correct against ${A.fmt(m.opp)} rated questions${m.minutes ? ' in ' + m.minutes + ' min' : ''}.</div>${laps ? `<div style="display:flex;flex-wrap:wrap;gap:6px">${laps}</div>` : ''}<div class="note" style="color:var(--muted)">A win means you did better than your rating predicted, a loss means worse. It is not just the score.</div></div></section>
        <div style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn" href="#/book">Book another</a><a class="btn ghost" href="#/">Home</a><a class="btn ghost" href="#/standings">Standings</a></div>`;
    }
  };

  /* ---------- manual log ---------- */
  A.routes.log = {
    render() {
      const sug = A.suggest(), sid = A.ui.book ? A.ui.book.subjectId : (sug ? sug.subject.id : A.state.subjects[0].id);
      const bands = A.BANDS.map((x) => `<option value="${x.id}" ${x.id === 'standard' ? 'selected' : ''}>${x.name} (${x.opp}). ${x.hint}</option>`).join('');
      return `<section><div class="label">Sessions</div><h1 class="h1" style="margin-top:6px">Log a session</h1><p class="note" style="margin-top:8px">For revision you did somewhere else, such as a chat with Claude or a past paper. Count the questions you attempted and how many you got right.</p></section>
        <form class="panel" data-form="log" style="gap:18px"><div class="fr"><label class="f">Subject<select name="subjectId" data-topics="#lt">${A.subjectOptions(sid)}</select></label><label class="f" style="flex:2 1 300px">Topic<select name="topicId" id="lt">${A.topicOptions(sid, sug ? sug.topic.id : '')}</select></label></div>
          <div class="fr"><label class="f">Questions attempted<input name="n" type="number" min="1" max="200" value="10" required inputmode="numeric"></label><label class="f">Correct<input name="correct" type="number" min="0" max="200" value="7" required inputmode="numeric"></label><label class="f">Minutes<input name="minutes" type="number" min="0" max="600" value="30" inputmode="numeric"></label></div>
          <label class="f" style="max-width:560px">Question difficulty<select name="band">${bands}</select></label>
          <div><button class="btn" type="submit">Save session</button></div></form>
        <p class="note">Rating changes depend on difficulty. Getting 7 of 10 on Hard questions moves you far more than 7 of 10 on Easy ones.</p>`;
    }
  };
  A.forms.log = (f) => {
    const n = parseInt(f.n.value, 10), c = parseInt(f.correct.value, 10);
    if (!(n >= 1) || !(c >= 0) || c > n) { A.toast('Correct answers cannot be more than questions'); return; }
    const m = A.recordMatch({ subjectId: f.subjectId.value, topicId: f.topicId.value, n, correct: c, band: f.band.value, minutes: parseInt(f.minutes.value, 10) || 0, source: 'manual' });
    location.hash = '#/result/' + m.id;
  };
})();
