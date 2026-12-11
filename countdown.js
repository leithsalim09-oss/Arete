/* Exam countdown (#/countdown?id=) and the Home focus panels: the next test with only its topics and a readiness
   percent for each, and the weakest topics with a "Fix these" paper. Grades and readiness come from grades.js.
   See docs/topic-grades.md. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const today = () => A.dayKey(Date.now());
  const daysTo = (k) => A.daysBetweenKeys(today(), k);
  const pct = (x) => Math.round(x * 100);
  const tone = (p) => (p >= 75 ? 'ok' : p < 45 ? 'bad' : 'am');
  const targetOf = (e) => { const s = A.subject(e.subjectId); return e.target || (s && s.target) || 'A'; };

  // upcoming exams and tests that have topics picked, soonest first
  A.focusExams = () => (A.state.exams || []).filter((e) => e.date && daysTo(e.date) >= 0 && (e.topicIds || []).length)
    .sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0));

  // each topic of an exam with its grade and readiness, least ready first
  const examRows = (e) => {
    const tgt = targetOf(e);
    return (e.topicIds || []).map((id) => ({ id, t: A.topic(id), g: A.topicGrade(id), ready: A.readiness(id, tgt) })).filter((z) => z.t)
      .sort((a, b) => a.ready - b.ready);
  };
  A.examReadiness = (e) => { const r = examRows(e); return r.length ? r.reduce((a, z) => a + z.ready, 0) / r.length : 0; };

  const ring = (p, big) => {
    const sz = big ? 96 : 64;
    return `<span class="rring ${tone(p)}" style="width:${sz}px;height:${sz}px" role="img" aria-label="${p} percent ready"><svg viewBox="0 0 40 40" aria-hidden="true"><circle class="bg" cx="20" cy="20" r="17" pathLength="100"/><circle class="fg" cx="20" cy="20" r="17" pathLength="100" stroke-dasharray="${Math.max(1, p)} 100"/></svg><b>${p}%</b></span>`;
  };
  const rowHtml = (z, e) => {
    const p = pct(z.ready);
    const why = !z.g ? 'Not started. One lap or paper sets the grade.' : A.gradeTip(z.g);
    return `<div class="line" style="flex-wrap:wrap"><div style="flex:1 1 220px;min-width:0"><div style="font-size:16px;font-weight:600">${esc(z.t.topic.name)}</div><div class="note" style="margin:2px 0 0;font-size:13px">${esc(why)}</div></div>
      ${A.gradeRing(z.g)}<span class="rdy"><span class="bar"><i class="${tone(p)}" style="width:${Math.max(2, p)}%"></i></span><span class="mono">${z.g ? p + '% READY' : 'NOT GRADED YET'}</span></span>
      <button class="btn ghost sm" data-act="gPaper" data-s="${e.subjectId}" data-ids="${z.id}" data-g="next" data-m="25">Paper</button></div>`;
  };

  /* ---------- Home: the next test, and the weakest topics ---------- */
  A.homeFocusHtml = () => {
    const ex = A.focusExams().filter((e) => daysTo(e.date) <= 60)[0];
    let exHtml = '';
    if (ex) {
      const rows = examRows(ex), d = daysTo(ex.date), all = pct(A.examReadiness(ex)), s = A.subject(ex.subjectId);
      const fix = rows.slice(0, 3).map((z) => z.id).join(',');
      exHtml = `<div class="panel col out" style="flex:3 1 460px;gap:12px" aria-label="${esc(ex.name)} countdown"><div style="display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap">
          <div><span class="label" style="color:${s ? s.color : 'inherit'}">${esc(s ? s.name : '')}. ${esc(ex.name)}</span><div style="display:flex;align-items:baseline;gap:10px;margin-top:6px"><span class="num" style="font-size:44px">${d === 0 ? 'Today' : d}</span>${d ? `<span class="soft">${d === 1 ? 'day to go' : 'days to go'}</span>` : ''}</div></div>${ring(all)}</div>
        <span class="label">Least ready first. Target ${esc(targetOf(ex))}</span>${rows.slice(0, 4).map((z) => rowHtml(z, ex)).join('')}
        <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn sm" data-act="gPaper" data-s="${ex.subjectId}" data-ids="${fix}" data-g="next" data-m="50">Fix the weakest 3</button><a class="btn ghost sm" href="#/countdown?id=${ex.id}">All ${rows.length} topics</a></div></div>`;
    }
    const subs = A.state.subjects.map((s) => ({ s, w: A.weakest(s.id, 3, true) })).filter((z) => z.w.length);
    const weak = subs.length ? `<div class="panel col" style="flex:2 1 340px;gap:10px" aria-label="Weakest topics"><h2 class="label">Weakest topics. Fix these</h2>
        ${subs.map((z) => `<div style="display:flex;flex-direction:column;gap:4px"><span class="mono" style="font-size:11px;color:${z.s.color}">${esc(z.s.name.toUpperCase())}</span>
          ${z.w.map((x) => `<div class="line" style="padding:6px 0">${A.gradeRing(x.g)}<span style="flex:1;font-size:15px;min-width:0">${esc(x.t.name)}</span>${A.gradeBar(x.g)}</div>`).join('')}
          <div><button class="btn ghost sm" data-act="gPaper" data-s="${z.s.id}" data-ids="${z.w.map((x) => x.t.id).join(',')}" data-g="next" data-m="50">Fix these: build a paper</button></div></div>`).join('')}
        <p class="note" style="margin:0">Lowest grade first, then lowest rating. The paper is set one grade above the lowest of them, the paper that moves them up.</p></div>` : '';
    return exHtml || weak ? `<section class="row" style="align-items:stretch">${exHtml}${weak}</section>` : '';
  };

  /* ---------- the countdown page ---------- */
  A.routes.countdown = {
    render(q) {
      const list = A.focusExams(), allEx = (A.state.exams || []).filter((e) => daysTo(e.date) >= 0).sort((a, b) => (a.date < b.date ? -1 : 1));
      const e = allEx.find((x) => x.id === q.id) || list[0] || allEx[0];
      if (!e) return `<section class="panel"><h1 class="h1">No exams yet</h1><p class="note">Add an exam or a school test in Telos, then pick its topics here.</p><div><a class="btn" href="#/telos">Telos</a></div></section>`;
      const s = A.subject(e.subjectId), d = daysTo(e.date), rows = examRows(e), all = pct(A.examReadiness(e)), tgt = targetOf(e);
      const tabEx = allEx.filter((x) => x.id === e.id || (x.topicIds || []).length);
      const tabs = tabEx.length > 1 ? `<div style="display:flex;flex-wrap:wrap;gap:8px">${tabEx.map((x) => `<a class="chip ${x.id === e.id ? 'on' : ''}" href="#/countdown?id=${x.id}" style="text-decoration:none">${esc((A.subject(x.subjectId) || { name: '' }).name)} ${esc(x.name)}</a>`).join('')}</div>` : '';
      const ids = e.topicIds || [], groups = {};
      (s ? s.topics : []).forEach((t) => { (groups[t.group || 'Topics'] = groups[t.group || 'Topics'] || []).push(t); });
      const picker = Object.keys(groups).map((g) => `<div style="display:flex;flex-direction:column;gap:6px"><span class="mono muted" style="font-size:11px">${esc(g.toUpperCase())}</span><div style="display:flex;flex-wrap:wrap;gap:6px">${groups[g].map((t) => `<button class="chip ${ids.indexOf(t.id) >= 0 ? 'on' : ''}" data-act="cdTopic" data-e="${e.id}" data-t="${t.id}" aria-pressed="${ids.indexOf(t.id) >= 0}">${esc(t.name)}</button>`).join('')}</div></div>`).join('');
      const fix = rows.slice(0, 3).map((z) => z.id).join(','), every = rows.map((z) => z.id).join(',');
      return `<section><div class="label" style="color:${s ? s.color : 'inherit'}">Countdown. ${esc(s ? s.name : '')}</div><h1 class="h1" style="margin-top:6px">${esc(e.name)}</h1><p class="soft" style="margin-top:8px">${esc(new Date(A.fromKey(e.date)).toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long' }))}. Only the topics on this ${e.test ? 'test' : 'exam'}, least ready first.</p></section>
        ${tabs}
        <section class="row" style="align-items:stretch"><div class="panel col out" style="flex:1 1 260px;gap:6px"><span class="label">To go</span><span class="big" style="font-size:clamp(72px,14vw,140px)">${d}</span><span class="soft">${d === 1 ? 'day' : 'days'}</span></div>
          <div class="panel col" style="flex:2 1 380px;gap:12px"><span class="label">Readiness</span><div style="display:flex;align-items:center;gap:18px;flex-wrap:wrap">${ring(all, true)}<p class="note" style="margin:0;flex:1 1 200px">Your chance of a good mark on each topic at grade ${esc(tgt)}, from its rating, shrunk when the rating is unsure. 100% means you would expect to pass ${/^[AE]/.test(tgt) ? 'an' : 'a'} ${esc(tgt)} paper on it.</p></div>
            <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap"><span class="label">Target</span><div class="seg pseg" role="group" aria-label="Target grade">${['C', 'B', 'A', 'A*'].map((g) => `<button class="${g === tgt ? 'on' : ''}" data-act="cdTarget" data-e="${e.id}" data-v="${g}">${g}</button>`).join('')}</div></div>
            <div style="display:flex;gap:10px;flex-wrap:wrap">${rows.length ? `<button class="btn sm" data-act="gPaper" data-s="${e.subjectId}" data-ids="${fix}" data-g="next" data-m="50">Fix the weakest 3</button><button class="btn ghost sm" data-act="gPaper" data-s="${e.subjectId}" data-ids="${every}" data-g="next" data-m="${e.test ? 50 : 100}">Mock on every topic</button>` : ''}</div></div></section>
        <section class="panel col" aria-label="Topics on this exam"><h2 class="label">${rows.length} ${rows.length === 1 ? 'topic' : 'topics'}</h2>${rows.map((z) => rowHtml(z, e)).join('') || '<p class="note">No topics picked yet. Pick them below.</p>'}</section>
        <details class="panel sm"><summary style="cursor:pointer;min-height:44px;display:flex;align-items:center"><span class="label">Change the topics on this ${e.test ? 'test' : 'exam'}</span></summary><div style="display:flex;flex-direction:column;gap:12px;margin-top:10px">${picker}</div></details>`;
    }
  };
  const exById = (id) => (A.state.exams || []).find((x) => x.id === id);
  A.acts.cdTopic = (el) => {
    const e = exById(el.dataset.e); if (!e) return;
    const ids = e.topicIds = e.topicIds || [], i = ids.indexOf(el.dataset.t);
    if (i >= 0) ids.splice(i, 1); else ids.push(el.dataset.t);
    A.save(); A.render();
  };
  A.acts.cdTarget = (el) => { const e = exById(el.dataset.e); if (!e) return; e.target = el.dataset.v; A.save(); A.render(); };
})();
