// Run with node tools/checks/decks.cjs (needs Playwright). Pressing a topic on the Cards table, in Every deck or on a topic's page plays its
// cards (the day's set in Comp Sci, in the order they are taught), whether or not it is in Today, and none of those pages is in the old look. SHOTS=folder keeps pictures.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const server = http.createServer((req, res) => { const f = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); res.end(data); }); });
const LAB = 'e-the-labour-market';

(async () => {
  await new Promise((ok) => server.listen(0, ok)); const browser = await chromium.launch(), errors = [];
  try {
    for (const [w, h] of [[1440, 900], [1180, 820], [390, 844]]) {
      const c = await browser.newContext({ serviceWorkers: 'block', viewport: { width: w, height: h }, hasTouch: w < 1440 }), p = await c.newPage(); p.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack))); // app.js with service workers blocked, as here
      await p.route((u) => u.hostname !== 'localhost', (r) => r.abort()); await p.clock.setFixedTime(new Date('2026-12-28T10:00:00'));
      const open = async (hash) => { await p.evaluate((x) => { location.hash = x; }, hash); await p.waitForTimeout(500); }, shot = async (n) => { if (process.env.SHOTS) await p.screenshot({ path: `${process.env.SHOTS}/${w}-${n}.png` }); };
      const v4 = async (n) => { assert.equal(await p.evaluate(() => document.documentElement.classList.contains('v4') && [...document.querySelectorAll('link[data-look=old]')].every((l) => l.media === 'not all')), true, n + ' is in the V4 look'); assert.ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), n + ' fits the width'); await shot(n); };
      // a session on that topic is open, with a card on the screen
      const playing = async (n, topic) => { await p.waitForFunction(() => location.hash === '#/cards/study'); const at = await p.evaluate(() => { const c = A.fc.all().find((x) => x.id === A.ui.review.cur); return c && c.topicId; }); assert.ok(at, n + ' deals a card'); if (topic) assert.equal(at, topic, n); await p.waitForFunction(() => { const b = document.getElementById('playbox'); return b && !b.hidden; }); };
      await p.goto(`http://localhost:${server.address().port}/#/cards`); await p.waitForFunction(() => window.A && A.state && document.querySelector('.cl7')); await p.waitForTimeout(700); await v4('cards');
      const table = await p.evaluate(() => [...document.querySelectorAll('.rl7[data-topic]')].map((x) => x.dataset.topic)); assert.ok(table.length > 3);
      await p.click(`.rl7[data-topic="${table[0]}"]`); await playing('a topic’s name', table[0]); await shot('playing');
      await open('#/cards'); await p.locator('.fan7').nth(1).click(); await playing('its cards', table[1]);
      // every topic in every subject does something when it is pressed
      const dead = await p.evaluate(async () => { const out = [], T = A.toast; let said = ''; A.toast = (m) => { said = m; }; for (const s of A.state.subjects) for (const t of s.topics) { if (!A.fc.topicCards(t.id).length) continue; A.ui.review = null; said = ''; A.v4.playTopic(t.id); if (!A.ui.review && !/^These cards also need /.test(said)) out.push(t.name); } A.toast = T; return out; }); assert.deepEqual(dead, []);
      // a Comp Sci topic starts the day's set, the same one as in Revise, and its cards come in the order they are taught
      const DB = 'c-databases-and-sql'; await open('#/cards'); await p.click(`.rl7[data-topic="${DB}"]`); await playing('Databases', DB);
      const cs = await p.evaluate((id) => {
        const R = A.revise, F = A.fc, o = {}, on = R.list().find((x) => x.id === id), ids = (l) => l.map((x) => x.replace('play-', '')).join(); o.list = A.ui.review.list.length; o.first = A.fc.all().find((x) => x.id === A.ui.review.cur).pid; o.plan = on ? R.cards(on).length : 0; o.all = F.topicCards(id).length;
        o.wrong = Object.entries(A.cardOrder).flatMap(([t, l]) => { const want = l.split(' ').map((x) => 'cs-' + x), have = F.topicCards(t).sort((a, b) => a.pos - b.pos).map((c) => c.pid); return want.join() === have.join() ? [] : [t]; });
        o.unlisted = A.subject('cs').topics.filter((t) => F.topicCards(t.id).length && !A.cardOrder[t.id]).map((t) => t.id);
        o.sizes = A.subject('cs').topics.filter((t) => F.topicCards(t.id).length).map((t) => A.v4.topicSet(t.id).length);
        // half of it done and pressed again: the rest. All of it done: the next share
        const met = (n) => { A.v4.topicSet(id).slice(0, n).forEach((x) => { const c = F.all().find((y) => y.id === x); c.queue = 'review'; c.due = F.dayAdd(Date.now(), 3); A.state.revlog.push({ c: x, t: Date.now(), q: 'new', g: 3 }); }); return A.v4.topicSet(id); }, all = A.v4.topicSet(id), cards = JSON.stringify(A.state.cards), log = A.state.revlog.length;
        o.rest = ids(met(5)) === ids(all.slice(5)); const nx = met(99); o.next = nx.length > 8 && !nx.some((x) => all.includes(x)); A.state.cards = JSON.parse(cards); A.state.revlog.length = log; return o;
      }, DB);
      assert.equal(cs.first, 'cs-redundancy'); assert.ok(cs.plan > 0 && cs.list === cs.plan && cs.list < 30 && cs.all > 60, JSON.stringify(cs)); assert.deepEqual([cs.wrong, cs.unlisted], [[], []]); assert.ok(cs.sizes.every((n) => n > 0 && n <= 33), cs.sizes.join()); assert.ok(cs.rest && cs.next, 'the next share: ' + JSON.stringify(cs));
      await shot('databases'); await open('#/cards/topic?id=' + DB); await shot('databases-topic'); await p.click('.thist .go[data-act=v4play]'); await playing('the topic page', DB); assert.equal(await p.evaluate(() => A.ui.review.list.length), cs.list);
      await open('#/cards/all'); await v4('every-deck'); await p.locator('.decks8 .dk8').nth(2).click(); await playing('every deck');
      await open('#/cards/topic?id=' + LAB); await v4('topic'); const whole = await p.evaluate((id) => A.fc.topicCards(id).length, LAB); await p.click('.thist [data-act=fcRedo][data-mode=all]'); await playing('play all', LAB); assert.equal(await p.evaluate(() => A.ui.review.list.length), whole);
      await open('#/cards/topic?id=' + LAB); await p.locator('.decks8 .dk8').first().click(); await playing('one card', LAB); assert.equal(await p.evaluate(() => A.ui.review.list.length), 1);
      // in Today: only today's cards come first
      await open('#/cards/topic?id=' + LAB); await p.click('.thist [data-act=fcLearnt]'); await p.waitForSelector('.thist .go[data-act=v4play]'); await shot('topic-in-today'); await p.click('.thist .go[data-act=v4play]'); await playing('today’s', LAB); assert.equal(await p.evaluate(() => A.ui.review.cram), '');
      await open('#/wheel?t=' + LAB); await v4('topics-page'); await p.click('.tgo[data-act=v4play]'); await playing('Cards on a topic’s page', LAB);
      await c.close(); console.log('ok ' + w);
    }
    assert.deepEqual(errors, []); console.log('Deck checks passed');
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
