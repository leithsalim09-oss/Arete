// Do cards move the topic and subject ratings as docs/card-ratings.md says? Needs Playwright.
// node tools/checks/card-ratings.cjs   Runs the real app on an empty save, with no network.
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
(async () => {
  const srv = http.createServer((q, r) => {
    const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
    fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); });
  }).listen(0);
  const url = 'http://localhost:' + srv.address().port + '/', br = await chromium.launch();
  try {
    const ctx = await br.newContext({ serviceWorkers: 'block' }), page = await ctx.newPage(), errors = [];
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort());
    // blocking service workers leaves app.js without one to update, which is this check's doing
    page.on('pageerror', (e) => /reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack));
    await page.goto(url); await page.waitForFunction(() => window.A && A.state && A.cardRate);
    const out = await page.evaluate(() => {
      const F = A.fc, real = Date.now, o = {}; let t = real(); Date.now = () => t; const save = A.save; A.save = () => true; // writing the whole save 1,500 times is slow and not what is checked
      const sub = (id) => A.subjectRating(A.subject(id)), topic = (id) => A.topicNow(id).r;
      // answer one card through the real session code
      const play = (c, g) => { A.ui.review = { deck: '', list: [], cur: c.id, flipped: true, got: [], start: t, shown: t, again: 0, hard: 0, good: 0, easy: 0, n: 0, sinceNew: 0, undo: [], re: {} }; F.grade(g); t += 20000; };
      const net = 'c-networks', id = A.subject('cs').topics.find((x) => x.name === 'Networks').id, deck = F.topicCards(id);
      o.start = [sub('cs'), A.topicGrade(id), A.overall()];
      // one new card at a time: right always up, wrong always down, on the topic and the subject
      o.bad = []; let up = 0, down = 0;
      const step = (c, g) => { const a = topic(c.topicId), b = sub(c.subjectId); play(c, g); const a2 = topic(c.topicId), b2 = sub(c.subjectId); const s = g === 0 ? -1 : 1; if ((a2 - a) * s < -1e-6) o.bad.push([c.id, g, a, a2]); if (b != null && b2 != null && (b2 - b) * s < -1e-3) o.bad.push(['subject', c.id, g, b, b2]); if (s > 0) up++; else down++; };
      deck.forEach((c, i) => step(c, i % 6 === 5 ? 0 : 2));
      o.first = { n: deck.length, topic: topic(id), sub: sub('cs'), g: A.topicGrade(id).g, tn: A.subject('cs').topics.length, econ: sub('econ') };
      // undo gives the rating back
      const c0 = F.topicCards(id)[0], r0 = topic(id); play(c0, 0); const low = topic(id); F.undo(); o.undo = [r0, low, topic(id)];
      // 45 days of the whole of Comp Sci: 15 new a day, every due card, 90% right
      let seed = 7; const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
      const cs = () => F.all().filter((c) => c.subjectId === 'cs'); o.plays = 0; o.days = [];
      for (let d = 0; d < 45; d++) {
        t = F.dayStart(t) + 34 * 3600000; let fresh = 0;
        cs().forEach((c) => { if (c.queue === 'new' ? fresh++ < 15 : c.due <= t) { play(F.all().find((x) => x.id === c.id), rnd() < 0.9 ? (rnd() < 0.5 ? 3 : 2) : 0); o.plays++; } });
        cs().filter((c) => /learn/.test(c.queue)).forEach((c) => { t = Math.max(t, c.due + 1); play(c, 2); o.plays++; });
        if (d % 9 === 0 || d === 44) o.days.push([d, Math.round(sub('cs')), Math.round(topic(id))]);
      }
      o.max = Math.max(...A.subject('cs').topics.map((x) => topic(x.id))); o.grades = A.subject('cs').topics.map((x) => (A.topicGrade(x.id) || {}).g).join(' ');
      o.csOverall = A.overall(); o.form = A.subjectForm(A.subject('cs'));
      // questions then count for more: a bad lap pulls it down hard, and the stored question rating never holds cards
      const b4 = topic(id), res = A.play(id, [1, 2, 3, 4, 5, 6].map(() => ({ opp: 1450, score: 0 })), t); o.lap = [b4, res.before, res.after, topic(id), A.tstate(id).r, res.parts.reduce((a, b) => a + b, 0)];
      const q0 = A.tstate(id).r; play(F.topicCards(id)[0], 2); o.pure = [q0, A.tstate(id).r];
      // an A* topic: hundreds of cards leave it A*, whatever they do it does not climb
      const tr = A.subject('maths').topics.find((x) => /^1\.7\.3/.test(x.name)); A.state.ratings[tr.id] = { r: 1910, rd: 60, last: t, n: 40, hist: [], g: 'A*' };
      const m0 = [topic(tr.id), sub('maths')]; F.topicCards(tr.id).forEach((c) => play(c, 2)); o.star = [m0, [topic(tr.id), sub('maths')]];
      // left alone for 60 days, cards fade
      const f0 = sub('cs'); t += 60 * A.DAY; o.fade = [f0, sub('cs')];
      A.save = save; A.save(); { const n = 200, a = performance.now(); for (let i = 0; i < n; i++) { A.cardRate.topic(id, t + i * 60000); } o.msEach = (performance.now() - a) / n; } o.hist = A.tstate(id).hist.length; o.mix = A.tstate(id).mix; o.up = up; o.down = down;
      Date.now = real; return o;
    });
    console.log(JSON.stringify(out, null, 1));
    assert.deepEqual(out.start, [null, null, null]);
    assert.deepEqual(out.bad, []);
    assert.equal(out.first.econ, null);
    assert.ok(Math.abs(out.undo[0] - out.undo[2]) < 0.5 && out.undo[1] < out.undo[0]);
    assert.ok(out.max <= 1750); assert.ok(!/\*|S/.test(out.grades));
    assert.equal(out.form, null); assert.ok(out.csOverall > 1200);
    assert.ok(out.lap[2] < out.lap[0]); assert.ok(Math.abs(out.lap[3] - out.lap[2]) < 0.01); assert.ok(Math.abs(out.lap[5] - (out.lap[2] - out.lap[1])) < 0.01);
    assert.equal(out.pure[0], out.pure[1]);
    assert.equal(out.star[0][0], out.star[1][0]);
    assert.ok(out.fade[1] < out.fade[0]);

    // once: the old plus or minus 4 comes off, back to the last question's rating, and only when cards explain it
    const up = await page.evaluate(() => {
      const now = Date.now(), st = { ratings: { a: { r: 1609, rd: 70, last: now, n: 30, hist: [], g: 'B' }, b: { r: 1586, rd: 70, last: now, n: 9, hist: [] }, c: { r: 1852, rd: 70, last: now, n: 9, hist: [] } },
        matches: [{ topicId: 'a', ts: now - 9e7, after: 1601 }, { topicId: 'b', ts: now - 9e7, after: 1400 }], cards: [{ id: 'x', topicId: 'a' }, { id: 'y', topicId: 'b' }], revlog: [0, 1, 2].map((i) => ({ c: 'x', t: now - i, g: 2, q: 'new' })).concat({ c: 'y', t: now, g: 2, q: 'new' }) };
      const one = A.upgradeCardRates(st), two = A.upgradeCardRates(st);
      return [one, two, st.ratings.a, st.ratings.b.r, st.ratings.c.r, st.cardRatesBackup.ratings.a.r];
    });
    assert.equal(up[0], true); assert.equal(up[1], false); assert.equal(up[2].r, 1601); assert.equal(up[2].g, 'B'); assert.equal(up[2].n, 30);
    assert.deepEqual(up.slice(3), [1586, 1852, 1609]);

    // the pages that show ratings open without an error
    for (const h of ['#/season', '#/wheel?s=cs', '#/topics?s=cs', '#/space', '#/overview', '#/pitwall', '#/drivers', '#/quali', '#/test', '#/lyceum', '#/cards', '#/']) { await page.evaluate((x) => { location.hash = x; }, h); await page.waitForTimeout(250); }
    if (process.env.SHOTS) { // a fresh save with one Comp Sci session on it, to look at
      const p = await (await br.newContext({ serviceWorkers: 'block', viewport: { width: 1440, height: 900 } })).newPage(), snap = async (n) => { await p.waitForTimeout(900); await p.screenshot({ path: process.env.SHOTS + '/' + n + '.png' }); };
      await p.route((u) => u.hostname !== 'localhost', (r) => r.abort());
      await p.goto(url); await p.waitForFunction(() => window.A && A.state && A.cardRate);
      await p.evaluate(() => { A.fc.start('', false, { ids: A.fc.all().filter((c) => c.subjectId === 'cs').slice(0, 30).map((c) => c.id), label: 'x' }); const s = A.ui.review; let i = 0; while (!s.done) { s.flipped = true; A.fc.grade(i++ % 7 === 6 ? 0 : 2); } A.render(); });
      await snap('end'); for (const [n, h] of [['season', '#/season'], ['wheel', '#/wheel?s=cs'], ['topics', '#/topics?s=cs']]) { await p.evaluate((x) => { location.hash = x; }, h); await snap(n); }
    }
    assert.deepEqual(errors, []);
    console.log('Card rating checks passed');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
