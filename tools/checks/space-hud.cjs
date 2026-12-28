// Run with node tools/checks/space-hud.cjs (needs Playwright). Clearing the HUD in Space leaves only the page, writing still works, nothing is
// lost, and one button (or Escape) brings everything back. Give a folder to save pictures in it.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), out = process.argv[2];
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const server = http.createServer((req, res) => {
  const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); });
});

(async () => {
  await new Promise((ok) => server.listen(0, ok));
  const browser = await chromium.launch(), errors = [];
  const run = async (name, width, height, touch) => {
    const c = await browser.newContext({ serviceWorkers: 'block', viewport: { width, height }, deviceScaleFactor: 2, hasTouch: touch, isMobile: touch }), p = await c.newPage(); p.on('pageerror', (e) => errors.push(e.message)); const shot = (n) => (out ? p.screenshot({ path: path.join(out, `${name}-${n}.png`) }) : null);
    await p.goto(`http://localhost:${server.address().port}/index.html#/space`); await p.waitForSelector('#space.on'); const f = await (await p.$('#space')).contentFrame(); await f.waitForFunction(() => window.NB && document.body.dataset.at === 'sky'); await f.click('#newSky'); await p.waitForTimeout(600);
    const seen = () => f.evaluate(() => ['#write>.bar', '#dock', '#untuck', '#steps', '#peek', '#zoom', '.win', '#back'].filter((s) => { const e = document.querySelector(s); return e && e.checkVisibility({ visibilityProperty: true }); }));
    const write = async (y) => { const x = width / 2; await p.mouse.move(x, y); await p.mouse.down(); for (let i = 1; i < 12; i++) await p.mouse.move(x + i * 8, y + Math.sin(i) * 9); await p.mouse.up(); }, count = () => f.evaluate(() => NB.ink.page.s.length);
    await write(300); await f.click('#calcb'); await p.waitForTimeout(500); await shot('before'); assert.deepEqual(await seen(), ['#write>.bar', '#dock', '.win'], name);
    const bar = await f.evaluate(() => ({ over: document.querySelector('#write>.bar').scrollWidth > innerWidth, clash: document.querySelector('.tools').getBoundingClientRect().bottom <= document.querySelector('.out').getBoundingClientRect().top || document.querySelector('.tools').getBoundingClientRect().right <= document.querySelector('.out').getBoundingClientRect().left || document.querySelector('.tools').getBoundingClientRect().top >= document.querySelector('.out').getBoundingClientRect().bottom, right: Math.round(document.querySelector('#copy').getBoundingClientRect().right) })); assert.ok(!bar.over && bar.clash && bar.right <= width, `${name}: the bar still fits ${JSON.stringify(bar)}`);
    await f.click('#clear'); await p.waitForTimeout(400); assert.deepEqual(await seen(), ['#back'], `${name}: only the page is left`); assert.equal(await f.evaluate(() => document.querySelector('#view').clientHeight), height);
    await write(420); assert.equal(await count(), 2); await shot('cleared');
    await f.click('#back'); await p.waitForTimeout(300); assert.deepEqual(await seen(), ['#write>.bar', '#dock', '.win'], `${name}: it all comes back`); assert.equal(await count(), 2);
    await f.click('#clear'); await p.keyboard.press('Escape'); assert.deepEqual(await seen(), ['#write>.bar', '#dock', '.win'], `${name}: Escape brings it back too`);
    await f.click('#toSky'); await f.waitForFunction(() => document.body.dataset.at === 'sky' && document.querySelector('.b4')); await f.click('#newSky'); await p.waitForTimeout(300); assert.ok((await seen()).includes('#write>.bar'));
    assert.equal(await f.evaluate(() => document.getAnimations().filter((a) => a.playState === 'running' && document.querySelector('#sky').contains(a.effect.target)).length), 0, 'the books are still while you write'); await c.close();
  };
  await Promise.all([run('laptop', 1440, 900, false), run('ipad', 1180, 820, true), run('narrow', 1000, 760, true)]);
  assert.deepEqual(errors, []); await browser.close(); server.close(); console.log('The HUD clears and comes back.');
})().catch((e) => { console.error(e); process.exit(1); });
