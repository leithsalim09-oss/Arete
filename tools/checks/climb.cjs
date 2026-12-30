// Climbs a topic from nothing to its grades in a copy of the app, through the real pages: rounds, two bad rounds, the claim lap, a miss,
// a defend lap, losing a grade, Economics multiple choice, old grades carrying over and two devices meeting. node tools/checks/climb.cjs
// (about half a minute; needs Playwright). Add shots=<folder> to keep pictures.
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../..'), shots = (process.argv.find((x) => x.startsWith('shots=')) || '').slice(6);
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
(async () => {
  const { chromium } = require('playwright');
  const srv = http.createServer((q, r) => fs.readFile(path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')), (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(q.url.split('?')[0])] || 'text/html' }); r.end(e ? '' : b); })).listen(0);
  const br = await chromium.launch(), ctx = await br.newContext({ serviceWorkers: 'block', viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' }), p = await ctx.newPage(), errs = []; p.on('pageerror', (e) => errs.push(e.stack)); p.on('dialog', (d) => d.accept());
  await p.route((u) => u.hostname !== 'localhost', (r) => r.abort());
  let day = 0; const T0 = new Date('2026-12-27T10:00:00').getTime(), on = async (d) => { day = d; await p.clock.setSystemTime(T0 + d * 864e5); };
  await on(0); await p.goto(`http://localhost:${srv.address().port}/`); await p.waitForFunction(() => window.A && A.v4 && A.v4.climbPanel && A.climb && A.state && A.state.questions.length > 3000);
  const shot = async (n) => { if (shots) { await p.waitForTimeout(500); await p.screenshot({ path: path.join(shots, n + '.png') }); } };
  const id = (n) => p.evaluate((x) => A.state.subjects.flatMap((s) => s.topics).find((t) => t.name.startsWith(x)).id, n), look = (t) => p.evaluate((x) => { const g = A.topicGrade(x); return g && { g: g.g, next: g.next, p: g.prog, ready: g.ready, due: g.due, rest: g.climb.rest, left: g.climb.left.length, days: g.climb.days, half: g.climb.half, cur: !!g.climb.cur }; }, t);
  // sits whatever is open to the end. right(q, i): the share of the marks to give
  const sit = async (t, right, name) => {
    await p.evaluate((x) => { location.hash = '#/wheel?t=' + encodeURIComponent(x); }, t); await p.waitForSelector('.tdo .go.big'); await p.click('.tdo .go.big'); await p.waitForFunction(() => location.hash.startsWith('#/climb')); if (name) await shot(name + '-question');
    for (let i = 0; i < 60; i++) {
      const s = await p.evaluate((x) => { const c = (A.climb.rec(x) || {}).cur; return c && { ph: c.ph, i: c.i, q: c.qs[c.i], mc: (A.paperQById(c.qs[c.i]) || {}).type === 'mcq', seg: c.cuts }; }, t); if (!s) break;
      if (s.ph === 'board') { if (name) await shot(name + '-board'); await p.click('[data-act=cbOn]'); continue; }
      if (s.ph === 'q') { if (s.mc) { const a = await p.evaluate((x) => A.paperQById(x).answer, s.q), pick = right(s) >= 1 ? a : (a + 1) % 4; await p.click(`.aq-opt[data-i="${pick}"]`); } await p.click('.sit [data-act=cbDone]'); await p.waitForSelector('#cbms'); }
      if (!s.mc && s.ph === 'q') {
        await p.evaluate(([x, share]) => { const c = A.climb.rec(x).cur, q = A.paperQById(c.qs[c.i]), k = c.ticks[q.id] = {}; let left = Math.round(A.qMarks(q) * share); A.qRows(q).forEach((r, j) => { if (A.levelRow(r)) { k[j] = Math.min(left, +r[0]); left -= k[j]; } else if (left > 0 && A.qx.rowMarks(r) && !/^ALT/i.test(r[0])) { k[j] = true; left -= A.qx.rowMarks(r); } }); A.render(); }, [t, right(s)]);
        if (name && !s.i) await shot(name + '-marking');
      }
      await p.click('.sit [data-act=cbNext]');
    }
    await p.waitForSelector('.posbig'); if (name) await shot(name + '-result'); return p.evaluate(() => document.querySelector('.head h1').innerText.replace(/\s+/g, ' '));
  };
  const rounds = async (t, share, until, most = 30) => { let n = 0; while (n < most && !(await until())) { await sit(t, () => share); n++; } return n; };

  /* ---------- what a round is worth: the line is 25 under pole, and 20 marks of perfect answers fill a bar ---------- */
  const worth = await p.evaluate(() => {
    const C = A.climb, T = (n) => A.state.subjects.flatMap((s) => s.topics).find((t) => t.name.startsWith(n)).id, m = T('1.7.4'), pool = C.rungs(m)[0].pool.filter((q) => !q.lastSeen);
    let pair; for (const a of pool) { const b = pool.find((q) => q !== a && A.qMarks(q) + A.qMarks(a) === 13); if (b) { pair = [a, b]; break; } }
    const at = (s) => pair.reduce((n, q) => n + C.move(m, 'B', q, s), 0); return { nine: at(9 / 13), all: at(1), half: at(0.5), low: at(0.3), lines: [C.line('maths', 'B'), C.line('cs', 'A*'), C.line('maths', 'S'), C.line('econ', 'B'), C.line('econ', 'A')], poles: [C.pole('maths', 'B'), C.pole('cs', 'S'), C.pole('econ', 'B')] };
  });
  assert.ok(Math.abs(worth.nine - 25) < 1, '9/13 gives about 25%'); assert.ok(Math.abs(worth.all - 65) < 1, 'full marks on 13 give about 65%'); assert.equal(worth.half, 0); assert.ok(worth.low < 0); assert.deepEqual(worth.lines, [50, 50, 60, 40, 45]); assert.deepEqual(worth.poles, [75, 85, 65], 'pole has not moved');
  // the line after a round: what each question did, then the rounds left
  const told = await p.evaluate(() => {
    const at = (p, half) => ({ g: '', next: 'B', climb: { p, n: 1, full: p >= 100, left: [], days: 1, half } }), o = (...d) => ({ g: 'B', did: d.map((x) => ({ d: x, mc: false })) }), C = A.climb, h = { mc: 3, done: 10, of: 6, w: 40 };
    return [C.told(at(27.5), o(30, -2.5)), C.told(at(65), o(30, 35)), C.told(at(10), o(5, -12)), C.told(at(0), o(0, 0)), C.told(at(40, h), o(10)), C.told(at(100), o(30, 5)), C.told(at(5), o(1, 1)), C.told(at(5), { g: 'B' })];
  });
  assert.deepEqual(told, ['Q1 added 30%, Q2 took off 3%. About 3 more rounds like this.', 'Q1 added 30%, Q2 added 35%. About 1 more round like this.', 'Q1 added 5%, Q2 took off 12%.', 'That left the bar where it was.', 'Q1 added 10%. About 3 more written rounds like this.', 'Q1 added 30%, Q2 added 5%. The bar is full. One good round on another day unlocks the claim.', 'Q1 added 1%, Q2 added 1%. More than 10 more rounds like this.', '5% of the way to B.']);
  /* ---------- a Maths topic from nothing ---------- */
  const m = await id('1.7.4'); assert.equal(await look(m), null); assert.match(await sit(m, () => 1, 'round'), /round/i);
  assert.match(await p.innerText('.rsay'), /^Q1 added \d+%, Q2 added \d+%/); let g = await look(m); assert.equal(g.g, ''); assert.equal(g.next, 'B'); assert.ok(g.p > 0 && !g.ready, 'a round fills the bar');
  const n1 = 1 + await rounds(m, 0.9, async () => (await look(m)).p >= 1); g = await look(m); assert.ok(!g.ready, 'a full bar on one day is not enough'); assert.equal(g.days, 1);
  await on(1); await sit(m, () => 1); g = await look(m); assert.equal(g.left, 0); assert.ok(g.ready, 'two good days, every part, full bar: claim it'); console.log(`B on 1.7.4: ${n1 + 1} rounds at about 90%`);
  // left half way through, the lap is still there after a reload
  await p.evaluate((x) => { location.hash = '#/wheel?t=' + encodeURIComponent(x); }, m); await shot('claim-topic'); await p.click('.tdo .go.big'); await p.click('.sit [data-act=cbDone]'); await p.click('[data-act=cbAll][data-v]'); await p.click('.sit [data-act=cbNext]'); await p.waitForTimeout(900); const was = await p.evaluate((x) => JSON.stringify([A.climb.rec(x).cur.i, A.climb.rec(x).cur.qs]), m);
  await p.reload(); await p.waitForFunction(() => window.A && A.v4 && A.v4.climbPanel && A.climb && A.state && A.state.questions.length > 3000); assert.equal(await p.evaluate((x) => JSON.stringify([A.climb.rec(x).cur.i, A.climb.rec(x).cur.qs]), m), was, 'the lap is saved');
  assert.match(await sit(m, () => 0.3, 'miss'), /Not this time/); g = await look(m); assert.equal(g.g, ''); assert.equal(g.p, 0.7, 'a missed claim keeps most of the bar'); assert.ok(!g.ready);
  await rounds(m, 1, async () => (await look(m)).p >= 1); assert.ok(!(await look(m)).ready, 'not again on the same day'); await on(2); assert.ok((await look(m)).ready);
  assert.match(await sit(m, () => 1, 'pole'), /Pole\. B is yours/); g = await look(m); assert.equal(g.g, 'B'); assert.equal(g.next, 'A'); assert.equal(g.p, 0);
  // two hard rounds rest the grade, and an easier one brings it back sooner
  await sit(m, () => 0); assert.equal((await look(m)).rest, ''); assert.match(await sit(m, () => 0.2, 'rest'), /rest/); const rest = (await look(m)).rest; assert.ok(rest); await sit(m, () => 1); assert.ok((await look(m)).rest < rest); assert.equal((await look(m)).g, 'B');
  // left for four weeks: defend it. One miss is a warning, the second on another day loses it
  await on(35); assert.ok((await look(m)).due); assert.match(await sit(m, () => 0), /One more chance/); assert.equal((await look(m)).g, 'B'); await sit(m, () => 0); assert.equal((await look(m)).g, 'B', 'two misses on one day count once'); await on(36); assert.match(await sit(m, () => 0, 'lost'), /B is gone/); g = await look(m); assert.equal(g.g, ''); assert.equal(g.p, 0.5, 'half the bar is left');
  /* ---------- drills: five skill questions that never touch the bar, and a round left half way stays saved ---------- */
  await on(36); const d = await id('Networks'); await sit(d, () => 1); await p.evaluate((x) => { A.climb.start(x, 'round'); location.hash = '#/wheel?t=' + encodeURIComponent(x); }, d); await p.waitForSelector('.tgos [data-k=drill]'); await shot('drills-topic');
  const kept = () => p.evaluate((x) => { const r = A.climb.rec(x); return JSON.stringify([r.b, r.due, r.df, r.cur.qs, r.cur.i, A.topicGrade(x).g]); }, d), before = await kept();
  for (const share of [1, 0, 0]) { // two bad ones in a row must not rest the grade either
    await p.evaluate((x) => { location.hash = '#/wheel?t=' + encodeURIComponent(x); }, d); await p.click('.tgos [data-k=drill]'); await p.waitForFunction(() => location.hash.endsWith('k=drill')); await p.waitForSelector('.sit [data-act=cbDone]');
    const n = await p.evaluate((x) => { const c = A.climb.rec(x).drill; return [c.qs.length, new Set(c.qs.map((y) => A.paperFamily(A.paperQById(y)))).size, c.qs.every((y) => A.styleOf(A.paperQById(y)) === 'skill')]; }, d); assert.deepEqual(n, [5, 5, true]);
    for (let i = 0; i < 5; i++) { await p.click('.sit [data-act=cbDone]'); await p.click(share ? '[data-act=cbAll][data-v]' : '[data-act=cbAll]:not([data-v])'); if (!i && share) await shot('drills-marking'); await p.click('.sit [data-act=cbNext]'); }
    await p.waitForSelector('.posbig'); assert.match(await p.innerText('.rsay'), /don’t move the grade bar/); await shot('drills-result-' + share); assert.equal(await kept(), before, 'drills leave the bar and the open round alone');
  }
  assert.equal(await p.getAttribute('.sit a.plain, .res .acts a.ghost', 'href'), '#/wheel?t=' + encodeURIComponent(d)); await p.evaluate((x) => { location.hash = '#/history?t=' + encodeURIComponent(x); }, d); await p.waitForSelector('.hlist'); assert.match(await p.innerText('.hlist'), /Drills/);
  // an easier round asks drills first, never above the grade, and one with none to ask has no button
  const ez = await p.evaluate((x) => { A.climb.drop(x); const q = A.climb.build(x, 'easy').qs.map(A.paperQById); return [q.map(A.styleOf).join(), q.reduce((a, y) => a + A.qMarks(y), 0), Math.max(...q.map(A.qRating))]; }, d); assert.match(ez[0], /^skill(,skill)*$/); assert.ok(ez[1] >= 6 && ez[2] < 1900);
  const none = await id('Elasticity'); await p.evaluate((x) => { location.hash = '#/wheel?t=' + encodeURIComponent(x); }, none); await p.waitForSelector('.tgos'); assert.equal(await p.locator('[data-k=drill]').count(), 0);
  /* ---------- Economics: essays cannot cover for multiple choice ---------- */
  const e = await id('Elasticity'); await rounds(e, 1, async () => { const x = await look(e); return x && x.half.w >= 100 && x.half.mc >= x.half.of; }); await on(37); await sit(e, () => 1); g = await look(e); assert.ok(g.ready || g.left, 'ready'); await rounds(e, 1, async () => (await look(e)).ready); await shot('econ-topic');
  assert.match(await sit(e, (s) => (s.mc ? (s.i < 4 ? 1 : 0) : 1), 'econ-miss'), /Not this time/); assert.equal((await look(e)).g, ''); assert.match(await p.innerText('.rsay'), /Multiple choice was 4 of 10 and it needs 6/);
  await on(38); await rounds(e, 1, async () => (await look(e)).ready); await on(39); assert.match(await sit(e, () => 1, 'econ-pole'), /Pole/); assert.equal((await look(e)).g, 'B');
  await sit(e, () => 0); assert.ok((await look(e)).half.w === 0 && (await look(e)).half.mc === 0);
  /* ---------- Economics: pick the kind of question, on the topic page and in the Mocks book ---------- */
  const gv = await id('Government intervention'), kinds = ['mcq', '9', '15', '25'];
  for (const [h, sel] of [['#/wheel?t=' + encodeURIComponent(gv), '.kindb'], ['#/test?subject=econ', `.inkk:has([data-t="${gv}"])`]]) for (const k of kinds) {
    await p.evaluate((y) => { A.ui.paper = null; location.hash = y; }, h); await p.waitForSelector(`${sel} [data-m="${k}"]`); assert.deepEqual(await p.$$eval(`${sel} button`, (l) => l.map((b) => b.dataset.m)), kinds);
    await p.click(`${sel} [data-m="${k}"]`); await p.waitForFunction(() => A.ui.paper && A.ui.paper.ids && A.ui.paper.ids.length); const got = await p.evaluate(() => A.ui.paper.ids.map(A.paperQById).map((q) => [q.topicId, q.type === 'mcq' ? 'mcq' : String(A.qMarks(q))]));
    assert.equal(got.length, k === 'mcq' ? 10 : 1, k); assert.ok(got.every((x) => x[0] === gv && x[1] === k), k + ' from ' + h);
  }
  await p.evaluate(() => { A.ui.paper = null; });
  /* ---------- papers fill the bar, rounds are not today's paper ---------- */
  const x = await p.evaluate(() => { const t = A.state.subjects.flatMap((s) => s.topics).find((z) => z.name.startsWith('1.8.4')).id, qs = A.climb.rungs(t)[0].pool.slice(0, 3), mv = A.climb.paper(t, qs.map((q) => ({ q, score: 1, marks: A.qMarks(q) })), Date.now()); return [mv, A.state.climbs[t]]; }); assert.equal(x[0], null, 'nothing before a topic has any work on it');
  /* ---------- the old grades ---------- */
  const old = await p.evaluate(() => {
    const now = Date.now(), T = (n) => A.state.subjects.flatMap((s) => s.topics).find((z) => z.name.startsWith(n)).id, R = (g, r) => ({ g, r, rd: 80, n: 9, last: now - 5 * A.DAY, hist: [], gHist: [[1, g, 'x']] });
    delete A.state.grade4; A.state.climbs = {}; A.state.ratings = { [T('1.7.4')]: R('A', 1800), [T('1.8.4')]: R('C', 1500), [T('1.7.3')]: R('S', 2060), [T('1.2.0')]: R('E', 1120), [T('Networks')]: { r: 1710, rd: 80, n: 5, last: now, hist: [] } };
    const f = (n) => { const g = A.topicGrade(T(n)); return [g.g, g.next, Math.round(g.prog * 100)]; };
    return { a: f('1.7.4'), c: f('1.8.4'), s: f('1.7.3'), e: f('1.2.0'), n: f('Networks'), none: A.topicGrade(T('1.8.2')), again: (A.climb.migrate(), f('1.7.4')), hist: A.state.ratings[T('1.7.4')].gHist.length };
  });
  assert.deepEqual(old.a, ['A', 'A*', 25]); assert.equal(old.c[0], ''); assert.equal(old.c[1], 'B'); assert.ok(old.c[2] > 40 && old.c[2] < 71); assert.deepEqual(old.s, ['S', null, 100]); assert.equal(old.e[0], ''); assert.ok(old.e[2] < 10); assert.equal(old.n[0], 'A'); assert.equal(old.none, null); assert.deepEqual(old.again, old.a); assert.equal(old.hist, 1);
  /* ---------- two devices ---------- */
  assert.deepEqual(await p.evaluate(() => { const o = {}; A.climb.merge({ climbs: { a: { t: 1, x: 'old' }, b: { t: 9 } } }, { grade4: 1, climbs: { a: { t: 5, x: 'new' }, c: { t: 2 } } }, o); return [o.climbs.a.x, Object.keys(o.climbs).sort().join(''), o.grade4]; }), ['new', 'abc', 1]);
  /* ---------- no C, D or E on any page, and every page opens ---------- */
  for (const h of ['#/', '#/wheel', '#/wheel?s=cs', '#/wheel?s=econ', '#/test?subject=maths', '#/test?subject=econ', '#/test/list', '#/papers/list', '#/papers/build', '#/days', '#/cards', '#/cards/all', '#/countdown', '#/topics', '#/revise', '#/unseen', '#/season', '#/wheel?t=' + encodeURIComponent(m), '#/history?t=' + encodeURIComponent(m)]) {
    await p.evaluate((y) => { location.hash = y; }, h); await p.waitForTimeout(350); const bad = await p.evaluate(() => [...document.querySelectorAll('.rk,.gl,.mega,.gring,.gseg button,.pseg button,.rungs li,.cutline')].filter((z) => /^[CDE]$/.test(z.textContent.trim())).map((z) => z.outerHTML.slice(0, 120))); assert.deepEqual(bad, [], h);
    const t = await p.evaluate(() => (/undefined|NaN|\bnull\b/.exec(document.querySelector('main') ? document.querySelector('main').innerText : '') || [''])[0]); assert.equal(t, '', h + ' says ' + t);
  }
  assert.deepEqual(errs, []); await br.close(); srv.close(); console.log('The climb works: rounds, claim, defend, Economics multiple choice, old grades, two devices, no C, D or E.');
})().catch((e) => { console.error(e); process.exit(1); });
