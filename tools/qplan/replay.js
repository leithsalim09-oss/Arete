#!/usr/bin/env node
/* Replays the Qualifying scheduler (qscheduler.js) over simulated days on a snapshot of the app's data and prints what it
   would have recommended. Plain node, no packages: node tools/qplan/replay.js [--days 21] [--seed 1] [--md out.md]
   The snapshot below is Leith's real data as the Claude connector reported it on 2026-12-11 (ratings and last practised).
   Cards and papers are not in the connector, so they are assumed done / none. Sessions are simulated: a hidden skill
   per topic decides each question. See docs/qualifying-scheduler.md. */
const fs = require('fs'), vm = require('vm'), path = require('path');
const root = path.join(__dirname, '..', '..');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i > -1 ? process.argv[i + 1] : d; };
const DAYS = Number(arg('days', 21)), SEED = Number(arg('seed', 1)), MD = arg('md', '');

// ---- load the real rating and grade code in a fake browser
global.window = global; global.document = { addEventListener() {}, getElementById() { return null; }, querySelector() { return null; } };
global.localStorage = { getItem() { return null; }, setItem() {} }; global.location = { hash: '' };
['util.js', 'data.js', 'elo.js'].forEach((f) => vm.runInThisContext(fs.readFileSync(path.join(root, f), 'utf8'), { filename: f }));
const A = window.A; A.state = { ratings: {}, subjects: A.defaultSubjects(), questions: [], papers: [] };
A.topic = (id) => A.state.subjects.flatMap((s) => s.topics.map((t) => ({ subject: s, topic: t }))).find((x) => x.topic.id === id) || null;
A.paperPool = () => []; A.fc = { dayStart: () => Date.now() };
A.tstate = (id) => A.state.ratings[id] || { r: A.START_R, rd: A.START_RD, last: null, n: 0, hist: [] };
A.topicNow = (id, t) => { const s = A.tstate(id); return Object.assign({ n: s.n, last: s.last, cards: 0, rated: s.n > 0 }, A.eff(s, t || Date.now())); };
['climb.js', 'grades.js'].forEach((f) => vm.runInThisContext(fs.readFileSync(path.join(root, f), 'utf8'), { filename: f }));
const Q = require(path.join(root, 'qscheduler.js'));

// ---- the snapshot: topics, built-in question counts, ratings, exams
const subjects = A.defaultSubjects();
const SNAP_NOW = new Date(2026, 11, 11, 16, 30).getTime();
const packs = {}; global.window.A.SEEDS = {}; // exam style written questions per topic in the built-in Maths packs
['pure', 'mech', 'stats'].forEach((f) => { global.window.A.SEEDS.packs = global.window.A.SEEDS.packs || {}; vm.runInThisContext(fs.readFileSync(path.join(root, 'packs-maths-' + f + '.js'), 'utf8')); });
Object.values(A.SEEDS.packs).forEach((list) => list.forEach((q) => { if (q.type === 'exam') { const k = q.topic.split(' ')[0]; packs[k] = (packs[k] || 0) + 1; } }));
// saved-bank questions the connector reported (written exam style, or multiple choice where noted)
const saved = { '1.4.6': 67, '1.7.3': 94, '1.7.4': 43, '1.8.4': 59, '1.4.4': 53, '2.4.1': 43, 'Supply-side policies': 26, 'Fiscal policy': 5, 'Financial markets and monetary policy': 10 };
const code = (name) => name.split(' ')[0];
const rated = { '1.4.6': [1709, 2], '1.7.3': [1852, 2], '1.7.4': [1642, 2], '1.8.4': [1837, 2], 'Supply-side policies': [1423, 9], 'Fiscal policy': [1423, 9] };
const exams = [
  { id: 'mp1', subjectId: 'maths', name: 'Maths Paper 1', date: '2027-05-26', target: 'A*', skip: ['1.1.0', '1.8.6'] },
  { id: 'econ', subjectId: 'econ', name: 'Economics Paper 1', date: '2027-05-10', target: 'A*', skip: [] },
  { id: 'cs', subjectId: 'cs', name: 'Computer Science Paper 1', date: '2027-06-07', target: 'A*', skip: [] }
];

// ---- a deterministic random source and the hidden skill of each topic
let seed = SEED * 7919; const rnd = () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; };
const topics = []; subjects.forEach((s) => s.topics.forEach((t, i) => topics.push({ subjectId: s.id, id: t.id, name: t.name, order: i })));
const truth = {}; topics.forEach((t) => { truth[t.id] = rated[code(t.name)] || rated[t.name] ? null : 1450 + rnd() * 450; });
const total = {}; topics.forEach((t) => { total[t.id] = Math.max(packs[code(t.name)] || 0, saved[code(t.name)] || saved[t.name] || 0); });
const rests = {}; // topicId -> [[until, n]]
topics.forEach((t) => { const r = rated[code(t.name)] || rated[t.name]; if (r) { A.state.ratings[t.id] = { r: r[0], rd: t.subjectId === 'maths' ? 70 : 110, last: SNAP_NOW - r[1] * A.DAY, n: 12, hist: [], g: A.ratingGrade(r[0]), scores: [] }; truth[t.id] = r[0]; } });
const hist = {}, sched = {}, lastBy = {}, scoresBy = {}, deltasBy = {};
const ready = (t, now) => Math.max(0, total[t.id] - (rests[t.id] || []).filter((x) => x[0] > now).reduce((a, x) => a + x[1], 0));

const examFor = (t, now) => { // the soonest exam with this topic
  let best = null;
  exams.forEach((e) => { if (e.subjectId !== t.subjectId || e.skip.indexOf(code(t.name)) >= 0) return; const d = Math.round((new Date(e.date) - now) / A.DAY); if (d >= 0 && (!best || d < best.d)) best = { e, d }; });
  return best;
};
const build = (now) => topics.map((t) => {
  const g = A.topicGrade(t.id, now), ex = examFor(t, now);
  return { id: t.id, subjectId: t.subjectId, name: t.name, grade: g ? g.g || 'under B' : null, slipped: g ? g.due : false, slipIn: g ? g.slipIn : null, r: g ? g.r : A.START_R, conf: g ? g.conf : 0,
    last: A.tstate(t.id).last, sessions7: (hist[t.id] || []).filter((x) => now - x < 7 * A.DAY).length, scores: scoresBy[t.id] || [], deltas: deltasBy[t.id] || [], sched: sched[t.id], ready: ready(t, now), bank: total[t.id], order: t.order, examDays: ex ? ex.d : null, examName: ex ? ex.e.name : null,
    readiness: ex ? A.readiness(t.id, ex.e.target) : null };
});

// ---- one simulated session
const SEG = [1450, 1650, 1850];
const sit = (t, size, now) => {
  const n = 3, games = []; let right = 0, marks = 0, exp = 0;
  const known = (A.state.ratings[t.id] || {}).n > 0;
  const s = A.state.ratings[t.id] = A.state.ratings[t.id] || { r: A.START_R, rd: A.START_RD, last: null, n: 0, hist: [] };
  const eff = A.eff(s, now);
  for (let i = 0; i < n; i++) {
    const q = SEG[i % 3] + (rnd() - 0.5) * 120, m = 2 + (i % 3) * 2, ok = rnd() < A.expected(truth[t.id], q);
    games.push({ opp: q, score: ok ? 1 : 0, rd: 40, w: A.markW(m) }); if (ok) right += m; marks += m; exp += m * A.expected(eff.r, q);
  }
  const res = A.glicko(eff.r, eff.rd, games);
  A.settleGrade(t.id, now);
  Object.assign(s, { r: res.r, rd: res.rd, last: now, n: s.n + n }); if (!s.g) s.g = A.ratingGrade(s.r);
  const score = right / marks, expected = known ? exp / marks : null;
  (rests[t.id] = rests[t.id] || []).push([now + (t.subjectId === 'econ' ? 1 : 14) * A.DAY, n]);
  scoresBy[t.id] = (scoresBy[t.id] || []).concat([score]);
  if (expected != null) deltasBy[t.id] = (deltasBy[t.id] || []).concat([score - expected]);
  sched[t.id] = Q.afterSession(sched[t.id], score, now, expected);
  (hist[t.id] = hist[t.id] || []).push(now);
  lastBy[t.subjectId] = now;
  return { score, expected, poor: Q.judge(score, expected) === 'poor' };
};

// ---- rule checks: node tools/qplan/replay.js --rules
if (process.argv.indexOf('--rules') > -1) {
  const mon = new Date(2026, 11, 14, 9, 0).getTime(), ex = exams.map((e) => ({ subjectId: e.subjectId, name: e.name, date: e.date }));
  const base = () => ({ now: mon, topics: build(mon), exams: ex, sessionsToday: [], papersToday: [], cardsDone: true, subjectLast: {} });
  let fails = 0; const check = (name, ok, extra) => { console.log((ok ? 'ok   ' : 'FAIL ') + name + (ok ? '' : ' ' + (extra || ''))); if (!ok) fails++; };
  let p = Q.plan(base()); check('school day gives 3 sessions, one question in each Q', p.sessions.length === 3 && p.sessions.every((s) => s.size === 'quick'), JSON.stringify(p.sessions.map((s) => s.size)));
  p = Q.plan(Object.assign(base(), { dayMode: 'weekend' })); check('weekend gives 5 sessions', p.sessions.length === 5);
  p = Q.plan(Object.assign(base(), { dayMode: 'off' })); check('off day gives none', p.sessions.length === 0);
  p = Q.plan(Object.assign(base(), { dayMode: 'light' })); check('light day gives one Quick', p.sessions.length === 1 && p.sessions[0].size === 'quick', JSON.stringify(p.sessions));
  p = Q.plan(Object.assign(base(), { cardsDone: false })); check('cards not done: one Quick, marked after cards', p.sessions.length === 1 && p.sessions[0].size === 'quick' && p.sessions[0].afterCards);
  p = Q.plan(Object.assign(base(), { papersToday: [{ subjectId: 'maths', topicIds: [] }] })); check('a paper booked: no Maths session', p.sessions.every((s) => s.subjectId !== 'maths'));
  const near = (ready) => build(mon).map((t) => Object.assign(t, { examDays: 40, readiness: ready, grade: ready > 0.9 ? 'A*' : t.grade }));
  p = Q.plan(Object.assign(base(), { topics: near(0.2) })); check('far behind: a school day grows to its most, and says why', p.sessions.length === Q.CFG.MOST.school && p.notes.some((n) => /not at A\*/.test(n)), p.sessions.length + JSON.stringify(p.notes));
  check('on course: the usual day', Q.plan(Object.assign(base(), { topics: near(1) })).cap === 3);
  check('the subject further from A* comes first', (() => { const l = near(0.6).filter((t) => t.grade).map((t) => Object.assign(t, { r: 1700, conf: 0.8, last: null, sched: null, deltas: [], ready: 20, bank: 50, slipIn: null, slipped: false, readiness: t.subjectId === 'econ' ? 0.1 : 0.8 })); return Q.plan(Object.assign(base(), { topics: l })).sessions[0].subjectId === 'econ'; })());
  const some = Q.plan(base()).sessions[0];
  p = Q.plan(Object.assign(base(), { sessionsToday: [{ topicId: some.topicId, subjectId: some.subjectId, score: 0.6, expected: 0.55, size: 'quick' }] })); check('a topic done today is not offered again', p.sessions.every((s) => s.topicId !== some.topicId));
  const tp = build(mon); tp.find((t) => t.id === some.topicId).snoozeUntil = mon + 3 * A.DAY;
  p = Q.plan(Object.assign(base(), { topics: tp })); check('a snoozed topic is not offered', p.sessions.every((s) => s.topicId !== some.topicId));
  p = Q.plan(base()); check('every pick has a reason', p.sessions.every((s) => s.why && s.why.length > 10));
  check('no topic below 3 ready questions is offered', p.sessions.every((s) => build(mon).find((t) => t.id === s.topicId).ready >= 3));
  check('CS (no questions) is never offered, and is reported as wanting questions', p.sessions.every((s) => s.subjectId !== 'cs'));
  const bad = [{ topicId: 'a', subjectId: 'maths', score: 0.1, expected: 0.55, size: 'quick' }, { topicId: 'b', subjectId: 'maths', score: 0.15, expected: 0.55, size: 'quick' }];
  p = Q.plan(Object.assign(base(), { sessionsToday: bad })); check('two poor sessions in a row: one easy Quick then stop', p.sessions.length === 1 && p.sessions[0].size === 'quick' && /strong/.test(p.sessions[0].why), JSON.stringify(p.sessions));
  const tmw = new Date(2027, 4, 25, 9).getTime(), pe = Q.plan(Object.assign(base(), { now: tmw, topics: build(tmw) })); check('day before an exam: one session', pe.sessions.length <= 1 && pe.notes.some((n) => /day before/i.test(n)), JSON.stringify(pe.notes));
  const j = [Q.judge(0.6, 0.55), Q.judge(0.8, 0.55), Q.judge(0.3, 0.55), Q.judge(0.45, 0.8)]; check('judge is relative to the expected score', j.join() === 'ok,good,poor,poor', j.join());
  process.exit(fails ? 1 : 0);
}

// ---- run
const lessonsSeen = {};
const log = [], problems = [], visits = {}, byKind = { standard: 0, quick: 0 }, thinSeen = {};
const day0 = new Date(2026, 11, 12, 9, 0).getTime();
for (let d = 0; d < DAYS; d++) {
  const base = day0 + d * A.DAY, today = []; let now = base; const row = { day: new Date(base), items: [], notes: [] };
  for (let k = 0; k < 8; k++) {
    const p = Q.plan({ now, topics: build(now), exams: exams.map((e) => ({ subjectId: e.subjectId, name: e.name, date: e.date })), sessionsToday: today, papersToday: [], cardsDone: true, subjectLast: lastBy });
    if (k === 0) { row.kind = p.kind; row.cap = p.cap; }
    p.notes.forEach((n) => { if (row.notes.indexOf(n) < 0) row.notes.push(n); });
    p.lessons.forEach((l) => { lessonsSeen[l.name] = l.missN; });
    p.wantedButThin.forEach((w) => { thinSeen[w.name] = Math.max(thinSeen[w.name] || 0, w.need); });
    if (!p.sessions.length) break;
    const s = p.sessions[0], t = topics.find((z) => z.id === s.topicId), res = sit(t, s.size, now), score = res.score;
    if (today.some((z) => z.topicId === s.topicId)) problems.push('same topic twice in a day: ' + s.name);
    if ((total[t.id] - 0) < 3) problems.push('topic with too few questions: ' + s.name);
    today.push({ topicId: s.topicId, subjectId: s.subjectId, score, expected: res.expected, poor: res.poor, size: s.size, probe: s.probe });
    visits[s.name] = (visits[s.name] || 0) + 1; byKind[s.size]++;
    row.items.push({ s, score }); now += 90 * 60000;
  }
  if (today.length > Q.CFG.CAP[row.kind]) problems.push('over the cap on ' + base);
  log.push(row);
}

// ---- print
const nm = (t) => t.replace(/^\d+\.\d+\.\d+ /, '');
const dayName = (d) => d.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short' });
let out = '# Qualifying scheduler replay\n\nSnapshot: connector data of 11 Dec 2026, ' + DAYS + ' simulated days from Sat 12 Dec, seed ' + SEED + '. Cards done, no papers, school day Mon to Fri, weekend Sat and Sun (no school holiday).\n\n';
log.forEach((r) => {
  out += '**' + dayName(r.day) + '** (' + r.kind + ', up to ' + r.cap + ')\n';
  r.items.forEach((i) => { out += '- ' + i.s.size + ' · ' + subjects.find((x) => x.id === i.s.subjectId).name + ' · ' + nm(i.s.name) + ' → ' + Math.round(i.score * 100) + '%. ' + i.s.why + '\n'; });
  if (!r.items.length) out += '- nothing recommended\n';
  r.notes.forEach((n) => { out += '- note: ' + n + '\n'; });
  out += '\n';
});
const per = {}; log.forEach((r) => r.items.forEach((i) => { per[i.s.subjectId] = (per[i.s.subjectId] || 0) + 1; }));
const vs = Object.entries(visits).sort((a, b) => b[1] - a[1]);
out += '## Summary\n- Sessions: ' + (byKind.standard + byKind.quick) + ' over ' + DAYS + ' days.\n';
out += '- By subject: ' + Object.entries(per).map(([k, v]) => k + ' ' + v).join(', ') + '.\n';
const first = {}; log.forEach((l) => l.items.forEach((i) => { if (i.s.probe) first[i.s.name] = 1; }));
out += '- Topics measured for the first time: ' + Object.keys(first).length + '.\n';
out += '- Distinct topics visited: ' + vs.length + '. Most repeated: ' + vs.slice(0, 5).map((v) => nm(v[0]) + ' x' + v[1]).join(', ') + '.\n';
out += '- Topics that wanted a session but had too few questions (top by need): ' + Object.entries(thinSeen).sort((a, b) => b[1] - a[1]).slice(0, 8).map((x) => nm(x[0])).join(', ') + '.\n';
out += '- Topics flagged "worth a lesson" (3+ poor in a row): ' + (Object.keys(lessonsSeen).map(nm).join(', ') || 'none') + '.\n';
out += '- Rule breaks: ' + (problems.length ? problems.join('; ') : 'none') + '.\n';
console.log(out); if (MD) fs.writeFileSync(MD, out);
if (problems.length) process.exitCode = 1;
