// Does the daily revision plan do what docs/revise.md says? node tools/checks/revise.cjs   (the second half needs Playwright)
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
const R = require('../../revise.js');
const T = (id, left, value = 1, first) => ({ id, left, value, first });
const mock = (date, ids, big = true) => ({ id: date, name: 'Mock', date, big, ids });
const add = (k, n) => new Date(Date.parse(k) + n * 864e5).toISOString().slice(0, 10);
{
  // nothing to revise, a test today, and topics that are on no exam
  assert.deepEqual(R.pick({ sid: 'econ', today: '2027-01-11', exams: [], topics: [T('a', 60)] }), []);
  assert.deepEqual(R.pick({ sid: 'econ', today: '2027-01-11', exams: [mock('2027-01-11', ['a'])], topics: [T('a', 60)] }), []);
  // the soonest test comes before a more valuable topic, and a started topic before a new one
  const ex = [mock('2027-02-09', ['a', 'b', 'c']), mock('2027-01-20', ['c'], false)];
  assert.equal(R.pick({ sid: 'econ', today: '2027-01-11', exams: ex, topics: [T('a', 60, 9), T('c', 60, 1)] })[0].id, 'c');
  assert.equal(R.pick({ sid: 'econ', today: '2027-01-11', exams: ex, topics: [T('a', 60, 9), T('b', 60, 1, true)] })[0].id, 'b');
  // small topics share a day, a big one is cut up, and a rushed day has several
  const small = R.pick({ sid: 'maths', today: '2027-01-11', exams: [mock('2027-01-19', ['a', 'b', 'c', 'd', 'e', 'f'], false)], topics: 'abcdef'.split('').map((i) => T(i, 20)) });
  assert.ok(small.length > 1 && small.every((p) => p.all));
  const big = R.pick({ sid: 'econ', today: '2027-01-11', exams: [mock('2027-02-09', ['a'])], topics: [T('a', 150)] });
  assert.equal(big.length, 1); assert.equal(big[0].all, false); assert.ok(big[0].m >= R.CFG.LEAST);
  const ids = 'abcdefgh'.split(''), rush = R.pick({ sid: 'maths', today: '2027-01-11', exams: [mock('2027-01-12', ids, false)], topics: ids.map((i) => T(i, 60)) });
  assert.equal(rush.length, 8, 'the day before a test gets everything that is left');
  assert.ok(rush.every((p) => p.all));
}
{
  // bigger topics come back more often, and not when they are already known
  assert.deepEqual([21, 45, 60, 130].map(R.visits), [0, 1, 2, 3]);
  const t = { size: 60, n: 0, days: 4, ready: 0, rated: false };
  assert.equal(R.due(t), 0); assert.equal(R.due({ ...t, days: 3 }), -1); assert.equal(R.due({ ...t, n: 1, days: 8 }), -1); assert.equal(R.due({ ...t, n: 1, days: 11 }), 2);
  assert.equal(R.due({ ...t, n: 2, days: 60 }), -1, 'looked at enough, and no questions done to say otherwise'); assert.equal(R.due({ ...t, size: 21, days: 60 }), -1, 'a small topic stays done');
  assert.equal(R.due({ ...t, rated: true, ready: 0.9 }), -1); assert.equal(R.due({ ...t, n: 2, days: 8, rated: true, ready: 0.3 }), 1, 'a weak one still returns');
  assert.equal(R.due({ ...t, n: 2, days: 14, rated: true, ready: 0.7 }), 0, 'short of an A* it keeps coming back');
  assert.deepEqual(R.weakest([{ id: 'a', ready: 0.6, days: 9 }, { id: 'b', ready: 0.2, days: 4 }, { id: 'c', ready: 0, days: 1 }]).map((x) => x.id), ['b', 'a']);
  // one on a school day, two on a full day, never two of a subject, and a subject with nothing new left gets its own
  const b = (id, sid, n = 0, late = 0, i = 0) => ({ id, sid, n, late, i }), l = [b('a', 'maths', 1, 4), b('b', 'econ'), b('c', 'cs', 0, 3), b('d', 'cs', 0, 1)], go = (d, free = [], has = {}) => R.backs(l, d, free, has).map((x) => x.id).join('');
  assert.equal(go('2027-01-11'), 'c'); assert.equal(go('2027-01-16'), 'cb'); assert.equal(go('2027-01-11', ['cs']), 'cb'); assert.equal(go('2027-01-11', [], { econ: 1 }), '');
  assert.equal(R.backs([b('a', 'maths', 0, 6), b('b', 'econ')], '2027-01-11', [], {}).length, 2, 'a pile of them clears faster');
}
{
  // behind: measured against the plan made on the first day, so a missed week still shows after it is spread out again
  const plan = { from: '2027-01-11', days: 14, left: 540 }; // 18 school days' worth, so 30 minutes each
  assert.equal(R.behindBy(plan, 540, '2027-01-11'), 0); assert.equal(R.behindBy(plan, 510, '2027-01-12'), 0); assert.equal(R.behindBy(plan, 540, '2027-01-12'), 0, 'one school day is not behind');
  assert.equal(R.behindBy(plan, 540, '2027-01-18'), 270); assert.equal(R.behindBy(plan, 200, '2027-01-18'), 0, 'ahead');
  // a subject that is behind does its normal pace and a share of what it missed. One that is not stays as it was
  const sub = (sid, quota, behind, left, days) => ({ sid, quota, rate: 30, behind, must: [left, days] });
  assert.deepEqual(R.share([sub('maths', 30, 0, 500, 25), sub('econ', 35, 140, 600, 25)], '2027-01-18').quota, [30, 50]);
  // far behind, the day stays one that can be finished, and it says when not everything fits
  const far = R.share([sub('maths', 200, 1000, 1500, 23), sub('econ', 150, 800, 900, 22), sub('cs', 80, 500, 600, 24)], '2027-01-18'); assert.ok(far.fits && far.quota.reduce((a, b) => a + b, 0) <= 155.1);
  const lost = R.share([sub('maths', 300, 1500, 1700, 5), sub('econ', 250, 900, 900, 4)], '2027-02-04'); assert.ok(!lost.fits && lost.quota.reduce((a, b) => a + b, 0) <= 155.1 && lost.quota[1] > 0);
}
// follow the plan every day: every topic is finished by its date, and days stay sensible
for (const [sid, ids, size] of [['maths', 58, 32], ['econ', 12, 103], ['cs', 7, 110]]) {
  let topics = Array.from({ length: ids }, (_, i) => T('t' + i, size * (0.5 + (i % 5) / 4), ids - i)), day = '2026-12-25', most = 0; const exam = mock('2027-02-09', topics.map((t) => t.id)), start = topics.length;
  while (topics.length && day < exam.date) {
    const p = R.pick({ sid, today: day, exams: [exam], topics }); assert.ok(p.length >= 1, sid + ' has something every day'); most = Math.max(most, p.reduce((a, x) => a + x.m, 0));
    p.forEach((x) => { const t = topics.find((z) => z.id === x.id); if (x.all) topics = topics.filter((z) => z !== t); else { t.left -= x.m; t.first = true; } }); day = add(day, 1);
  }
  console.log(`${sid}: ${start} topics done by ${day}, longest day ${most} min`);
  assert.equal(topics.length, 0); assert.ok(day <= add(exam.date, -R.CFG.READY_BY[sid] + 1), sid + ' late: ' + day); assert.ok(most < 200);
}
(async () => {
  const { chromium } = require('playwright'), root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0);
  const br = await chromium.launch();
  try {
    const page = await (await br.newContext({ serviceWorkers: 'block' })).newPage(), errors = [];
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort());
    page.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack)));
    // new cards are more work, not missed days: a plan from before the definition cards, as saved then (no sizes), is not behind when they come
    await page.clock.setFixedTime(new Date('2026-12-25T18:00:00'));
    await page.goto('http://localhost:' + srv.address().port + '/#/revise'); await page.waitForFunction(() => !!(window.A && A.state && A.revise));
    const old = await page.evaluate(() => {
      const R = A.revise, F = A.fc, all = F.topicCards, e = A.state.exams.find((x) => x.ctg === 'econ-feb'); A.state.revise = null;
      F.topicCards = (id) => all(id).filter((c) => !/^ec-word-/.test(c.pid)); R.list(); const none = R.behind().length; F.topicCards = all;
      Object.values(A.state.revise.plan).forEach((p) => { delete p.size; }); const b = R.behind(); A.render(); return { none, b: b.map((x) => [x.sid, x.m, x.missed, x.added]), says: [...document.querySelectorAll('.rvl')].map((x) => x.textContent), e: e.name };
    });
    console.log(JSON.stringify(old)); assert.equal(old.none, 0); assert.equal(old.b.length, 1); assert.ok(old.b[0][0] === 'econ' && old.b[0][1] > 400 && old.b[0][2] === 0 && old.b[0][3] === old.b[0][1], 'new cards are not missed days');
    assert.ok(old.says.length === 1 && /^You’re not behind\. New cards add about 8 h/.test(old.says[0]), old.says[0]);
    // ... the days are still made bigger for them, and days missed after that are behind, at the old sizes
    await page.clock.setFixedTime(new Date('2026-12-26T10:00:00'));
    const next = await page.evaluate(() => { const R = A.revise, sum = () => R.list().filter((p) => p.sid === 'econ').reduce((a, p) => a + p.m, 0), was = JSON.stringify(A.state.revise), big = sum(); A.state.revise = null; const even = sum(); A.state.revise = JSON.parse(was); return { big, even }; });
    await page.clock.setFixedTime(new Date('2027-01-01T10:00:00'));
    const missed = await page.evaluate(() => { A.revise.list(); const b = A.revise.behind().find((x) => x.sid === 'econ'); A.render(); return { m: b.m, missed: b.missed, added: b.added, says: [...document.querySelectorAll('.rvs.econ .rvl')].map((x) => x.textContent)[0] }; });
    console.log(JSON.stringify({ next, missed })); assert.ok(next.big > next.even); assert.ok(missed.missed > 200 && missed.added > 400 && missed.missed + missed.added === missed.m); assert.ok(/^You’re about .* behind for your .*new cards add about/.test(missed.says));
    await page.clock.setFixedTime(new Date('2026-12-28T10:00:00')); await page.evaluate(() => { A.state.revise = null; });
    const o = await page.evaluate(() => {
      const R = A.revise, F = A.fc, PC = A.playCards, o = {}, by = (l) => l.map((p) => p.id), MOD = 'm-1-2-6-graphs-of-functions', now = Date.now();
      const today = () => new Set(F.all().filter((c) => !PC.held(c)).map((c) => c.topicId));
      o.start = [...today()];
      // a review that is due in a topic that is not revised stays out, with its progress
      const c = F.topicCards('c-networks')[0]; Object.assign(c, { queue: 'review', ivl: 9, due: now - 864e5, reps: 3 }); o.held = [F.counts('').review, A.dueCards().length, c.ivl];
      A.state.revise = null; o.first = by(R.list()); o.same = by(R.list()); o.subs = [...new Set(R.list().map((p) => p.sid))].sort();
      // Comp Sci: today's cards are the one due, then new ones; in a session of their own
      const cs = R.list().find((p) => p.sid === 'cs'); o.cs = [cs.all, R.cards(cs).length, F.topicCards(cs.id).length];
      // ticking: a part comes first again tomorrow, a whole topic joins Today, and both can be taken back
      o.part = R.tick(cs.id); o.inToday = PC.topicOn('cs', cs.id); o.back = R.tick(cs.id); o.worked = A.state.revise.worked[cs.id]; R.tick(cs.id);
      const m = R.list().find((p) => p.sid === 'maths'); o.whole = [m.all, R.tick(m.id), PC.topicOn('maths', m.id), today().has(m.id)]; o.undo = [R.tick(m.id), PC.topicOn('maths', m.id)]; R.tick(m.id);
      const e = R.list().find((p) => p.sid === 'econ').id; R.notToday(e); o.swap = [by(R.list()).includes(e), R.list().filter((p) => p.sid === 'econ').length];
      const n = R.list().length; R.more('econ'); o.more = R.list().length - n; o.after = R.after('econ', 9).some((t) => by(R.list()).includes(t.id) || t.id === e);
      // a test with its topics picked goes to the front the same day, and the morning's ticks stay
      const jan = A.state.exams.find((x) => x.subjectId === 'maths' && x.test && !x.result && !x.ctg); o.blank = (R.blank('maths') || {}).id === jan.id;
      jan.topicIds = ['m-1-4-2-sigma-notation', 'm-1-3-0-straight-lines']; o.test = R.list().filter((p) => p.sid === 'maths').map((p) => p.id); o.keep = by(R.list()).includes(m.id); o.gone = !R.blank('maths');
      return Object.assign(o, { MOD, cs: o.cs, csId: cs.id, m: m.id });
    });
    await page.clock.setFixedTime(new Date('2026-12-29T10:00:00'));
    const p = await page.evaluate((id) => {
      const R = A.revise, F = A.fc, l = R.list(), cs = l.find((x) => x.sid === 'cs'), o = { cs: cs.id, days: A.state.revise.day };
      // every card met: the topic is revised without a tick
      F.topicCards(id).forEach((c) => { if (c.queue === 'new') Object.assign(c, { queue: 'review', ivl: 4, due: Date.now() + 3 * 864e5, reps: 1 }); }); R.list(); o.auto = A.playCards.topicOn('cs', id);
      // a switch somebody set by hand wins over all of it
      A.playCards.setTopic('m-1-2-6-graphs-of-functions', false); o.off = A.playCards.topicOn('maths', 'm-1-2-6-graphs-of-functions');
      A.render(); o.page = document.querySelectorAll('#v-revise .rvs').length; location.hash = '#/'; return o;
    }, o.csId);
    await page.waitForSelector('.wN li');
    // two weeks without opening it: every subject says it is behind, the list is bigger, and nothing far off is on it
    await page.clock.setFixedTime(new Date('2027-01-12T10:00:00'));
    const gone = await page.evaluate(() => { const R = A.revise, l = R.list(), mock = new Set(A.state.exams.filter((e) => e.ctg).flatMap((e) => e.topicIds)); A.render(); location.hash = '#/revise'; return { b: R.behind().map((x) => [x.sid, x.m, x.days, x.missed]), m: l.reduce((a, p) => a + p.m, 0), off: l.filter((p) => !mock.has(p.id)).length }; });
    await page.waitForSelector('.rvl'); gone.says = await page.locator('.rvl').first().textContent();
    assert.ok(gone.b.length >= 2 && gone.b.every((x) => x[1] > 30 && x[2] >= 1 && x[3] >= 0.9 * x[1]) && gone.m <= 230 && !gone.off); assert.ok(/behind for your/.test(gone.says)); console.log(JSON.stringify(gone));
    await page.clock.setFixedTime(new Date('2026-12-29T10:00:00'));
    // every Comp Sci mock topic revised a month early: still something each day, and nothing that is not on the mock until it is over
    await page.clock.setFixedTime(new Date('2027-01-20T10:00:00'));
    const keep = await page.evaluate(() => { const was = JSON.stringify([A.state.cardTopics, A.state.revise]), e = A.state.exams.find((x) => x.ctg === 'cs-mock'); if (!A.state.exams.some((x) => x.id === 'final')) A.state.exams.push({ id: 'final', subjectId: 'cs', name: 'Paper 1', date: '2027-06-07', topicIds: [] }); e.topicIds.forEach((id) => { A.playCards.setTopic(id, true); A.state.cardTopics[id].t = Date.now() - 3 * 864e5; }); A.state.revise = null; window.__was = was; const l = A.revise.list().filter((p) => p.sid === 'cs'); return { n: l.length, on: l.every((p) => e.topicIds.includes(p.id)), next: A.revise.after('cs', 9).every((t) => e.topicIds.includes(t.id)), more: A.revise.more('cs') && A.revise.list().filter((p) => p.sid === 'cs').every((p) => e.topicIds.includes(p.id)), got: (A.revise.covered('cs') || {}).id === e.id }; });
    assert.deepEqual(keep, { n: 1, on: true, next: true, more: true, got: true });
    await page.clock.setFixedTime(new Date('2027-02-12T10:00:00'));
    assert.ok(await page.evaluate(() => { const e = A.state.exams.find((x) => x.ctg === 'cs-mock'), l = A.revise.list().filter((p) => p.sid === 'cs'); return l.some((p) => !e.topicIds.includes(p.id)); }), 'after the mock the rest of the subject comes');
    await page.evaluate(() => { [A.state.cardTopics, A.state.revise] = JSON.parse(window.__was); A.state.exams = A.state.exams.filter((x) => x.id !== 'final'); });
    await page.clock.setFixedTime(new Date('2026-12-29T10:00:00'));
    // a big topic finished today is back in four days, does not touch the switch, and its tick can be taken back
    const big = await page.evaluate(() => { const R = A.revise, id = A.subject('econ').topics.find((t) => t.name === 'Market failure').id; A.playCards.setTopic(id, true); return { id, t: A.playCards.revisedAt(id), soon: R.backIn(id) }; });
    await page.clock.setFixedTime(new Date('2027-01-02T10:00:00'));
    const back = await page.evaluate(({ id }) => {
      const R = A.revise, PC = A.playCards, p = R.list().find((x) => x.id === id), o = { again: p && p.again, why: p && p.why, m: p && p.m, was: PC.revisedAt(id) };
      R.tick(id); o.n = A.state.revise.back[id]; o.moved = PC.revisedAt(id) > o.was; o.next = R.backIn(id); R.tick(id); o.undo = [A.state.revise.back[id], PC.revisedAt(id) === o.was, PC.topicOn('econ', id)]; return o;
    }, big);
    assert.equal(big.soon, 4); assert.deepEqual([back.again, back.n, back.moved, back.next], [1, 1, true, 9]); assert.ok(/look 2 of 4/.test(back.why) && back.m >= 20 && back.m <= 40); assert.deepEqual(back.undo, [0, true, true]);
    console.log(JSON.stringify({ o, p, back }, null, 1));
    assert.deepEqual(o.start.filter(Boolean), [o.MOD]); assert.deepEqual(o.held, [0, 0, 9]); assert.deepEqual(o.first, o.same); assert.deepEqual(o.subs, ['cs', 'econ', 'maths']);
    assert.ok(!o.first.includes(o.MOD)); assert.ok(o.cs[1] > 5 && o.cs[1] < o.cs[2]);
    assert.deepEqual([o.part, o.inToday, o.back, o.worked], ['part', false, 'open', 0]); assert.deepEqual(o.whole, [true, 'on', true, true]); assert.deepEqual(o.undo, ['open', false]);
    assert.deepEqual(o.swap, [false, 1]); assert.equal(o.more, 1); assert.equal(o.after, false);
    assert.ok(o.blank && o.gone && o.keep); assert.ok(o.test.some((x) => /sigma|straight/.test(x)));
    assert.equal(p.cs, o.csId, 'an unfinished topic carries on'); assert.equal(p.days, '2026-12-29'); assert.equal(p.auto, true); assert.equal(p.off, false); assert.equal(p.page, 3);
    // what was not done comes first until it is, in every subject. One you added yourself does not, and new cards are not work you missed
    const setDay = (d) => page.clock.setFixedTime(new Date(d + 'T10:00:00'));
    await setDay('2027-01-04');
    const miss = await page.evaluate(() => {
      const R = A.revise, w = (window.__m = {}); A.state.revise = null; A.state.cardTopics = {};
      const of = (s) => R.list().filter((p) => p.sid === s && !p.again).map((p) => p.id);
      w.left = ['maths', 'econ', 'cs'].map((s) => of(s)[0]);                                  // left undone
      R.more('econ'); w.added = R.list().find((p) => p.added).id; R.notToday(w.added); w.swap = R.list().find((p) => p.added).id;
      return w;
    });
    await setDay('2027-01-05');
    const put = await page.evaluate(() => {
      const R = A.revise, l = R.list(), w = window.__m, first = (s) => l.find((p) => p.sid === s).id, o = { first: ['maths', 'econ', 'cs'].map(first), over: A.state.revise.over.slice(), says: l.find((p) => p.id === w.left[1]).why };
      w.put = w.left.slice(); w.put.forEach((id) => R.notToday(id)); o.gone = !R.list().some((p) => w.put.includes(p.id)); return o;
    });
    assert.deepEqual(put.first, miss.left, 'left undone: first the next day'); assert.ok(!put.over.includes(miss.added) && !put.over.includes(miss.swap), 'one you added is not missed'); assert.ok(/Not done last time/.test(put.says)); assert.ok(put.gone);
    /* the 12th is all for the Maths test on the 13th, so stop before it */ for (const d of ['2027-01-06', '2027-01-08']) { await setDay(d); const l = await page.evaluate(() => { const l = A.revise.list(); return window.__m.put.map((id) => l.some((p) => p.id === id)); }); assert.deepEqual(l, [true, true, true], 'put off, then a day missed: still there on ' + d); }
    const parts = await page.evaluate(() => { const R = A.revise, id = window.__m.left[1]; R.part(id, A.parts.of(id)[0]); return id; });
    await setDay('2027-01-15');
    const half = await page.evaluate((id) => {
      const R = A.revise, p = R.list().find((x) => x.sid === 'econ'), o = { id: p.id, n: A.parts.done(id).length, why: p.why };
      return o;
    }, parts);
    assert.equal(half.id, parts, 'half done: the rest comes first'); assert.equal(half.n, 1); assert.ok(!/Not done/.test(half.why));
    assert.deepEqual(errors, []); console.log('Revise checks passed');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
