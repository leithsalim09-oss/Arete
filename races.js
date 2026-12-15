/* Grand Prix: the school tests themselves (plans/school-test-races.md). Any exam with test: true is a Grand Prix.
   Once the test is marked, its result lives on the exam as e.result: { got, outOf, grade (the school's), parts, note, field, bounds, entered }.
   The rivals' marks (field) come from each driver's own subject rating on the grade ladder, read against the test's
   boundaries, with weekend form and exam noise on top. They never look at your rating or your mark, and they are made
   once, when the result is entered, and stored, so the race never changes afterwards.
   Points: 50, 36, 30, 24, 20, 16, 12, 8, 4, 2 for P1 to P10. Your past self does not sit school tests.
   Results Leith sent on 15 Dec 2026 are added once by upgradeRaces (flag races1). To add more, bump the flag and add to RESULTS,
   or enter the mark on the race page (#/race?id=...). */
(function () {
  const A = window.A;
  const esc = A.esc;
  const FLAG = 'races1';
  const DAY = 86400000;
  const PTS = [50, 36, 30, 24, 20, 16, 12, 8, 4, 2];
  // the fallback boundaries, in percent. A* sits at 85 because Leith's 31/40 (77.5%) was an A and 34/40 (85%) an A*.
  const BOUNDS = { 'A*': 85, A: 70, B: 60, C: 50, D: 40, E: 30 };
  const GRADES = ['A*', 'A', 'B', 'C', 'D', 'E'];
  const GP = (A.gp = { PTS, BOUNDS });

  const hash = (s) => { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; };
  const gauss = (rnd) => Math.sqrt(-2 * Math.log(Math.max(1e-9, rnd()))) * Math.cos(2 * Math.PI * rnd());
  const mid = (t) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
  const kd = (k) => mid(A.fromKey(k));

  /* ---------- the results Leith sent (15 Dec 2026) ---------- */
  const RESULTS = [
    { rk: 'econ-ka2b-macro', subjectId: 'econ', name: 'Macro test', date: '2026-12-08', got: 34, outOf: 40, grade: 'A*',
      parts: [{ n: 'Essay', got: 22, of: 25 }, { n: 'Multiple choice', got: 12, of: 15 }], note: 'KA2 overall, Micro and Macro together: 40/50, A* (12 Dec).' },
    { rk: 'maths-dec', subjectId: 'maths', name: 'Maths test', date: '2026-12-10', got: 35, outOf: 40, grade: 'A*',
      parts: [{ n: 'Q1 Product rule with e^x', got: 4, of: 5 }, { n: 'Q2 Geometric series', got: 7, of: 7 }, { n: 'Q3 Normal distribution', got: 4, of: 4 },
        { n: 'Q4 Integration by substitution', got: 7, of: 8 }, { n: 'Q5 Integration by substitution', got: 4, of: 7 }, { n: 'Q6 Binomial expansion', got: 9, of: 9 }], note: 'The December assessment. Sat 10 Dec, marked 15 Dec.' },
    { rk: 'cs-ka2a', subjectId: 'cs', name: 'CS test', date: '2026-12-11', got: 59, outOf: 72, grade: 'A', parts: [] },
    { rk: 'econ-ka2a-micro', subjectId: 'econ', name: 'Micro test', date: '2026-12-15', got: 31, outOf: 40, grade: 'A',
      parts: [{ n: 'Essay', got: 18, of: 25 }, { n: 'Multiple choice', got: 13, of: 15 }], note: 'KA2 overall, Micro and Macro together: 40/50, A* (12 Dec).' }
  ];

  // tests coming up (no result yet). The CS test is on Mon 18 Jan 2027 (Leith, 15 Dec).
  const UPCOMING = [
    { rk: 'cs-jan', subjectId: 'cs', name: 'CS test', date: '2027-01-18', from: '2027-01-18', to: '2027-01-24' },
    // Test 4 on the Maths course schedule. Leith thinks mid January: Wed 13 Jan is a guess until he gives the day
    { rk: 'maths-jan', subjectId: 'maths', name: 'Maths test', date: '2027-01-13', from: '2027-01-11', to: '2027-01-22', guess: true, note: 'Test 4 on the course schedule. The day is a guess (mid January) until you know it: change it in Telos.' }
  ];

  /* ---------- the rivals' marks ---------- */
  // the grade ladder (grades.js) read as percent of the paper: E floor 30%, A floor 70%, A* floor 85%, S 95%
  const LADDER = [[1100, 30], [1250, 40], [1400, 50], [1550, 60], [1700, 70], [1900, 85], [2050, 95]];
  const pctOf = (r) => {
    if (r <= LADDER[0][0]) return Math.max(5, 30 - (LADDER[0][0] - r) / 15);
    for (let i = 1; i < LADDER.length; i++) if (r <= LADDER[i][0]) { const a = LADDER[i - 1], b = LADDER[i]; return a[1] + (r - a[0]) / (b[0] - a[0]) * (b[1] - a[1]); }
    return Math.min(99, 95 + (r - 2050) / 40);
  };
  GP.pctOf = pctOf;
  // one mark per driver, fixed by the race key. Uses only the drivers' own numbers.
  const makeField = (key, sid, outOf) => {
    const rnd = A.rng(hash('gp-' + key));
    return A.DRIVERS.map((d) => {
      let r = A.driverRating(d, sid) + gauss(rnd) * (11 - d.cons) * 18;
      if (d.moods) { const roll = rnd() * 100; if (roll < d.moods.sober) r += 150; else if (roll >= d.moods.sober + d.moods.bored) r -= 350; }
      const pct = pctOf(r) + gauss(rnd) * (1.5 + (10 - d.cons) * 0.7);
      let got = Math.round(pct / 100 * outOf);
      if (got >= outOf && rnd() > 0.35) got = outOf - 1; // full marks is rare
      return { id: d.id, got: A.clamp(got, 2, outOf) };
    });
  };
  GP.makeField = makeField;
  const gradeOf = (got, outOf, b) => { const p = got / outOf * 100; b = b || BOUNDS; for (const g of GRADES) if (p >= b[g] - 1e-9) return g; return 'U'; };
  GP.gradeOf = gradeOf;

  /* ---------- classification and points ---------- */
  const keyOf = (e) => e.rk || e.id;
  GP.all = () => (A.state.exams || []).filter((e) => e.test && e.date);
  GP.done = () => GP.all().filter((e) => e.result).sort((a, b) => (a.date < b.date ? -1 : 1));
  GP.byId = (id) => (A.state.exams || []).find((e) => e.id === id);
  // the finishing order: marks, then a photo finish (a seeded coin flip) on equal marks
  GP.classify = (e) => {
    const res = e.result; if (!res) return [];
    const rows = (res.field || []).map((c) => { const d = A.driverById(c.id); return d ? { id: c.id, name: d.name, team: d.team, got: c.got } : null; }).filter(Boolean);
    rows.push({ id: 'you', name: A.state.name && A.state.name !== 'You' ? A.state.name : 'You', team: 'arete', got: res.got, grade: res.grade });
    rows.forEach((c) => { c.tb = A.rng(hash('pf-' + keyOf(e) + c.id))(); });
    rows.sort((a, b) => b.got - a.got || b.tb - a.tb);
    rows.forEach((c, i) => {
      c.pos = i + 1; c.pts = PTS[i] || 0; c.pct = Math.round(c.got / res.outOf * 100);
      if (!c.grade) c.grade = gradeOf(c.got, res.outOf, res.bounds);
      c.photo = rows.some((o) => o !== c && o.got === c.got);
    });
    return rows;
  };
  // points by car for races run between t0 and t1. A test from before the season start counts in round 1.
  GP.dayOf = (e) => Math.max(kd(e.date), A.season ? A.season.start() : 0);
  GP.pointsIn = (t0, t1) => {
    const out = {};
    GP.done().forEach((e) => { const t = GP.dayOf(e); if (t < t0 || t >= t1) return; GP.classify(e).forEach((c) => { out[c.id] = (out[c.id] || 0) + c.pts; }); });
    return out;
  };
  GP.me = (e) => GP.classify(e).find((c) => c.id === 'you') || null;

  /* ---------- adding results ---------- */
  const setResult = (e, r) => {
    e.result = { got: r.got, outOf: r.outOf, grade: r.grade || '', parts: r.parts || [], note: r.note || '', field: makeField(keyOf(e), e.subjectId, r.outOf), bounds: r.bounds || null, entered: Date.now() };
    e.marks = e.marks || r.outOf;
  };
  A.upgradeRaces = (st) => {
    if (st[FLAG] || !A.DRIVERS) return false;
    st[FLAG] = 1; st.exams = st.exams || [];
    const prev = A.state; A.state = st; // classify and the field only need the roster, but keep A.state pointing at what we change
    RESULTS.forEach((r) => {
      let e = st.exams.find((x) => x.rk === r.rk) || st.exams.find((x) => x.subjectId === r.subjectId && x.date === r.date && !x.result);
      if (!e) { e = { id: A.uid(), subjectId: r.subjectId, name: r.name, date: r.date, test: true, topicIds: [] }; st.exams.push(e); }
      e.test = true; e.rk = r.rk; if (!r.keepName || !e.name) e.name = r.name;
      if (!e.result) setResult(e, r);
    });
    UPCOMING.forEach((u) => {
      if (st.exams.some((x) => x.rk === u.rk || (x.subjectId === u.subjectId && x.test && x.date >= u.from && x.date <= u.to))) return;
      st.exams.push({ id: A.uid(), subjectId: u.subjectId, name: u.name, date: u.date, test: true, rk: u.rk, topicIds: [], note: u.note || '' });
    });
    A.state = prev || st;
    return true;
  };
  // races2 (15 Dec 2026, Leith): plain names (Micro test, Macro test, Maths test, CS test), and the January Maths test (Test 4) added
  A.upgradeRaces2 = (st) => {
    if (st.races2 || !st.races1) return false;
    st.races2 = 1;
    const all = RESULTS.concat(UPCOMING);
    (st.exams || []).forEach((e) => { const r = all.find((x) => x.rk === e.rk); if (!r) return; e.name = r.name; if (e.result && r.note != null) e.result.note = r.note; });
    UPCOMING.forEach((u) => {
      if (st.exams.some((x) => x.rk === u.rk || (x.subjectId === u.subjectId && x.test && x.date >= u.from && x.date <= u.to))) return;
      st.exams.push({ id: A.uid(), subjectId: u.subjectId, name: u.name, date: u.date, test: true, rk: u.rk, topicIds: [], note: u.note || '' });
    });
    return true;
  };

  /* ---------- html ---------- */
  const MN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'], DN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  const fmt = (k) => { const d = new Date(A.fromKey(k)); return DN[d.getDay()] + ' ' + d.getDate() + ' ' + MN[d.getMonth()]; };
  const subj = (id) => A.subject(id) || { name: '', color: 'var(--muted)' };
  const ini = (n) => { const p = n.replace('J. ', '').split(' '); return (p.length > 1 ? p[0][0] + p[1][0] : n.slice(0, 2)).toUpperCase(); };
  const mon = (c) => `<span class="dmon" style="background:${(A.TEAMS[c.team] || ['', '#888'])[1]}">${c.id === 'you' ? 'YOU' : ini(c.name)}</span>`;
  GP.title = (e) => e.name;
  GP.roundOf = (e) => A.season ? A.season.round(GP.dayOf(e) + DAY / 2) : 1;

  // the list of Grand Prix results, for the Drivers page
  GP.listHtml = () => {
    const list = GP.done().slice().reverse(); if (!list.length) return '';
    return `<div class="panel"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label">Grand Prix results. Your school tests</span><span class="mono muted" style="font-size:12px">${list.length} ${list.length === 1 ? 'RACE' : 'RACES'}</span></div>
      ${list.map((e) => { const s = subj(e.subjectId), me = GP.me(e), top = GP.classify(e).slice(0, 3).map((c) => (c.id === 'you' ? 'You' : c.name)).join(', ');
        return `<a class="line" href="#/race?id=${e.id}" style="flex-wrap:wrap;text-decoration:none;color:inherit"><span style="width:10px;height:10px;border-radius:3px;background:${s.color}"></span><span style="flex:1 1 220px">${esc(GP.title(e))}<span class="mono muted" style="display:block;font-size:11px">${esc(fmt(e.date).toUpperCase())} · ROUND ${GP.roundOf(e)} · PODIUM ${esc(top.toUpperCase())}</span></span><span class="num" style="font-size:15px">${e.result.got}/${e.result.outOf}</span><span class="tag2 ${me && me.pts ? 'ok' : ''}">P${me ? me.pos : '-'}${me && me.pts ? ', +' + me.pts : ''}</span></a>`; }).join('')}</div>`;
  };

  const resultHtml = (e) => {
    const res = e.result, rows = GP.classify(e), me = rows.find((c) => c.id === 'you'), s = subj(e.subjectId);
    const b = res.bounds || BOUNDS;
    const table = rows.map((c) => `<tr class="drow ${c.id === 'you' ? 'mine sel' : ''}"><td class="pos">${c.pos}</td><td><div class="who">${mon(c)}<div><b>${esc(c.id === 'you' ? 'You' : c.name)}</b><small>${esc((A.TEAMS[c.team] || [''])[0])}${c.photo ? ' · photo finish' : ''}</small></div></div></td><td class="r num">${c.got}<span class="muted" style="font-size:12px">/${res.outOf}</span></td><td class="r num muted gp-pct">${c.pct}%</td><td class="r"><span class="tag2 ${c.grade === 'A*' ? 'ok' : ''}">${esc(c.grade)}</span></td><td class="r num" style="color:var(--glow2)">${c.pts ? '+' + c.pts : ''}</td></tr>`).join('');
    const parts = (res.parts || []).length ? `<div class="panel"><span class="label">Your marks</span>${res.parts.map((p) => `<div class="line"><span style="flex:1">${esc(p.n)}</span><span class="num" style="font-size:15px">${p.got}/${p.of}</span><span class="tag2 ${p.got === p.of ? 'ok' : p.got / p.of < 0.7 ? 'rust' : ''}" style="min-width:52px;text-align:center">${p.got === p.of ? 'Full' : '-' + (p.of - p.got)}</span></div>`).join('')}${res.note ? `<p class="note" style="margin:0">${esc(res.note)}</p>` : ''}</div>`
      : res.note ? `<div class="panel"><p class="note" style="margin:0">${esc(res.note)}</p></div>` : '';
    const ahead = me && me.pos > 1 ? rows[me.pos - 2] : null;
    return `<section style="display:flex;flex-direction:column;gap:10px"><span class="label" style="color:${s.color}">Grand Prix · ${esc(s.name)} · Round ${GP.roundOf(e)}</span>
        <h1 class="h1">${esc(e.name)}. <em>P${me.pos}.</em></h1>
        <p class="soft" style="margin:0">${esc(fmt(e.date))}. You scored ${res.got}/${res.outOf} (${me.pct}%), ${esc(me.grade || gradeOf(res.got, res.outOf, b))}. ${me.pts ? '+' + me.pts + ' championship points.' : 'Outside the points.'}${ahead ? ' ' + (ahead.got - me.got ? (ahead.got - me.got) + (ahead.got - me.got === 1 ? ' mark' : ' marks') + ' behind ' + esc(ahead.name) + '.' : 'Level on marks with ' + esc(ahead.name) + ', split by a photo finish.') : ' Race winner.'}</p></section>
      <div class="dgrid"><div><div class="panel"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label">Classification</span><span class="mono muted" style="font-size:12px">${rows.length} CARS</span></div>
        <table class="dtab gp-tab"><thead><tr><th>Pos</th><th>Driver</th><th class="r">Mark</th><th class="r gp-pct">%</th><th class="r">Grade</th><th class="r">Pts</th></tr></thead><tbody>${table}</tbody></table>
        <p class="note" style="margin:0;font-size:13px">Rivals' marks come from their own ratings in ${esc(s.name)}, not yours, and were fixed when the result went in. Their grades use ${res.bounds ? 'the school boundaries' : 'estimated boundaries'}: A* ${b['A*']}%, A ${b.A}%, B ${b.B}%, C ${b.C}%. Your grade is the school's.</p></div></div>
        <div class="dside">${parts}<div class="panel"><a class="btn sm ghost" href="#/drivers">Championship</a></div></div></div>`;
  };
  const entryHtml = (e) => {
    const s = subj(e.subjectId), past = kd(e.date) <= mid(Date.now());
    return `<section style="display:flex;flex-direction:column;gap:10px"><span class="label" style="color:${s.color}">Grand Prix · ${esc(s.name)}</span><h1 class="h1">${esc(e.name)}. <em>${past ? 'Awaiting your mark.' : esc(fmt(e.date)) + '.'}</em></h1></section>
      ${past ? `<form class="panel col" data-form="gpMark" style="gap:14px;max-width:560px"><input type="hidden" name="id" value="${e.id}"><div class="fr"><label class="f">Your mark<input name="got" type="number" min="0" required></label><label class="f">Out of<input name="outOf" type="number" min="1" required value="${e.marks || ''}"></label><label class="f">Grade<select name="grade"><option value="">Not given</option>${GRADES.concat(['U']).map((g) => `<option>${g}</option>`).join('')}</select></label></div><div><button class="btn sm" type="submit">Enter result</button></div></form>`
        : `<div class="panel"><p class="note" style="margin:0">${e.note ? esc(e.note) + ' ' : ''}Not raced yet. Enter your mark here once the test is marked.</p><div><a class="btn sm ghost" href="#/countdown?id=${e.id}">Test topics</a></div></div>`}`;
  };
  A.routes.race = {
    render(q) {
      const e = GP.byId(q.id);
      if (!e) return `<section class="panel"><h1 class="h1">No race here</h1><div><a class="btn sm" href="#/drivers">Championship</a></div></section>`;
      return e.result ? resultHtml(e) : entryHtml(e);
    }
  };
  A.forms.gpMark = (f) => {
    const e = GP.byId(f.id.value), got = Number(f.got.value), outOf = Number(f.outOf.value);
    if (!e || !(outOf > 0) || !(got >= 0) || got > outOf) { A.toast('Check the mark'); return; }
    setResult(e, { got, outOf, grade: f.grade.value || gradeOf(got, outOf) });
    A.save(); A.render();
  };
})();
