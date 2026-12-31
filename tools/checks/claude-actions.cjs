// What Claude can change when Leith asks: revised topics and parts, and a test's topics. The real connector writes the message,
// the real inbox takes it in, and ratings, grades and card progress must come out untouched.
// node --experimental-strip-types tools/checks/claude-actions.cjs   (needs Playwright)
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const { chromium } = require('playwright'), { makeHandler } = await import('../../supabase/functions/arete-mcp/index.ts'), root = path.join(__dirname, '../..');
  const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0); await new Promise((d) => srv.once('listening', d));
  const br = await chromium.launch(), LAB = 'e-the-labour-market', NAME = 'The labour market', FOUR = ['Demand for labour', 'Supply of labour', 'Wages in a competitive market', 'Monopsony and trade unions'];
  try {
    const page = await (await br.newContext({ serviceWorkers: 'block' })).newPage(), errors = [];
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort());
    page.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack)));
    await page.clock.setFixedTime(new Date('2026-12-28T15:00:00'));
    await page.goto('http://localhost:' + srv.address().port + '/#/revise'); await page.waitForFunction(() => !!(window.A && A.state && A.revise && A.parts && A.claudeActs && A.state.questions.length > 3000));
    await page.evaluate(() => {
      A.state.exams = A.state.exams.filter((e) => e.date !== '2027-01-13'); // the app may come with this test already
      A.state.exams.push({ id: 'jan', subjectId: 'maths', name: 'Maths test', date: '2027-01-13', test: true, topicIds: [] });
      const c = A.state.cards.find((x) => x.pid === 'ec-monopsony'); Object.assign(c, { queue: 'review', ivl: 9, reps: 4, ease: 2.4, due: Date.now() + 5e8, sched: 1 });
      window.rows = []; A.sync.signedIn = () => true; A.sync.req = async (p, o) => { if (o && o.method === 'DELETE') window.rows = []; return { ok: true, body: window.rows }; };
    });
    let sent = [], id = 0; const token = 'test'.repeat(8);
    const handler = makeHandler({ ARETE_TOKEN: token, ARETE_USER_ID: 'student' }, async (url, o) => { if (o && o.method === 'POST') { sent.push(JSON.parse(o.body)); return Response.json({}); } return Response.json([{ data: await page.evaluate(() => JSON.parse(JSON.stringify({ subjects: A.state.subjects, exams: A.state.exams, cardTopics: A.state.cardTopics, inboxLog: A.state.inboxLog, revise: A.state.revise }))) }]); });
    const tool = async (name, args) => (await (await handler(new Request('https://example.invalid/' + token, { method: 'POST', body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: args } }) }))).json()).result;
    const go = async (name, args) => {
      sent = []; const r = await tool(name, args); if (r.isError) return 'REFUSED ' + r.content[0].text;
      const rows = sent.map((x) => ({ id: ++id, kind: x.kind, payload: x.payload }));
      return page.evaluate(async (l) => { window.rows = l; await A.inbox.pull(new Set(l.map((x) => x.id))); const z = A.state.inboxLog[0]; return z.title + (z.skipped.length ? ' ERROR ' + z.skipped[0] : ''); }, rows);
    };
    const look = () => page.evaluate((id) => ({ on: A.playCards.topicOn('econ', id), done: A.parts.done(id), today: A.fc.all().filter((c) => c.topicId === id && !A.playCards.held(c)).map((c) => c.pid), jan: A.state.exams.find((e) => e.id === 'jan').topicIds, notes: A.state.notes.filter((n) => /Action for/.test(n.title)).length }), LAB);
    const safe = () => page.evaluate(() => JSON.stringify([A.state.ratings, A.state.revlog, A.state.climb, A.state.attempts, A.state.cards.map((c) => [c.id, c.queue, c.ivl, c.ease, c.due, c.reps, c.lapses, c.sched])])), before = await safe();

    assert.match(await go('mark_revised', { subject: 'econ', topic: NAME, parts: FOUR }), /these parts are done/);
    let v = await look(); assert.deepEqual([v.on, v.done, v.notes], [false, FOUR, 0]);
    assert.ok(v.today.includes('ec-monopsony') && v.today.includes('ec-union-competitive'), 'the cards on those parts are in Today'); assert.ok(!v.today.includes('ec-nlw-rate') && !v.today.includes('ec-floor-monopsony'), 'the others wait');
    assert.match(await go('mark_revised', { subject: 'econ', topic: NAME, parts: FOUR }), /these parts are done/); assert.deepEqual((await look()).done, FOUR, 'sending it twice changes nothing');
    assert.match(await go('mark_revised', { subject: 'econ', topic: NAME, parts: ['Trade unionz'] }), /ERROR .*no part called "Trade unionz".*Monopsony and trade unions/); assert.deepEqual((await look()).done, FOUR);
    const o = (await tool('arete_overview', {})).content[0].text;
    assert.match(o, /The labour market .*parts done: Demand for labour; Supply/); assert.match(o, /Maths test on 2027-01-13 \| NO TOPICS PICKED/); assert.match(o, /Changes Claude sent[\s\S]*NOT DONE: .*Trade unionz/);
    assert.match(await go('mark_revised', { subject: 'econ', topic: NAME }), /marked as revised/); assert.equal((await look()).on, true);
    assert.match(await go('mark_revised', { subject: 'econ', topic: NAME, parts: FOUR.slice(0, 1) }), /these parts/); v = await look(); assert.deepEqual([v.on, v.done], [false, FOUR.slice(0, 1)]);
    assert.match(await go('mark_revised', { subject: 'econ', topic: NAME, undo: true }), /not marked/); v = await look(); assert.deepEqual([v.on, v.done], [false, []]);
    // the same when the topic is on today's list
    await page.evaluate((id) => { const R = A.revise; for (let i = 0; i < 20 && !R.list().some((p) => p.id === id); i++) R.more('econ'); }, LAB);
    await go('mark_revised', { subject: 'econ', topic: NAME }); assert.equal(await page.evaluate((id) => A.state.revise.ticked[id], LAB), 'on');
    await go('mark_revised', { subject: 'econ', topic: NAME, undo: true }); assert.deepEqual(await page.evaluate((id) => [A.playCards.topicOn('econ', id), A.state.revise.ticked[id] || ''], LAB), [false, '']);

    assert.match(await go('set_test_topics', { subject: 'maths', date: '2027-01-13', topics: ['1.3.0 Straight lines', '1.7.2 Applications'] }), /2 topics picked/); assert.equal((await look()).jan.length, 2);
    assert.match((await tool('arete_overview', {})).content[0].text, /Maths test on 2027-01-13 \| topics: 1.3.0 Straight lines; 1.7.2 Applications/);
    assert.match(await go('set_test_topics', { subject: 'maths', date: '2027-01-13', topics: ['Straight'] }), /REFUSED Not found/);
    const real = await page.evaluate(() => A.state.exams.find((e) => e.subjectId === 'maths' && !e.test && e.date));
    assert.match(await go('set_test_topics', { subject: 'maths', date: real.date, topics: ['1.3.0 Straight lines'] }), /REFUSED No Maths school test/);
    const take = (b) => page.evaluate((x) => A.claudeActs.take(x).error, b);
    assert.match(await take(JSON.stringify({ do: 'testTopics', exam: real.id, topics: [LAB] })), /real exam/); assert.match(await take('{"do":"constructor"}'), /does not know/); assert.ok(await take('not json')); assert.match(await take('{"do":"testTopics","exam":"jan","topics":["' + LAB + '"]}'), /Not topics/);
    assert.equal((await look()).jan.length, 2);

    // today's list: swap, put off until a day, bring back
    const DB = 'Databases and SQL', CA = 'Computer architecture', list = () => page.evaluate(() => A.revise.list().map((p) => A.topic(p.id).topic.name)), day = (d) => page.clock.setFixedTime(new Date(d + 'T15:00:00'));
    await page.evaluate(() => { const e = A.state.exams.find((x) => x.subjectId === 'cs' && x.date === '2027-02-11'); if (!e) throw new Error('no CS mock'); });
    if (!(await list()).includes(DB)) assert.match(await go('change_today', { on: DB }), /is on today/);
    if ((await list()).includes(CA)) assert.match(await go('change_today', { off: CA }), /is off today/);
    const was = await list(), n = was.length;
    for (const bad of [{ off: DB, until: '2027-02-11' }, { off: DB, until: '2026-12-28' }, { off: DB, until: '2027-01-32' }, { off: DB, on: DB }]) { assert.match(await go('change_today', bad), /ERROR/); assert.deepEqual(await list(), was, 'an error changes nothing'); }
    assert.match(await go('change_today', { off: 'Databases' }), /REFUSED/); assert.match(await go('change_today', {}), /REFUSED/);
    assert.match(await go('change_today', { off: DB, until: '2027-01-04', on: CA }), /Databases and SQL is put off until 2027-01-04, and Computer architecture is on today/);
    let l = await list(); assert.ok(l.includes(CA) && !l.includes(DB)); assert.equal(l.length, n, 'one in, one out');
    for (const d of ['2026-12-29', '2027-01-01', '2027-01-03']) { await day(d); assert.ok(!(await list()).includes(DB), 'still off on ' + d); }
    await day('2027-01-04'); l = await list(); assert.ok(l.includes(DB), 'back on its day'); assert.equal(await page.evaluate(() => A.topic(A.revise.list().find((p) => p.sid === 'cs').id).topic.name), DB, 'and first in its subject');
    assert.deepEqual(await page.evaluate(() => A.state.revise.later), {});
    await go('change_today', { off: DB, until: '2027-01-08' }); assert.ok(!(await list()).includes(DB)); assert.match(await go('change_today', { on: DB }), /is on today/); assert.ok((await list()).includes(DB), 'it can be brought back early');

    assert.equal(await safe(), before, 'ratings, grades, answers and card progress are untouched'); assert.deepEqual(errors, []);
    await page.evaluate(() => { location.hash = '#/claude'; }); await page.waitForFunction(() => /these parts are done/.test(document.body.innerText));
    console.log('Claude actions checks passed');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
