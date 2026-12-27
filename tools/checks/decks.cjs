// Run with node tools/checks/decks.cjs (needs Playwright). Pressing a topic on the Cards table, in Every deck or on a topic's page plays its
// cards, whether or not it is in Today, and none of those pages is in the old look. SHOTS=folder keeps pictures.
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
