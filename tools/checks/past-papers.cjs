// Run with node tools/checks/past-papers.cjs (needs Playwright). Logging a real past paper (past-papers.js, v4/past.js): every paper adds
// up and is on real topics, marks go in by typing and by the strip, a missing mark is asked for, the comparison follows its rule,
// nothing spills off a page, topics stay hidden until you compare, and the Brain note is written once. Marks here are made up.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const server = http.createServer((req, res) => {
  const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});
(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const browser = await chromium.launch(), errors = [];
  for (const [width, height] of [[1440, 900], [1180, 820]]) {
    const c = await browser.newContext({ viewport: { width, height }, serviceWorkers: 'block', reducedMotion: 'reduce' }), p = await c.newPage();
    p.on('pageerror', (e) => errors.push(e.message)); p.on('dialog', (d) => d.accept());
    await p.goto(`http://localhost:${server.address().port}/`); await p.waitForFunction(() => window.A && A.past && A.state && A.routes.past && document.querySelector('main'), null, { timeout: 60000 });
    const go = (h) => p.evaluate((x) => { location.hash = x; }, h).then(() => p.waitForFunction((x) => A.parseRoute().key === x.replace('#/', '').split('?')[0] && document.querySelector('#v-past'), h)), text = (s) => p.textContent(s), at = () => p.evaluate(() => document.activeElement.id);
    const spill = () => p.evaluate(() => [...document.querySelectorAll('.xpb')].map((e) => Math.max(e.scrollHeight - e.clientHeight, e.scrollWidth - e.clientWidth)).concat(document.documentElement.scrollHeight - innerHeight, document.documentElement.scrollWidth - innerWidth).some((n) => n > 1));

    // the papers themselves
    const bad = await p.evaluate(() => A.past.LIST.flatMap((x) => { const l = x.qs.flat(), s = l.reduce((a, t) => a + t.of, 0); return [s !== (x.pick ? 200 : x.of) && x.id + ' adds up to ' + s, ...l.filter((t) => !A.past.topicOf(x, t.t)).map((t) => x.id + ' has no topic ' + t.t)].filter(Boolean); }));
    assert.deepEqual(bad, []);

    // marking: typing, the strip, a mark that is too big, a missing one
    await go('#/past'); assert.equal(await p.locator('.pl-cv').count(), 3); assert.equal(await spill(), false, 'the shelf fits');
    await p.selectOption('select[data-sid=maths]', 'maths-2019-1'); await p.click('.pl-cv:first-child .go'); await p.waitForSelector('#pm0-0');
    assert.equal(await p.evaluate(() => (A.state.past || []).length), 0, 'only opened, so not kept');
    await p.click('#pm0-0'); await p.keyboard.type('3'); assert.equal(await at(), 'pm1-0');
    await p.click('.pl-p:focus-within .pl-pick [data-v="2"]'); assert.equal(await at(), 'pm1-1'); assert.match(await text('#ppTally'), /^5 out of 100/);
    await p.keyboard.type('9'); assert.match(await text('.pl-err'), /2b is out of 3/); assert.equal(await at(), 'pm1-1');
    await p.click('text=Turn over'); await p.click('text=Compare with Areté'); await p.waitForSelector('#pm1-1'); assert.match(await text('.pl-err'), /2b is out of 3/); assert.equal(await at(), 'pm1-1');
    await p.keyboard.type('3'); await p.click('text=Turn over'); await p.click('text=Compare with Areté'); await p.waitForSelector('#pm2-0'); assert.match(await text('.pl-err'), /3a needs a mark/);
    const words = await p.evaluate(() => { const x = A.past.get('maths-2019-1'), t = document.querySelector('#v-past').innerText; return x.qs.flat().map((q) => A.past.topicOf(x, q.t).name.replace(/^[\d.]+ /, '')).filter((n) => t.includes(n)); });
    assert.deepEqual(words, [], 'no topic shows before comparing');

    // the rule: 15 points, 8 weeks, exam style only, enough marks on both sides
    const rule = await p.evaluate(() => {
      const x = A.past.get('maths-2019-1'), z = A.past.rec(x.id), day = A.dayKey(Date.now() - 864e5 * 10); z.m = x.qs.map((q) => q.map((t) => Math.floor(t.of / 2))); z.day = day; z.at = 1;
      const rows = A.past.compare(x.id).filter((r) => r.of >= 5), of = (id, style) => A.state.questions.filter((q) => q.topicId === id && A.styleOf(q) === style && q.marks), sat = A.fromKey(day);
      const res = (r, share, style) => { let n = 0; return of(r.tid, style || 'exam').filter((q) => (n += q.marks) - q.marks < 10).map((q) => ({ id: q.id, topicId: r.tid, marks: q.marks, got: q.marks * share })); };
      const [a, b, c, d, e] = rows, P = (ts, qres, more) => Object.assign({ id: 't' + ts + qres.length, ts, subjectId: 'maths', topicId: a.tid, topicIds: [a.tid], qres }, more);
      A.state.papers = [P(sat, [...res(a, 1), ...res(b, 0), ...res(c, c.real / 100)]), P(sat - 864e5 * 60, res(d, 1)), P(sat + 864e5 * 2, res(d, 1)), P(sat, res(e, 1), { drill: true }), P(sat, res(e, 1, 'skill'))];
      const by = Object.fromEntries(A.past.compare(x.id).map((r) => [r.tid, r.k])); return [a, b, c, d, e].map((r) => by[r.tid]);
    });
    assert.deepEqual(rule, ['easy', 'hard', 'ok', 'few', 'few']);
    await go('#/past/result?id=maths-2019-1'); assert.match(await text('.pl-bar h1'), /too easy on 1 topic, too hard on 1/);
    for (let i = 0; i < 2; i++) await p.click('text=Copy what to fix'); await p.waitForFunction(() => /saved in Brain/.test(document.querySelector('.pl-err').textContent));
    assert.equal(await p.evaluate(() => A.state.notes.filter((n) => n.title === A.past.NOTE && /too easy\n- /.test(n.body)).length), 1);

    // Economics: the other context and essay, and Section A of Paper 3
    await go('#/past/mark?id=econ-2019-1'); await p.click('.pl-pq button:text("Context 2")'); await p.click('.pl-pq button:text("Essay 3")'); await p.click('#pm4-0');
    for (const n of ['2', '4', '9', '20', '15', '25']) await p.keyboard.type(n);
    assert.match(await text('#ppTally'), /^75 out of 80/); await p.click('#ppNext'); await p.waitForSelector('.pl-score'); assert.equal(await text('.pl-score'), '75');
    await go('#/past/mark?id=econ-2023-3'); await p.click('#ppNext'); assert.match(await text('.pl-err'), /Section A/);
    await p.click('.pl-mcq button:nth-child(3)'); assert.match(await text('#ppTally'), /^1 out of 80/); await p.click('#ppNext'); assert.match(await text('.pl-err'), /31 needs a mark/);

    // clearing, then every page of every paper
    await p.click('text=Clear marks'); assert.equal(await p.evaluate(() => A.past.rec('econ-2023-3')), null);
    for (const x of await p.evaluate(() => A.past.LIST.map((y) => ({ id: y.id, n: y.sid === 'econ' ? 1 : 2 })))) {
      for (let i = 1; i <= x.n; i++) { await go(`#/past/mark?id=${x.id}&at=${i}`); assert.equal(await spill(), false, `${x.id} spread ${i} fits`); assert.ok(await p.evaluate(() => [...document.querySelectorAll('.pl-m')].every((e, i, l) => !i || Math.abs(e.getBoundingClientRect().y - l[i - 1].getBoundingClientRect().y) > 24)), `${x.id} has room for each mark`); }
      await p.evaluate((id) => { const z = A.past.open(id), y = A.past.get(id); z.m = y.qs.map((q) => q.map((t) => t.of)); z.at = 1; A.past.keep(z); }, x.id); await go('#/past/result?id=' + x.id); assert.equal(await spill(), false, `${x.id} result fits`);
    }
    await go('#/past'); assert.match(await text('select[data-sid=cs]'), /100 out of 100/);
    await c.close();
  }
  assert.deepEqual(errors, []); await browser.close(); server.close(); console.log('past papers: all good');
})().catch((e) => { console.error(e); process.exit(1); });
