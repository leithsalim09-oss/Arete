// Every card has its own grade: B, A, A* (docs/play-cards.md, "A grade on every card"), and a topic's page puts today's cards first.
// node tools/checks/card-grades.cjs   (needs Playwright). SHOTS=<folder> saves pictures
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const { chromium } = require('playwright'), root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0); await new Promise((d) => srv.once('listening', d));
  const br = await chromium.launch(), at = 'http://localhost:' + srv.address().port;
  try {
    const page = await (await br.newContext({ serviceWorkers: 'block', viewport: { width: 1180, height: 820 }, hasTouch: true })).newPage(), errors = [];
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort()); page.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack)));
    await page.goto(at + '/#/cards'); await page.waitForFunction(() => !!(window.A && A.state && A.cardGrade && A.state.cards.length > 500));
    const r = await page.evaluate(() => {
      const F = A.fc, real = Date.now, t0 = F.dayStart(real()) + 8 * 36e5, keep = JSON.stringify([A.state.cards, A.state.revlog || []]), save = A.save, o = {}; A.save = () => {};
      const pid = 'play-cs-mdr', get = () => A.state.cards.find((c) => c.id === pid), grade = () => A.cardGrade.of([get()])[pid].g || '-';
      const fresh = () => { [A.state.cards, A.state.revlog] = JSON.parse(keep); };
      // [day, grade given, was it the hardest question, 'cram' to play it early]. Real session code, one answer each
      const go = (l, strip) => { fresh(); const out = l.map(([d, g, top, cram]) => {
        Date.now = () => t0 + d * A.DAY; const c = get(); if (cram !== 'cram' && c.queue === 'review') c.due = Date.now() - 1;
        A.ui.review = { deck: '', cram: cram ? 'All' : '', list: cram ? [pid] : [], cur: pid, flipped: true, got: [], start: Date.now(), shown: Date.now(), again: 0, hard: 0, good: 0, easy: 0, n: 0, sinceNew: 0, undo: [], re: {}, played: { lv: top ? 'K' : 'Q', seen: {}, ms: 5000, top } };
        F.grade(g); return grade(); }); if (strip) delete get().gr; Date.now = real; return strip ? grade() : out.join(' '); };
      o.none = (fresh(), grade());
      o.climb = go([[0, 2, 0], [4, 2, 1], [14, 2, 1]]); o.once = go([[0, 3, 1], [6, 3, 1], [12, 3, 1], [19, 2, 1]]);
      o.easyOnly = go([[0, 2, 0], [9, 2, 0], [30, 2, 0]]); o.half = go([[0, 1, 1], [1, 2, 1], [9, 2, 1], [30, 1, 1], [45, 2, 1]]);
      o.miss = go([[0, 2, 1], [8, 2, 1], [30, 0, 1], [30, 2, 1], [30, 2, 1], [31, 2, 1]]); // right again just after seeing the answer is not enough
      o.early = go([[0, 2, 1], [6, 2, 1, 'cram'], [10, 2, 1], [18, 2, 1]]); // it was seen on day 6, so day 10 is only 4 days away
      const l = [[0, 2, 0], [4, 2, 1], [14, 2, 1], [40, 2, 1]]; o.old = [go(l.slice(0, 1), 1), go(l.slice(0, 3), 1), go(l, 1)]; // answers from before grades began
      // undo, reset and a sync
      go([[0, 2, 1]]); const b = grade(); F.undo(); o.undo = [b, grade()];
      go([[0, 2, 1]]); const other = JSON.parse(keep); o.sync = A.mergeCards({ cards: A.state.cards, revlog: A.state.revlog }, { cards: other[0], revlog: other[1] }).cards.find((c) => c.id === pid).gr.s;
      F.fresh(get()); o.reset = grade(); fresh(); A.ui.review = null; A.save = save; return o;
    });
    assert.deepEqual(r, { none: '-', climb: 'B A A*', once: 'A A A A*', easyOnly: 'B B B', half: '- A A* A A*', miss: 'A A* - - - A', early: 'A A A A*', old: ['B', 'A', 'A*'], undo: ['A', '-'], sync: 2, reset: '-' });

    // the page: every card has a grade box, today's are first and are the ones Play deals
    const look = async (id, name) => {
      await page.evaluate((x) => { location.hash = '#/cards/topic?id=' + x; }, id); await page.waitForSelector('.cards8');
      for (const [w, h] of [[1180, 820], [820, 1180], [390, 844]]) { await page.setViewportSize({ width: w, height: h }); await page.waitForTimeout(250); assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), name + ' fits ' + w); if (process.env.SHOTS) await page.screenshot({ path: `${process.env.SHOTS}/${name}-${w}.png` }); }
      await page.setViewportSize({ width: 1180, height: 820 });
      return page.evaluate((x) => { const n = A.fc.topicCards(x).length, ids = [...document.querySelectorAll('.now8 .dk8')].map((b) => b.dataset.id), go = document.querySelector('.thist .go[data-act=v4play]'); return { n, boxes: document.querySelectorAll('.cards8 .rk').length, ids, says: go ? +go.textContent.match(/\d+/)[0] : 0, set: A.v4.topicSet(x), tally: document.querySelector('.thist dl').textContent }; }, id);
    };
    await page.evaluate(() => { // a few answers on Computer architecture, and Labour market in Today with some due
      const l = A.fc.topicCards('c-computer-architecture').sort((a, b) => a.pos - b.pos), d = A.DAY, n = Date.now();
      [[3, 20], [3, 9], [2, 3], [1, 0], [0, 0], [1, 5]].forEach(([s, due], i) => Object.assign(l[i], { queue: 'review', reps: 3, ivl: 10, due: n + (due ? due * d : -1), sched: n, gr: { s, t: n } }));
      const e = A.fc.topicCards('e-the-labour-market'); e.slice(0, 5).forEach((c) => Object.assign(c, { queue: 'review', reps: 2, ivl: 4, due: n - d, sched: n, gr: { s: 2, t: n } })); A.state.cardTopics = { 'e-the-labour-market': { on: 1, t: n } }; A.save();
    });
    const cs = await look('c-computer-architecture', 'architecture'), ec = await look('e-the-labour-market', 'labour');
    assert.equal(cs.boxes, cs.n); assert.deepEqual(cs.ids, cs.set); assert.equal(cs.ids.length, cs.says); assert.match(cs.tally, /Cards at A\*2\//);
    assert.equal(ec.boxes, ec.n); assert.ok(ec.ids.length > 5); assert.equal(ec.ids.length, ec.says);

    // a real card, played in the app: it says its grade when it is marked, and the page shows it
    await page.evaluate(() => { location.hash = '#/cards/topic?id=c-computer-architecture'; }); await page.waitForSelector('.now8');
    const id = await page.evaluate(() => A.fc.topicCards('c-computer-architecture').find((c) => c.gr && c.gr.s === 3).id); await page.evaluate((x) => { const c = A.fc.all().find((y) => y.id === x); c.due = Date.now() - 1; A.render(); }, id);
    await page.click(`[data-id="${id}"]`); const f = page.frameLocator('#playbox iframe'); await f.locator('[data-idk]').click(); await f.locator('.next').waitFor(); assert.match(await f.locator('.next').textContent(), /loses its grade/);
    await f.locator('#nx').click(); await page.waitForTimeout(600); assert.equal(await page.evaluate((x) => A.cardGrade.of([A.fc.all().find((c) => c.id === x)])[x].g, id), '');
    // a Learn screen is not an answer: the card stays new, with no grade, until its own question is marked
    const nu = await page.evaluate(() => { location.hash = '#/cards/topic?id=c-computer-architecture'; return A.fc.topicCards('c-computer-architecture').find((c) => c.queue === 'new' && !c.reps).id; }), of = () => page.evaluate((x) => { const c = A.fc.all().find((y) => y.id === x); return [c.gr || null, A.cardGrade.of([c])[x]]; }, nu);
    await page.waitForSelector(`.cards8 [data-id="${nu}"]`); await page.click(`.cards8 [data-id="${nu}"]`); await f.locator('.learn, [data-idk]').first().waitFor(); assert.ok(await f.locator('.learn').count(), 'Learn comes first'); assert.deepEqual(await of(), [null, { g: '', met: false }]);
    assert.deepEqual(errors, []); console.log('Card grade checks passed');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
