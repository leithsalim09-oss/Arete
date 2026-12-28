// Run with node tools/checks/throw-away.cjs (needs Playwright). Throws away unfinished papers in the real app and checks that the paper
// and its writing go, and that nothing is marked or rated (docs/topic-papers.md). SHOTS=<folder> also saves pictures.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..');
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const server = http.createServer((req, res) => {
  const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});

(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const url = `http://localhost:${server.address().port}/index.html`, browser = await chromium.launch(), errors = [];
  let yes = true, asked = 0;
  const p = await (await browser.newContext({ serviceWorkers: 'block', viewport: { width: 1180, height: 820 } })).newPage();
  p.on('pageerror', (e) => errors.push(e.message)); p.on('dialog', (d) => { asked++; return yes ? d.accept() : d.dismiss(); });
  const shot = async (n) => { if (process.env.SHOTS) { await p.waitForTimeout(500); await p.screenshot({ path: path.join(process.env.SHOTS, n + '.png') }); } };
  const hash = (h) => p.waitForFunction((x) => location.hash === x, h);
  const running = () => p.evaluate(() => !!(A.paperInProgress() || localStorage.getItem('arete.paper')));
  const saved = () => p.evaluate(() => ({ papers: A.state.papers || [], matches: A.state.matches, ratings: A.state.ratings, sprints: A.state.sprints, seen: A.state.questions.filter((q) => q.lastSeen || q.miss || q.n).map((q) => q.id) }));
  const ink = () => p.evaluate(() => new Promise((ok) => { const r = indexedDB.open('arete-ink', 1); r.onupgradeneeded = () => r.result.createObjectStore('ink', { keyPath: 'id' }); r.onsuccess = () => { const g = r.result.transaction('ink').objectStore('ink').getAllKeys(); g.onsuccess = () => { r.result.close(); ok(g.result.filter((k) => k.startsWith('paper:')).length); }; }; }));
  const start = async () => { await p.evaluate(() => { location.hash = '#/papers/list'; }); await p.click('[data-act=v4start]'); await hash('#/papers/sit'); };
  const write = async () => { const pad = await p.waitForSelector('.pad[data-inked]'); await pad.evaluate((c) => c.scrollIntoView({ block: 'start' })); await p.waitForTimeout(300); const r = await pad.boundingBox(), y = Math.max(r.y + 40, 200); await p.mouse.move(r.x + 60, y); await p.mouse.down(); await p.mouse.move(r.x + 160, y + 20, { steps: 8 }); await p.mouse.up(); };

  await p.goto(url); await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000);
  await start(); const before = await saved();

  // while sitting it: saying no keeps it, saying yes takes it and its writing
  await write(); await p.waitForTimeout(900); assert.equal(await ink(), 1);
  yes = false; await p.click('.sit [data-act=v4drop]'); assert.equal(asked, 1); assert.ok(await running(), 'no keeps the paper'); await shot('sit');
  await write(); // a stroke that is still waiting to be saved must not bring the writing back
  yes = true; await p.click('.sit [data-act=v4drop]'); await hash('#/papers/list'); assert.ok(!(await running())); await p.waitForTimeout(900); assert.equal(await ink(), 0, 'its writing is gone');
  assert.equal(await p.locator('[data-act=v4drop]').count(), 0);

  // while marking it
  await start(); await p.evaluate(() => A.acts.pFinish()); await hash('#/papers/mark'); await p.click('[data-act=pAll]'); await shot('mark');
  await p.click('.sit [data-act=v4drop]'); await hash('#/papers/list'); assert.ok(!(await running()));

  // from its card on the Race sim page
  await start(); await p.evaluate(() => { location.hash = '#/papers/list'; }); await p.waitForSelector('div.offer'); await p.locator('div.offer [data-act=v4drop]').scrollIntoViewIfNeeded(); await shot('card');
  for (const w of [1440, 390]) { await p.setViewportSize({ width: w, height: 844 }); await shot('card-' + w); }
  await p.setViewportSize({ width: 1180, height: 820 });
  await p.click('div.offer [data-act=v4drop]'); await p.waitForSelector('div.offer', { state: 'detached' }); assert.ok(!(await running()));
  await p.reload(); await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000); assert.ok(!(await running()), 'it stays gone');

  // a topic drill goes back to Mocks
  await p.evaluate(() => { location.hash = '#/wheel?t=' + A.subject('maths').topics.find((t) => t.name.startsWith('1.8.7 ')).id; });
  await p.waitForSelector('.tdo .go.big'); await p.evaluate(() => A.v4.drill('maths', A.parseRoute().q.t, 10, 'B')); await hash('#/papers/sit'); const shape = await p.evaluate(() => A.paperInProgress().shape);
  await p.click('.sit [data-act=v4drop]'); await hash(shape ? '#/test?subject=maths' : '#/papers/list');
  assert.deepEqual(await saved(), before, 'nothing was marked or rated');

  // the bar fits on small screens
  await start();
  for (const [w, h] of [[1440, 900], [1024, 768], [820, 1180], [390, 844]]) {
    await p.setViewportSize({ width: w, height: h }); await p.waitForTimeout(200);
    const over = await p.evaluate(() => { const s = document.querySelector('.sit').getBoundingClientRect(); return [...document.querySelectorAll('.sit button')].filter((b) => { const r = b.getBoundingClientRect(); return r.width && (r.right > s.right + 1 || r.left < s.left - 1); }).map((b) => b.textContent); });
    await shot('sit-' + w); assert.deepEqual(over, [], 'the bar fits at ' + w);
  }
  await p.click('.endbar [data-act=v4drop]'); await hash('#/papers/list'); assert.ok(!(await running()), 'a phone has the button at the end of the paper');
  assert.deepEqual(errors, []);
  await browser.close(); server.close(); console.log('throw-away: all good');
})().catch((e) => { console.error(e); process.exit(1); });
