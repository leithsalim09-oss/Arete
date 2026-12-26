// Plays every day from 26 Dec 2026 to the last exam in a copy of the app: does what Revise, Today, Qualifying and the paper
// ask for, and checks that nothing stops when a mock or an exam is over. node tools/checks/season.cjs [from to] (about a
// minute; needs Playwright). from and to are days when the app is not opened. The student is made up: only what the app asks for is checked, not grades.
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
const [, , skipA = '', skipB = ''] = process.argv, root = path.join(__dirname, '../..'), LAST = '2027-06-16';
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
const setup = () => {
  A.save = () => true; let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, know = {};
  const answer = (c, now) => { const q = c.queue || 'new', x = rnd(), g = x < 0.07 ? 0 : x < 0.17 ? 1 : x < 0.85 ? 2 : 3; Object.assign(c, A.fc.next(c, g, now, true)); c.reps = (c.reps || 0) + 1; c.sched = now; A.state.revlog.push({ id: A.uid(), c: c.id, t: now, g, q, ms: 25000 }); if (A.state.revlog.length > 4000) A.state.revlog.shift(); };
  const play = (id, qs, source, i) => {
    const t = Date.now(), k = know[id] || 1450, r0 = A.topicNow(id).r, games = qs.map((q) => ({ q, opp: A.qRating(q), w: 1, score: A.clamp(A.expected(k, A.qRating(q)) + (rnd() - 0.5) * 0.5, 0, 1) })), res = A.play(id, games, t), got = games.reduce((a, z) => a + z.score, 0) / games.length;
    A.lapDone(id); games.forEach((z) => A.markQuestion(z.q, r0, z.score)); know[id] = Math.min(2080, k + 25);
    A.state.matches.push({ id: A.uid(), ts: t - 1000 + i, subjectId: A.topic(id).subject.id, topicId: id, n: qs.length, correct: 1, opp: games.reduce((a, z) => a + z.opp, 0) / games.length, before: res.before, after: res.after, source, sessionScore: got, size: 'quick' });
  };
  window.playDay = () => {
    const R = A.revise, F = A.fc, V = A.v4, PC = A.playCards, now = Date.now(), today = R.today(), o = { d: today, q: 0, unrevised: 0 }, list = R.list().slice(), on = (id) => PC.topicOn(A.topic(id).subject.id, id);
    o.rev = {}; o.focus = R.focus(); list.forEach((p) => { o.rev[p.sid] = (o.rev[p.sid] || 0) + p.m; }); o.missed = R.behind().filter((b) => b.missed).map((b) => [b.sid, b.missed]); o.wrong = list.filter((p) => { const e = A.state.exams.find((x) => x.subjectId === p.sid && !x.result && (x.topicIds || []).length && x.date > today && A.daysBetweenKeys(today, x.date) <= 1); return p.again && e && !e.topicIds.includes(p.id); }).length;
    list.forEach((p) => { if (R.done(p)) return; if (R.learntByCards(p.sid) && !p.again) { const by = new Map(F.all().map((c) => [c.id, c])); R.cards(p).forEach((id) => { const c = by.get(id); for (let i = 0; i < 3 && (!i || c.queue !== 'review'); i++) answer(c, now); }); R.list(); } if (!R.done(p)) R.tick(p.id); know[p.id] = Math.min(2050, (know[p.id] || 1450) + 60); });
    o.due = F.counts('').review; const s = { deck: '' }; for (let i = 1; i < 500; i++) { const c = F.pick(s, now + i * 20000); if (!c) break; s.sinceNew = c.queue === 'new' ? 0 : (s.sinceNew || 0) + 1; answer(c, now + i * 20000); }
    for (; o.q < 9; o.q++) { const z = A.qplan.plan(A.qtodayInput()), n = z.sessions[0]; if (!n) { if (!o.q) o.why = z; break; } if (!on(n.topicId)) o.unrevised++; const pool = A.state.questions.filter((q) => q.topicId === n.topicId && A.fmtOf(q) === 'exam' && A.qx.notReady(q) === 0).slice(0, 3); play(n.topicId, pool, 'ranked', o.q); }
    const L = V.legs().find((x) => x.k === 'p'), z = { id: A.uid(), ts: now, marks: 40, got: 30 }; o.paper = L.unseen ? 'unseen:' + L.unseen.id : L.sp ? 'sprint' : L.drill ? L.drill.sid : '';
    if (L.unseen) Object.assign(z, { shape: o.paper, subjectId: L.unseen.sid, title: L.unseen.name, topicIds: [] });
    else if (L.sp) { L.sp.status = 'done'; Object.assign(z, { subjectId: L.sp.subjectId, topicIds: [] }); }
    else if (L.drill) { const l = A.paperPool({ subjectId: L.drill.sid, topicIds: [L.drill.id] }).slice(0, 2); if (l.length) play(L.drill.id, l, 'paper', 20); Object.assign(z, { subjectId: L.drill.sid, topicIds: [L.drill.id] }); }
    if (o.paper) A.state.papers.push(z); A.sprint.sync();
    o.eve = A.state.exams.filter((e) => (e.topicIds || []).length && A.daysBetweenKeys(today, e.date) === 1).map((e) => ({ n: e.subjectId + ' ' + e.name, revise: e.topicIds.filter((id) => !on(id)).length, fresh: F.all().filter((c) => e.topicIds.includes(c.topicId) && c.queue === 'new' && !PC.waiting()(c)).length }));
    return o;
  };
};
(async () => {
  const { chromium } = require('playwright'), srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0), br = await chromium.launch(), log = [];
  try {
    const page = await (await br.newContext({ serviceWorkers: 'block' })).newPage(), errors = [];
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort()); page.on('pageerror', (e) => (/reading 'update'/.test(e.message) ? 0 : errors.push(e.message)));
    await page.clock.setFixedTime(new Date('2026-12-26T10:00:00')); await page.goto('http://localhost:' + srv.address().port + '/'); await page.waitForFunction(() => !!(window.A && A.state && A.revise && A.v4));
    // the real exams: every paper once, on its date, also in a save that already had only the first ones
    const fin = await page.evaluate(() => { const st = A.state; st.exams = st.exams.filter((e) => !e.fin).concat([['maths', '2027-05-27'], ['econ', '2027-05-10'], ['cs', '2027-06-07']].map(([s, d]) => ({ id: 'mine-' + s, subjectId: s, name: 'Paper 1', date: d }))); st.finals27 = 0; A.upgradeFinals(st); A.upgradeFinals(st); return st.exams.filter((e) => e.fin).map((e) => [e.fin, e.id, e.date, e.topicIds.length]); });
    assert.equal(fin.length, 8); assert.equal(new Set(fin.map((f) => f[0])).size, 8); assert.ok(fin.every((f) => f[3] > 5)); assert.equal(fin.find((f) => f[0] === 'maths-1')[1], 'mine-maths'); assert.equal(fin.find((f) => f[0] === 'maths-1')[2], '2027-05-27', 'a date that was already there is kept');
    await page.evaluate(() => { A.state.exams.find((e) => e.fin === 'maths-1').date = '2027-05-26'; }); await page.evaluate(setup);
    for (let t = Date.UTC(2026, 11, 26); ; t += 864e5) { const k = new Date(t).toISOString().slice(0, 10); if (k > LAST) break; if (skipA && k >= skipA && k <= skipB) continue; await page.clock.setFixedTime(new Date(k + 'T10:00:00'));
      if (k === '2027-01-09') await page.evaluate(() => [['maths', 9], ['cs', 4]].forEach(([s, n]) => { A.state.exams.find((e) => e.subjectId === s && e.test && !e.ctg && !e.result && e.date > '2027-01-09').topicIds = A.state.exams.find((e) => e.subjectId === s && e.ctg).topicIds.slice(0, n); })); // the January tests get their topics late
       log.push(await page.evaluate(() => window.playDay())); }
    assert.deepEqual(errors, []);
  } finally { await br.close(); srv.close(); }
  const ends = { econ: '2027-06-07', maths: '2027-06-16', cs: '2027-06-15' }, busy = ['2027-02-09', '2027-02-10', '2027-02-11', '2027-05-10', '2027-05-17', '2027-05-26', '2027-06-07', '2027-06-09', '2027-06-15', '2027-06-16', '2027-01-13', '2027-01-18'];
  // a close exam with weak topics takes over, but no subject goes without for more than a week (Economics before its own exams are far off may wait that long)
  Object.keys(ends).forEach((s) => { let run = 0; log.forEach((o) => { run = o.rev[s] || o.d >= ends[s] ? 0 : run + 1; assert.ok(run <= 7, `${s} has had nothing for ${run} days on ${o.d}`); }); });
  if (process.env.SHOW) log.filter((o) => o.focus).forEach((o) => console.log(o.d, JSON.stringify(o.rev), o.focus.whole.join() || '-', JSON.stringify(o.focus.share), o.focus.close.join(), o.paper, 'due', o.due, 'put off/missed', JSON.stringify(o.missed)));
  log.forEach((o) => {
    if (o.focus && o.focus.whole.length) { assert.ok(Object.keys(o.rev).every((s) => o.focus.close.includes(s)), 'the day before an exam is for it: ' + o.d); assert.ok(o.paper === '' || o.focus.whole.some((s) => o.paper.includes(s)) || o.paper === 'sprint', o.d + ' ' + o.paper); }
    if (!busy.includes(o.d)) Object.keys(ends).forEach((s) => { if (o.d < ends[s] && (!o.focus || o.focus.share[s] > 0.2 || (o.focus.close.includes(s) && !o.focus.whole.length))) assert.ok(o.rev[s] > 0, `${s} has something to revise on ${o.d}`); });
    if (o.d < LAST) { assert.ok(o.paper, 'a paper on ' + o.d); assert.ok(o.q > 0, 'a quali on ' + o.d + (o.why ? JSON.stringify([o.why.notes, o.why.wantedButThin, o.why.skipped.filter((x) => !/^not on/.test(x.why)).map((x) => x.name + ': ' + x.why).join()]) : '')); }
    assert.equal(o.wrong, 0, 'the day before an exam only goes over what is on it: ' + o.d);
    if (!skipA && o.d > '2027-01-10') assert.equal(o.unrevised, 0, 'Qualifying keeps to revised topics: ' + o.d);
    assert.ok(o.due < 320, `${o.due} reviews on ${o.d}`);
    o.eve.forEach((e) => { assert.equal(e.revise, 0, `everything on ${e.n} is revised by ${o.d}`); assert.ok(e.fresh < 8, `${e.fresh} cards on ${e.n} never met`); });
  });
  const un = log.filter((o) => /^unseen/.test(o.paper)), jan = log.filter((o) => o.d < '2027-02-01').map((o) => o.paper);
  assert.equal(new Set(un.map((o) => o.paper)).size, un.length, 'each unseen paper once'); if (!skipA) assert.equal(un.length, 21, 'every unseen paper gets a day');
  ['maths', 'cs', 'econ'].forEach((s) => assert.ok(jan.filter((x) => x === s).length >= 5, 'papers take turns: ' + s));
  console.log(`${log.length} days. Most reviews in a day: ${Math.max(...log.map((o) => o.due))}. Unseen papers: ${un.map((o) => o.d.slice(5) + ' ' + o.paper.slice(7)).join(', ')}`);
  console.log('Season checks passed');
})().catch((e) => { console.error(e); process.exit(1); });
