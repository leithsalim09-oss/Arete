// Run with node tools/checks/space-pen.cjs (needs Playwright). Space must never stop taking the pen: a Pencil lift that the browser never
// reports, a finger that is lost, one very long stroke. Also: the stroke looks the same while it is written as after, and Areté's own
// sync waits while the pen is moving (docs/v4.md, Space).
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
  const browser = await chromium.launch(), errors = [], c = await browser.newContext({ serviceWorkers: 'block', viewport: { width: 1180, height: 820 }, deviceScaleFactor: 2, hasTouch: true }), p = await c.newPage(); p.on('pageerror', (e) => errors.push(e.message));
  await p.goto(`http://localhost:${server.address().port}/index.html#/space`); await p.waitForSelector('#space.on'); const f = await (await p.$('#space')).contentFrame(); await f.waitForFunction(() => window.NB && document.body.dataset.at === 'sky'); await f.click('#newSky'); await p.waitForTimeout(300);
  await f.evaluate(() => {
    window.ev = (n, x, y, o = {}) => document.querySelector('.sheaf.now .sheet').dispatchEvent(new PointerEvent(n, { bubbles: true, cancelable: true, pointerId: 5, pointerType: 'pen', pressure: n === 'pointerup' ? 0 : 0.5, buttons: n === 'pointerup' ? 0 : 1, clientX: x, clientY: y, ...o }));
    window.stroke = (y, id, up = true) => { ev('pointerdown', 400, y, { pointerId: id }); for (let i = 1; i < 20; i++) ev('pointermove', 400 + i * 4, y + Math.sin(i) * 8, { pointerId: id }); if (up) ev('pointerup', 480, y, { pointerId: id }); };
    window.count = () => NB.ink.page.s.length; window.canvas = () => [...document.querySelectorAll('.sheaf.now .tiles canvas')];
  });

  // the lift never comes. What was written is kept, and the next stroke works
  assert.deepEqual(await f.evaluate(() => { stroke(300, 11, false); const held = NB.ink.busy; stroke(350, 12); stroke(400, 13); return [held, count(), NB.ink.busy]; }), [true, 3, false], 'writing after a lost lift');
  // the same Pencil comes back only hovering over the page
  assert.deepEqual(await f.evaluate(() => { stroke(450, 14, false); ev('pointermove', 700, 700, { pointerId: 14, buttons: 0, pressure: 0 }); return [count(), NB.ink.busy, NB.ink.page.s[3].b[2] < 500]; }), [4, false, true], 'hovering is not writing');
  // Areté goes to the background in the middle of a stroke
  assert.deepEqual(await f.evaluate(() => { stroke(500, 15, false); Object.defineProperty(document, 'hidden', { value: true, configurable: true }); document.dispatchEvent(new Event('visibilitychange')); delete document.hidden; return [count(), NB.ink.busy]; }), [5, false], 'going to the background');
  // a finger can scroll again once that pen has been quiet for a while
  await f.evaluate(() => stroke(550, 16, false)); const cdp = await c.newCDPSession(p), touch = (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map(([x, y], id) => ({ x, y, id })) });
  const swipe = async () => { const a = await f.evaluate(() => document.querySelector('#view').scrollTop); await touch('touchStart', [[600, 600]]); for (let i = 1; i < 12; i++) await touch('touchMove', [[600, 600 - i * 20]]); await touch('touchEnd', []); await p.waitForTimeout(300); return await f.evaluate(() => document.querySelector('#view').scrollTop) - a; };
  await p.waitForTimeout(3200); assert.ok(await swipe() > 100, 'a finger scrolls after a lost lift'); assert.equal(await f.evaluate(() => count()), 6);
  // a finger whose lift is lost is not counted as half of a pinch the next time
  await f.evaluate(() => { document.querySelector('#view').scrollTop = 0; ev('pointerdown', 500, 500, { pointerId: 900, pointerType: 'touch', width: 10, height: 10 }); }); await touch('touchStart', [[300, 760]]); await touch('touchEnd', []); await p.waitForTimeout(200); const z = await f.evaluate(() => NB.ink.zoom); assert.ok(await swipe() > 100, 'one finger still scrolls'); assert.equal(await f.evaluate(() => NB.ink.zoom), z);
  await f.evaluate(() => { document.querySelector('#view').scrollTop = 0; }); await p.waitForTimeout(700);

  // one very long stroke: no slower at the end than at the start, and the same shape while it is written as when it is down
  const long = await f.evaluate(async () => {
    while (count()) NB.ink.undo(); // on a clean page: going back and forth over writing rubs it out
    const at = (i) => [350 + (i * 3) % 460, 340 + Math.sin(i / 5) * 80]; ev('pointerdown', ...at(0), { pointerId: 20 }); const t = performance.now(); for (let i = 1; i < 1500; i++) ev('pointermove', ...at(i), { pointerId: 20 }); const ms = performance.now() - t;
    const r = document.querySelector('#view').getBoundingClientRect(), px = (list) => { const o = document.createElement('canvas'); o.width = 1180; o.height = 500; const x = o.getContext('2d', { willReadFrequently: true }); list.forEach((v) => { const b = v.getBoundingClientRect(); x.drawImage(v, b.left - r.left, b.top - r.top, b.width, b.height); }); return x.getImageData(0, 230, 1180, 140).data; };
    const during = px([...canvas(), document.querySelector('#wet'), document.querySelector('#live')]); const t2 = performance.now(); ev('pointerup', ...at(1499), { pointerId: 20 }); const after = px(canvas()), up = performance.now() - t2; let off = 0, ink = 0; for (let i = 3; i < after.length; i += 4) { if (after[i] > 128) ink++; if (Math.abs(after[i] - during[i]) > 100) off++; }
    return { ms, up, off, ink };
  });
  assert.ok(long.ms < 3000, `1,500 points took ${Math.round(long.ms)} ms`); assert.ok(long.up < 3000, `putting it down took ${Math.round(long.up)} ms`); assert.ok(long.ink > 5000 && long.off < long.ink * 0.01, `${long.off} of ${long.ink} pixels moved when the pen was lifted`);
  assert.equal(await f.evaluate(() => { const w = document.querySelector('#wet'), d = w.getContext('2d').getImageData(0, 0, w.width, w.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i]) n++; return n; }), 0, 'nothing is left on the wet layer');

  // a full page is slow to save, so it is not saved at every stroke, never with the pen down, and still once you pause
  const saves = await f.evaluate(async () => {
    const o = IDBObjectStore.prototype.put, was = NB.ink.page.s, wait = (ms) => new Promise((ok) => setTimeout(ok, ms)); let n = 0, down = 0;
    IDBObjectStore.prototype.put = function (...a) { if (this.name === 'pages') { n++; if (NB.ink.busy) down++; const t = performance.now(); while (performance.now() - t < 100); } return o.apply(this, a); };
    stroke(620, 40); await wait(400); const first = n; // now it knows that saving is slow
    for (let i = 0; i < 12; i++) { ev('pointerdown', 400, 600, { pointerId: 41 + i }); for (let k = 1; k < 8; k++) { ev('pointermove', 400 + k * 5, 600 + k, { pointerId: 41 + i }); await wait(16); } ev('pointerup', 440, 610, { pointerId: 41 + i }); await wait(200); }
    const during = n - first; await wait(2000); const after = n - first - during; IDBObjectStore.prototype.put = o; NB.ink.commit({ s: was }); return { first, during, down, after };
  });
  assert.equal(saves.first, 1); assert.equal(saves.down, 0, 'saved with the pen down'); assert.ok(saves.during <= 1, `${saves.during} slow saves in 12 strokes`); assert.ok(saves.after >= 1, 'saved once you pause');

  // Areté's own sync asks whether the pen is down
  await f.evaluate(() => stroke(600, 30, false)); assert.equal(await p.evaluate(() => A.penDown()), true); await f.evaluate(() => ev('pointerup', 480, 600, { pointerId: 30 })); await p.waitForTimeout(2800); assert.equal(await p.evaluate(() => A.penDown()), true, 'still thinking, so not yet'); await p.waitForTimeout(7800); assert.equal(await p.evaluate(() => A.penDown()), false);
  // back and the tools start from the top left
  const box = (s) => f.evaluate((q) => { const b = document.querySelector(q).getBoundingClientRect(); return [b.left, b.right, b.top]; }, s), back = await box('#toSky'), tools = await box('.tools'), topic = await box('#topic'); assert.ok(back[0] < 30 && tools[0] < 90 && tools[0] >= back[1] && topic[0] >= tools[1] && tools[2] < 20);
  await f.click('#toSky'); await f.waitForFunction(() => document.body.dataset.at === 'sky');
  assert.deepEqual(errors, []); await browser.close(); server.close(); console.log('Space keeps taking the pen.', long);
})().catch((e) => { console.error(e); process.exit(1); });
