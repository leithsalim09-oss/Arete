// Run with node tools/checks/swipe.cjs (needs Playwright). The books in Mocks and in Space turn with a finger, a mouse drag, a trackpad and
// the arrow keys, one page at a time, and a swipe never opens what it started on. SHOTS=folder keeps pictures.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const server = http.createServer((req, res) => { const f = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); res.end(data); }); });

(async () => {
  await new Promise((ok) => server.listen(0, ok)); const url = `http://localhost:${server.address().port}/index.html`, browser = await chromium.launch(), errors = [];
  const book = async (name, start) => {
    const c = await browser.newContext({ serviceWorkers: 'block', viewport: { width: 1180, height: 820 }, hasTouch: true }), p = await c.newPage(), t = await c.newCDPSession(p); p.on('pageerror', (e) => errors.push(name + ': ' + e.message));
    const f = await start(p), left = () => f.evaluate(() => document.querySelector('.tome .pgr').innerText.replace(/\s+/g, ' ').slice(0, 200)), rest = async () => { await f.waitForFunction(() => !document.querySelector('.lf') && !document.querySelector('.opening')); await p.waitForTimeout(80); return left(); }, where = () => f.evaluate(() => location.hash + document.body.dataset.at);
    const drag = async (dx, x = 700, y = 420) => { await p.mouse.move(x, y); await p.mouse.down(); await p.mouse.move(x + dx, y + 6, { steps: 8 }); await p.mouse.up(); return rest(); };
    const finger = async (dx, dy = 5, x = 700, y = 420) => { const s = (type, k) => t.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x: x + dx * k, y: y + dy * k }] }); await s('touchStart', 0); for (let i = 1; i <= 8; i++) await s('touchMove', i / 8); await s('touchEnd'); return rest(); };
    const one = await rest(), at = await where(); if (process.env.SHOTS) await p.screenshot({ path: `${process.env.SHOTS}/${name}.png` });
    const two = await finger(-220); assert.notEqual(two, one, 'a finger turns it'); assert.equal(await finger(220), one, 'and back'); assert.equal(await finger(220), one, 'nothing before the first page');
    assert.equal(await drag(-200), two, 'so does the mouse'); assert.equal(await drag(200), one); assert.equal(await finger(4, -200), one, 'a scroll does not');
    const pad = (d) => f.evaluate((x) => { const l = document.querySelector('.tome .pgr'); let kept = 0; for (let i = 0; i < 25; i++) kept += l.dispatchEvent(new WheelEvent('wheel', { deltaX: x, deltaY: 1, bubbles: true, cancelable: true })); return kept; }, d); assert.equal(await pad(24), 0, 'the browser does not go back a page'); assert.equal(await rest(), two, 'a long trackpad swipe turns one page'); await p.waitForTimeout(250); await pad(-24); assert.equal(await rest(), one);
    await p.keyboard.press('ArrowRight'); assert.equal(await rest(), two); await p.keyboard.press('ArrowLeft'); assert.equal(await rest(), one); await f.click('.turn.r'); assert.equal(await rest(), two); await f.click('.turn.l'); assert.equal(await rest(), one);
    assert.equal(await where(), at, 'nothing opened on the way'); return { p, f, rest, drag, finger, c };
  };
  try {
    const mocks = await book('mocks', async (p) => { await p.goto(url + '#/test'); await p.waitForSelector('.b4[data-mk=maths]'); await p.click('.b4[data-mk=maths]'); await p.waitForSelector('.tome .ct'); return p.mainFrame(); }); await mocks.c.close(); console.log('ok mocks');
    const s = await book('space', async (p) => { await p.goto(url + '#/space'); await p.waitForSelector('#space.on'); const f = await (await p.$('#space')).contentFrame(); await f.waitForFunction(() => window.NB && document.body.dataset.at === 'sky'); await f.click('[data-book=maths]'); await f.waitForSelector('.tome .ct'); return f; });
    await s.finger(-220); const name = await s.f.evaluate(() => document.querySelector('.pgr .nm span').innerText); await s.f.click('.pgr .nm'); await s.rest(); assert.equal(await s.f.innerText('.pgl h1'), name, 'a tap still opens'); await s.finger(220); assert.equal(await s.f.innerText('.pgl h1').catch(() => 'Maths'), 'Maths', 'a swipe goes back to the contents'); console.log('ok space');
    assert.deepEqual(errors, []); console.log('Swipe checks passed');
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
