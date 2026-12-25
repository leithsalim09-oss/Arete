// Run with node tools/checks/topic-history.cjs (needs Playwright). A topic's page (v4/topics.js) leads to its history (v4/history.js): each go
// shows once, newest first, and marks put in on a Space page show there too, change with it and go with it. Its videos are next to it.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const server = http.createServer((req, res) => fs.readFile(path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')), (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(req.url.split('?')[0])] || 'text/html' }); res.end(data); }));

(async () => {
  await new Promise((ok) => server.listen(0, ok)); const browser = await chromium.launch(), errors = [];
  try {
    const p = await (await browser.newContext({ viewport: { width: 1180, height: 820 }, hasTouch: true, serviceWorkers: 'block' })).newPage(); p.on('pageerror', (e) => { if (!/reading 'update'/.test(e.message)) errors.push(e.message); });
    await p.goto(`http://localhost:${server.address().port}/index.html`); await p.waitForFunction(() => window.A && A.v4 && A.state);
    const [id, other] = await p.evaluate(() => {
      const M = A.subject('maths').topics, [t, o] = ['1.8.2 ', '1.8.1 '].map((n) => M.find((x) => x.name.startsWith(n)).id), now = Date.now(), D = 864e5, S = A.state;
      S.papers = [{ id: 'pp', ts: now - 2 * D, subjectId: 'maths', topicId: t, topicIds: [t, o], marks: 30, got: 20, time: 1, limit: 1, matchIds: ['m1', 'm2'], qres: [{ id: 'a', topicId: t, got: 7, marks: 10 }, { id: 'b', topicId: o, got: 13, marks: 20 }] }];
      S.matches = [{ id: 'm1', ts: now - 2 * D, topicId: t, subjectId: 'maths', n: 1, correct: 1, delta: 9, source: 'paper' }, { id: 'm2', ts: now - 2 * D, topicId: o, subjectId: 'maths', n: 2, correct: 1, delta: 4, source: 'paper' }, { id: 'm3', ts: now - D, topicId: t, subjectId: 'maths', n: 5, correct: 4, delta: -3, source: 'ranked', sessionScore: 0.8 }, { id: 'm4', ts: now - 3 * D, topicId: t, subjectId: 'maths', n: 10, correct: 6, delta: 12, source: 'manual' }];
      S.ranked = [{ id: 'r', ts: now - D, subjectId: 'maths', topicId: t, finalPos: 4, out: 0 }]; A.save(); return [t, o];
    });
    const go = async (h) => { await p.evaluate((x) => { location.hash = x; }, h); await p.waitForTimeout(500); }, t = encodeURIComponent(id), rows = () => p.evaluate(() => [...document.querySelectorAll('.hlist li')].map((x) => [x.querySelector('.hw b').innerText, x.querySelector('.hs').firstChild.textContent + ((x.querySelector('.hs i') || {}).innerText || '')].join(' ')));
    const old = ['Qualifying 80%', 'Race sim 7/10', 'Session 6/10'];
    await go('#/wheel?t=' + t); assert.match(await p.innerText('.tgo[href*="#/history"]'), /Done 3 times/); await p.click('[data-act=v4vids]'); assert.ok(await p.isVisible('#tvids a[href^="https://www.youtube.com/watch?v="]'));
    await p.click('.tgo[href*="#/history"]'); await p.waitForSelector('.hlist li'); assert.deepEqual(await rows(), old);
    await go('#/wheel?t=e-the-labour-market&videos=1'); assert.equal(await p.locator('#tvids a').count(), await p.evaluate(() => A.lessons.filter((l) => l.topic === 'e-the-labour-market').length)); assert.equal(await p.locator('a[href*="playlist"]').count(), 0); assert.match(await p.innerText('#tvids'), /Monopsony/);

    await go(`#/space?t=${t}&new=1`); const f = await (await p.waitForSelector('#space.on')).contentFrame(); await f.waitForFunction(() => window.NB && document.body.classList.contains('inside')); await p.waitForTimeout(700);
    const mark = async (got, of) => { await f.click('#marks'); await f.fill('#mgot', String(got)); await f.fill('#mof', String(of)); await f.click('#msave'); };
    await mark(9, 8); assert.match(await f.textContent('#msay'), /more than/); await f.fill('#mgot', '6'); await f.click('#msave'); assert.equal(await f.innerText('.score:not([hidden])'), '6/8');
    await go('#/history?t=' + t); assert.deepEqual(await rows(), ['Space 6/8', ...old]); await p.click('.hlist a[href*="#/space?page="]'); await p.waitForTimeout(600); assert.equal(await f.evaluate(() => document.body.dataset.at), 'write', 'a row opens its page');
    await mark(7, 8); await go('#/history?t=' + t); assert.deepEqual(await rows(), ['Space 7/8', ...old], 'changed, not added again');
    await p.reload(); await p.waitForSelector('.hlist li'); assert.deepEqual(await rows(), ['Space 7/8', ...old], 'still there after a reload');
    await go('#/history?t=' + encodeURIComponent(other)); assert.deepEqual(await rows(), ['Race sim 13/20'], 'a mixed paper gives each topic its own marks');
    assert.deepEqual(errors, []); console.log('Topic history check passed');
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
