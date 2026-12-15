/* Sprints: mock papers the app books before every school test (plans/school-test-races.md).
   Booking counts back from the test, from the day the test is first seen:
     21 days or more to go: three sprints, 14, 7 and 3 days before.
     7 to 20 days: two, one halfway and one 3 days before.
     under 7 days: one, two days before the test, or tomorrow if that is sooner (today if the test is tomorrow).
   A sprint is a paper on the test's topics. The last sprint before a test is the full-length dress rehearsal
   (40 marks); earlier ones are half length (20 marks). Sit it on its day or the day after, before the test starts;
   after that it is a DNS (did not start) and the rivals score without you.
   Rivals sit the same questions, marked question by question from their rating (like a Ranked lap). Points go to
   the top eight: 8, 7, 6, 5, 4, 3, 2, 1. Sprints, Qualifying and Grand Prix (school test) results are the championship.
   A normal paper is a race sim: it moves topic ratings and grades and counts as race sim time, but scores no points. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const DAY = 86400000, END = new Date(2027, 4, 9).getTime() + DAY;
  const PTS = [8, 7, 6, 5, 4, 3, 2, 1], HALF = 20, FULL = 40;
  const SP = (A.sprint = { PTS, HALF, FULL });
  const mid = (t) => { const d = new Date(t); d.setHours(0, 0, 0, 0); return d.getTime(); };
  const kd = (k) => mid(A.fromKey(k));
  const hash = (s) => { let h = 0; for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0; return h; };
  const gauss = (rnd) => Math.sqrt(-2 * Math.log(Math.max(1e-9, rnd()))) * Math.cos(2 * Math.PI * rnd());
  const E = (r, q) => 1 / (1 + Math.pow(10, (q - r) / 400));
  const all = () => (A.state.sprints = A.state.sprints || []);
  SP.all = all;
  SP.byId = (id) => all().find((s) => s.id === id);
  const examOf = (s) => (A.state.exams || []).find((e) => e.id === s.examId);

  /* ---------- booking ---------- */
  // days from today, counting from the test backwards
  const offsets = (d) => (d >= 21 ? [d - 14, d - 7, d - 3] : d >= 7 ? [d - Math.round(d / 2), d - 3] : [d <= 1 ? 0 : Math.max(1, d - 2)]);
  const bookFor = (e, now) => {
    const t0 = mid(now), d = Math.round((kd(e.date) - t0) / DAY), offs = offsets(d);
    return offs.map((o, i) => ({ id: A.uid(), examId: e.id, testDate: e.date, subjectId: e.subjectId, day: A.dayKey(t0 + o * DAY + DAY / 2), n: i + 1, of: offs.length,
      full: e.ctg !== 'econ-feb' && i === offs.length - 1, marks: e.ctg === 'econ-feb' ? 40 : i === offs.length - 1 ? FULL : HALF, status: 'booked', booked: now }));
  };
  // books sprints for new tests, rebooks when a test moves, drops booked sprints for deleted tests, and marks missed ones DNS.
  // Returns true when anything changed.
  SP.sync = (now) => {
    now = now || Date.now();
    const list = all(), before = JSON.stringify(list.map((s) => [s.id, s.status, s.day, s.marks, s.full]));
    const exams = (A.state.exams || []).filter((e) => e.test && e.date), ids = new Set(exams.map((e) => e.id));
    A.state.sprints = list.filter((s) => s.status !== 'booked' || (ids.has(s.examId) && (examOf(s) || {}).date === s.testDate));
    exams.forEach((e) => {
      const t = kd(e.date);
      if (t <= mid(now) || t > END) return; // past, today, or after the season
      if (e.ctg === 'econ-feb') {
        for (const s of A.state.sprints.filter(s => s.examId === e.id && s.status === 'booked')) {
          s.full = false; s.marks = 40;
        }
      }
      const mine = A.state.sprints.filter((s) => s.examId === e.id && s.testDate === e.date);
      if (mine.length) return;
      if (A.state.sprints.some((s) => s.examId === e.id && s.status !== 'booked' && s.testDate === e.date)) return;
      A.state.sprints = A.state.sprints.concat(bookFor(e, now));
    });
    A.state.sprints.forEach((s) => {
      if (s.status !== 'booked' || now < SP.closes(s) || A.ui.paper?.sprintId === s.id) return;
      // An unavailable practice set cannot generate a penalty or rival points.
      if (examOf(s)?.ctg === 'econ-feb' && !A.econSprintReady()) s.status = 'unavailable';
      else dns(s);
    });
    A.state.sprints.sort((a, b) => (a.day < b.day ? -1 : a.day > b.day ? 1 : a.n - b.n));
    return JSON.stringify(A.state.sprints.map((s) => [s.id, s.status, s.day, s.marks, s.full])) !== before;
  };
  SP.opens = (s) => kd(s.day);
  SP.closes = (s) => Math.min(kd(s.day) + 2 * DAY, kd(s.testDate));
  SP.isOpen = (s, now) => { now = now || Date.now(); return s.status === 'booked' && now >= SP.opens(s) && now < SP.closes(s); };
  SP.upcoming = (now) => { now = now || Date.now(); return all().filter((s) => s.status === 'booked' && now < SP.closes(s)); };
  SP.next = (now) => SP.upcoming(now)[0] || null;

  /* ---------- the rivals' marks ---------- */
  const userR = (sid) => { const r = A.subjectRating ? A.subjectRating(A.subject(sid)) : null; return r == null ? 1500 : r; };
  // qs: [{id, r, marks}]. Every car sits every question; the result is fixed by the sprint's id.
  const field = (s, qs, limit) => {
    const me = userR(s.subjectId), wk = A.rollWeekend(s.subjectId, me, 'sprint-' + s.id);
    // the field is matched to you: the rivals spread around your own rating (their order and form kept), so a sprint
    // is won by beating your level on the day, not lost before the start to Gauss's 2000 rating
    const ai = wk.cars.filter((c) => c.id !== 'ghost'), mean = ai.reduce((a, c) => a + c.r, 0) / ai.length;
    return wk.cars.map((c) => {
      const rnd = A.rng(hash(s.id + c.id)), base = c.id === 'ghost' ? c.r : me + 40 + (c.r - mean) * 0.6; let got = 0;
      qs.forEach((q) => {
        const r = base + gauss(rnd) * (11 - c.cons) * 10, e = E(r, q.r);
        const miss = q.marks * Math.pow(1 - e, 1.3), whole = Math.floor(miss);
        got += q.marks - Math.min(q.marks, whole + (rnd() < miss - whole ? 1 : 0));
      });
      return { id: c.id, name: c.name, team: c.team, got, t: Math.round(limit * (0.72 + 0.3 * rnd())) };
    });
  };
  const classify = (s, cars) => {
    cars.sort((a, b) => b.got - a.got || a.t - b.t);
    cars.forEach((c, i) => { c.pos = i + 1; c.pts = PTS[i] || 0; });
    s.result = cars.map((c) => ({ id: c.id, name: c.name, team: c.team, got: c.got, t: c.t, pos: c.pos, pts: c.pts }));
  };
  // missed: the rivals sit a standard paper of the planned length and score without you
  const dns = (s) => {
    const qs = []; for (let i = 0; i < s.marks / 5; i++) qs.push({ id: 'q' + i, r: 1550, marks: 5 });
    classify(s, field(s, qs, s.marks * 75000));
    s.status = 'dns'; s.pos = 0; s.pts = 0; s.settled = Date.now();
  };
  // called by Papers when a sprint paper is handed in
  SP.finish = (id, paper) => {
    const s = SP.byId(id); if (!s || s.status === 'done') return;
    const qs = (paper.qres || []).map((x) => ({ id: x.id, r: x.r, marks: x.marks }));
    const cars = field(s, qs, paper.limit || s.marks * 75000);
    cars.push({ id: 'you', name: 'You', team: 'arete', got: paper.got, t: paper.time });
    classify(s, cars);
    const me = s.result.find((c) => c.id === 'you');
    Object.assign(s, { status: 'done', paperId: paper.id, got: paper.got, outOf: paper.marks, pos: me.pos, pts: me.pts, settled: Date.now() });
  };
  // points per car from sprints that finished between t0 and t1 (by the sprint's booked day)
  SP.pointsIn = (t0, t1) => {
    const out = {};
    all().forEach((s) => { if (!s.result) return; const t = kd(s.day); if (t < t0 || t >= t1) return; s.result.forEach((c) => { out[c.id] = (out[c.id] || 0) + c.pts; }); });
    return out;
  };

  /* ---------- starting one ---------- */
  A.acts.spSit = (el) => {
    const s = SP.byId(el.dataset.id), e = s && examOf(s);
    if (!s || !e) { A.toast('That sprint is gone'); return; }
    if (!SP.isOpen(s)) { A.toast(s.status === 'booked' ? 'Opens ' + fmt(SP.opens(s)) : 'Sprint closed'); return; }
    if (e.ctg === 'econ-feb') { location.hash = '#/papers/econ?sprint=' + s.id; return; }
    if (!(e.topicIds || []).length) { A.toast('Pick the test topics first'); location.hash = '#/countdown?id=' + e.id; return; }
    if (A.ui.paper && A.ui.paper.phase && !confirm('A paper is already running. Throw it away and start the sprint?')) return;
    const plan = A.paperPlan({ subjectId: s.subjectId, topicIds: e.topicIds, sub: '', source: '', marks: s.marks, grade: 'any' });
    if (!plan.qs.length) { A.toast('No questions on these topics yet'); return; }
    A.startPaper(plan, { subjectId: s.subjectId, topicIds: e.topicIds.slice(), grade: 'any', sprintId: s.id });
  };

  /* ---------- html ---------- */
  const DN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'], MN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const fmt = (t) => { const d = new Date(t); return DN[d.getDay()] + ' ' + d.getDate() + ' ' + MN[d.getMonth()]; };
  SP.fmt = fmt;
  const when = (s, now) => {
    const t = SP.opens(s), d = Math.round((t - mid(now)) / DAY);
    return d === 0 ? 'Today' : d === 1 ? 'Tomorrow' : d === -1 ? 'Yesterday' : fmt(t);
  };
  SP.title = (s) => { const e = examOf(s); return 'Sprint' + (s.of > 1 ? ' ' + s.n + ' of ' + s.of : '') + (e ? '. ' + e.name : ''); };
  // the panel on the pit wall: the next sprint, with a button when it is open
  SP.panelHtml = () => {
    const now = Date.now(), s = SP.next(now);
    if (!s) {
      const anyTest = (A.state.exams || []).some((e) => e.test && e.date && kd(e.date) > mid(now));
      return `<div class="panel sm cal-next"><span class="label">Next sprint</span><span class="h3">None booked.</span><p class="note" style="margin:0">${anyTest ? 'Every sprint before your next test is done.' : 'Add a school test and the app books up to three sprints before it.'}</p>${anyTest ? '' : '<div><a class="btn sm" href="#/telos">Add a school test</a></div>'}</div>`;
    }
    const e = examOf(s), sub = A.subject(s.subjectId) || { name: '', color: 'var(--muted)' }, open = SP.isOpen(s, now);
    const mins = e?.ctg === 'econ-feb' ? 75 : Math.ceil(s.marks * ((A.PAPER_PACE || {})[s.subjectId] || 1.2) * (1 + (Number((A.state.prefs || {}).extra) || 0) / 100));
    const topics = e && (e.topicIds || []).length ? A.topicsLabel(s.subjectId, e.topicIds) : 'Topics not picked yet';
    return `<div class="panel sm cal-next sp-next"><div style="display:flex;justify-content:space-between;align-items:center"><span class="label" style="color:${sub.color}">Next sprint · ${esc(sub.name)}</span><span class="label" style="color:var(--glow2)">${esc(when(s, now))}</span></div>
      <span class="h3" style="font-size:30px">${esc(SP.title(s))}</span>
      <span class="mono soft" style="font-size:12.5px">${esc(fmt(SP.opens(s)))} · ${s.marks} marks · about ${mins} min${s.full ? ' · full length' : ''}</span>
      <p class="note" style="margin:0;font-size:13.5px">${esc(topics)}. Sit it ${esc(when(s, now).toLowerCase() === 'today' ? 'today' : 'on ' + fmt(SP.opens(s)))} or the day after.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap">${open ? `<button class="btn sm" data-act="spSit" data-id="${s.id}">Sit the sprint</button>` : `<button class="btn sm ghost" disabled>Opens ${esc(when(s, now).toLowerCase() === 'tomorrow' ? 'tomorrow' : fmt(SP.opens(s)))}</button>`}${e ? `<a class="btn sm ghost" href="#/countdown?id=${e.id}">Test topics</a>` : ''}</div></div>`;
  };
  // the classification under a sprint paper's result
  SP.resultHtml = (paper) => {
    const s = SP.byId(paper.sprintId); if (!s || !s.result) return '';
    const me = s.result.find((c) => c.id === 'you'), show = s.result.filter((c) => c.pos <= 10 || c.id === 'you');
    return `<section class="panel col"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><h2 class="label">${esc(SP.title(s))}. Classification</h2><span class="mono muted" style="font-size:12px">${me ? 'P' + me.pos + (me.pts ? '. +' + me.pts + ' POINTS' : '. NO POINTS') : ''}</span></div>
      ${show.map((c) => `<div class="line" style="${c.id === 'you' ? 'color:var(--glow2)' : ''}"><span class="mono" style="width:34px">P${c.pos}</span><span style="flex:1">${esc(c.id === 'you' ? 'You' : c.name)}</span><span class="num" style="font-size:15px">${c.got}/${paper.marks}</span><span class="mono muted" style="font-size:12px;width:52px;text-align:right">${Math.round(c.t / 60000)} min</span><span class="mono" style="width:34px;text-align:right">${c.pts ? '+' + c.pts : ''}</span></div>`).join('')}
      </section>`;
  };
  // the sprints of one round, for the Drivers page
  SP.roundHtml = (n) => {
    const w = A.season.window(n), list = all().filter((s) => { const t = kd(s.day); return t >= w[0] && t < w[1]; });
    if (!list.length) return '';
    const now = Date.now();
    return `<div class="panel"><div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px"><span class="label">This round's sprints</span><span class="mono muted" style="font-size:12px">ROUND ${n}</span></div>
      ${list.map((s) => { const sub = A.subject(s.subjectId) || { color: 'var(--muted)', name: '' }, top = s.result ? s.result.slice(0, 3).map((c) => (c.id === 'you' ? 'You' : c.name)).join(', ') : '';
        const res = s.status === 'unavailable' ? 'No paper available' : s.status === 'pending' ? 'Pending marking' : s.status === 'sitting' ? 'In progress' : s.status === 'done' ? 'P' + s.pos + (s.pts ? ', +' + s.pts : '') : s.status === 'dns' ? 'DNS' : SP.isOpen(s, now) ? 'Open now' : fmt(SP.opens(s));
        return `<div class="line" style="flex-wrap:wrap"><span style="width:10px;height:10px;border-radius:3px;background:${sub.color}"></span><span style="flex:1 1 220px">${esc(SP.title(s))}<span class="mono muted" style="display:block;font-size:11px">${esc(sub.name.toUpperCase())} · ${s.marks} MARKS${top ? ' · PODIUM ' + esc(top.toUpperCase()) : ''}</span></span><span class="num" style="font-size:15px">${s.status === 'done' ? s.got + '/' + s.outOf : ''}</span><span class="tag2 ${s.status === 'done' ? 'ok' : s.status === 'dns' ? 'rust' : ''}">${esc(res)}</span></div>`; }).join('')}</div>`;
  };
})();
