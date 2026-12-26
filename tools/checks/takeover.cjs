// A close test with weak topics takes over the day: Revise, Qualifying, the paper and cards. node tools/checks/takeover.cjs (needs Playwright)
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path'), root = path.join(__dirname, '../..');
const R = require('../../revise.js'), S = (sid, d, ready, n = 8, m = 40) => ({ sid, d, usual: 40, items: Array.from({ length: n }, () => ({ m, ready, value: 3, days: 9 })) });
{
  const go = (l, k = '2027-01-12') => R.takeover(l, k), far = [S('econ', 28, 0.2), S('cs', 30, 0.2)];
  let f = go([S('maths', 1, 0.2), ...far]); assert.deepEqual([f.whole, Object.keys(f.mins)], [['maths'], ['maths']]); assert.ok(f.mins.maths >= 120 && f.mins.maths <= 180);
  assert.equal(go([S('maths', 1, 0.95), ...far]), null, 'strong topics: the other subjects stay'); assert.equal(go([S('maths', 8, 0.2), ...far]), null); assert.equal(go(far), null);
  // nearer means more, and never less than the subject had
  const part = [6, 5, 4, 3, 2, 1].map((d) => { const x = go([S('maths', d, 0.2, 14), ...far]); return x.mins.maths / x.total; }); assert.ok(part.every((p, i) => !i || p >= part[i - 1] - 0.01) && part[0] < 0.55 && part[5] === 1, part.join());
  const few = go([S('maths', 4, 0.6, 2, 20), ...far]); assert.ok(!few || few.mins.econ > 0, 'two small weak topics do not take the week');
  const tiny = go([S('maths', 1, 0.2, 1, 30), ...far]); assert.ok(tiny.mins.maths >= 40 && tiny.mins.econ + (tiny.mins.cs || 0) > 0, 'one small topic comes first and does not empty the evening');
  // mocks on 9, 10 and 11 February: every one gets time in the days before, and each has the day before it
  const got = { a: 0, b: 0, c: 0 }; for (let i = 2; i <= 10; i++) { const day = '2027-02-' + String(i).padStart(2, '0'), l = [['a', 9], ['b', 10], ['c', 11]].filter((x) => x[1] > i).map(([s, e]) => S(s, e - i, 0.4, 20, 35)), x = go(l, day); Object.keys(x.mins).forEach((s) => { got[s] += x.mins[s]; }); if (i >= 8) assert.deepEqual(x.whole, [['a'], ['b'], ['c']][i - 8]); }
  assert.ok(Math.min(...Object.values(got)) > 0.5 * Math.max(...Object.values(got)), JSON.stringify(got));
}
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
(async () => {
  const { chromium } = require('playwright'), srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0), br = await chromium.launch(), shot = process.argv[2];
  try {
    const page = await (await br.newContext({ serviceWorkers: 'block', viewport: { width: 1280, height: 900 } })).newPage(), errors = [], day = (d, h = 10) => page.clock.setFixedTime(new Date(`2027-${d}T${h}:00:00`));
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort()); page.on('pageerror', (e) => (/reading 'update'/.test(e.message) ? 0 : errors.push(e.message)));
    await day('01-08'); await page.goto('http://localhost:' + srv.address().port + '/'); await page.waitForFunction(() => !!(window.A && A.state && A.revise && A.v4));
    await page.evaluate(() => {
      const t0 = Date.now() - 6 * 864e5, T = (A.state.cardTopics = {}); window.K = A.subject('maths').topics.filter((t) => /^m-1-(4-[1-4]|7-[1-3])/.test(t.id)).map((t) => t.id);
      K.concat(A.subject('econ').topics.slice(0, 9).map((t) => t.id), A.subject('cs').topics.slice(0, 11).map((t) => t.id)).forEach((id) => { T[id] = { on: 1, t: t0 }; });
      window.level = (ids, r) => ids.forEach((id) => { A.state.ratings[id] = Object.assign({}, A.state.ratings[id], { r, rd: 60, n: 12, last: Date.now() }); });
      A.fc.all().filter((c) => T[c.topicId]).slice().forEach((c, i) => { if (i % 3 === 0) Object.assign(c, { queue: 'review', ivl: 5, due: Date.now() - 1000, reps: 3 }); });
      level(Object.keys(T), 1350); window.J = () => A.state.exams.find((e) => e.rk === 'maths-jan');
      window.look = () => {
        const l = A.revise.list(), m = {}, q = [], x = A.qtodayInput(); l.forEach((p) => { m[p.sid] = (m[p.sid] || 0) + p.m; }); x.cardsDone = true; const plan = A.qplan.plan(x); plan.sessions.forEach((s) => q.push([s.subjectId, s.topicId]));
        const p = A.v4.legs().find((z) => z.k === 'p'), s = { deck: '' }, c = []; for (let i = 0; i < 25; i++) { const k = A.fc.pick(Object.assign(s, { skip: c.map((z) => z.id) })); if (!k) break; c.push(k); }
        return { m, revise: l.map((p) => p.id), q, paper: p.unseen ? 'unseen ' + p.unseen.sid : p.sp ? 'sprint ' + p.sp.subjectId : p.drill ? p.drill.sid : p.name, paperOn: p.drill && p.drill.id, cards: [...new Set(c.map((z) => z.subjectId))].sort(), counts: A.fc.counts('').review, focus: A.revise.focus(), missed: A.revise.behind().map((b) => [b.sid, b.missed, b.m]) };
      };
    });
    const look = () => page.evaluate(() => look()), tap = (ids) => page.evaluate((ids) => { ids.forEach((id) => A.acts.cdTopic({ dataset: { e: J().id, t: id } })); return look(); }, ids), K = await page.evaluate(() => K); assert.ok(K.length >= 6, K.join());
    // no topics picked: nothing to aim at
    await day('01-12'); const none = await look(); console.log('no topics', JSON.stringify(none.m)); assert.ok(!none.focus && none.m.econ && none.m.cs);
    // Leith's case: they are picked the day before, all of them weak. The list already made for today changes at once
    const eve = await tap(K); console.log('picked the day before', JSON.stringify({ m: eve.m, q: eve.q.length, paper: eve.paper, cards: eve.cards }));
    assert.deepEqual(Object.keys(eve.m), ['maths']); assert.ok(eve.revise.every((id) => K.includes(id))); assert.ok(eve.m.maths >= 110); assert.equal(eve.revise.length, K.length, 'every weak topic gets a turn'); assert.ok(eve.q.length >= 3 && eve.q.every((x) => K.includes(x[1]))); assert.ok(/maths/.test(eve.paper) && (!eve.paperOn || K.includes(eve.paperOn))); assert.deepEqual(eve.cards, ['maths']);
    await page.evaluate(() => { location.hash = '#/revise'; }); await page.waitForSelector('.rvf'); assert.match(await page.locator('.rvf').textContent(), /is tomorrow and parts of it are still weak/); assert.equal(await page.locator('.rvs.econ .rvr').count(), 0); if (shot) { await page.waitForTimeout(100); await page.evaluate(() => document.getAnimations().forEach((a) => { try { a.finish(); } catch (e) { a.cancel(); } })); await page.waitForTimeout(1500); await page.screenshot({ path: shot + '/eve.png', fullPage: true }); }
    // one topic swapped for another, the same number of them
    const other = await page.evaluate(() => A.subject('maths').topics.find((t) => t.id.startsWith('m-1-6-') && !K.includes(t.id)).id), sw = await tap([K[0], other]); assert.ok(!sw.revise.includes(K[0]) && sw.revise.includes(other), 'a swap is seen the same day'); await tap([K[0], other]);
    // the same test when its topics are already strong: the other subjects are back
    const strong = await page.evaluate(() => { const was = JSON.stringify(A.state.ratings); level(K, 2150); A.state.revise.sig = ''; const o = look(); A.state.ratings = JSON.parse(was); A.state.revise.sig = ''; return o; }); console.log('strong', JSON.stringify(strong.m)); assert.ok(!strong.focus && strong.m.econ && strong.m.cs);
    // the test moves a week: today is shared again, then moves back
    const moved = await page.evaluate(() => { J().date = '2027-01-22'; const o = look(); J().date = '2027-01-13'; return o; }); assert.ok(moved.m.econ && moved.m.cs && !moved.focus, 'a new date is seen the same day'); assert.deepEqual(Object.keys((await look()).m), ['maths']);
    // picked four days before: more of each day until the test, with the others still there at first, and what waits is not called missed
    await page.evaluate(() => { A.state.revise = null; J().topicIds = []; }); const share = [];
    for (const d of ['01-06', '01-07', '01-08']) { await day(d); await page.evaluate(() => { look(); A.revise.list().forEach((p) => A.revise.done(p) || A.revise.tick(p.id)); }); }
    for (const d of ['01-09', '01-10', '01-11', '01-12', '01-13', '01-14']) {
      await day(d); const o = d === '01-09' ? await tap(K) : await look(), sum = Object.values(o.m).reduce((a, b) => a + b, 0); share.push(o.m.maths / sum || 0); console.log(d, JSON.stringify(o.m), o.paper, o.q.map((x) => x[0]).join(), 'behind', JSON.stringify(o.missed)); assert.ok(o.missed.every((b) => !b[1]), 'put off is not missed ' + d);
      await page.evaluate(() => A.revise.list().slice().forEach((p) => A.revise.done(p) || A.revise.tick(p.id)));
    }
    assert.ok(share[0] < 0.8 && share[3] === 1 && share[4] === 0); assert.ok(share[1] >= share[0] - 0.05 && share[2] >= share[1] - 0.05, share.join());
    assert.deepEqual(errors, []); console.log('Takeover checks passed');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
