// Rough notes beside a card: typing and pen, a clean sheet for each card, the old one back with Undo, gone when you close.
// node tools/checks/rough-notes.cjs   (needs Playwright). SHOTS=<folder> saves pictures
const assert = require('node:assert/strict'), http = require('http'), fs = require('fs'), path = require('path');
(async () => {
  const { chromium } = require('playwright'), root = path.join(__dirname, '../..'), TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.woff2': 'font/woff2' };
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' }); r.end(e ? '' : b); }); }).listen(0); await new Promise((d) => srv.once('listening', d));
  const br = await chromium.launch(), at = 'http://localhost:' + srv.address().port, errors = [];
  // a session of three Maths cards in the real app
  const start = async (opt) => {
    const page = await (await br.newContext({ serviceWorkers: 'block', deviceScaleFactor: 2, ...opt })).newPage();  page.setDefaultTimeout(8000);
    await page.route((u) => u.hostname !== 'localhost', (r) => r.abort()); page.on('pageerror', (e) => (/reading 'update'/.test(e.message) && /app\.js/.test(e.stack) ? 0 : errors.push(e.stack)));
    await page.goto(at + '/#/cards'); await page.waitForFunction(() => !!(window.A && A.state && A.playCards && A.state.cards.length > 500));
    await page.evaluate(() => A.fc.start('', false, { ids: ['play-ma-substitution', 'play-ma-line-two', 'play-cs-hash-purpose'], label: 'Three cards' }));
    const f = page.frameLocator('#playbox iframe'); await f.locator('.fr #check').waitFor(); await page.waitForTimeout(900);
    return { page, f, shot: async (n) => { if (process.env.SHOTS) { await page.waitForTimeout(700); await page.screenshot({ path: path.join(process.env.SHOTS, n + '.png') }); } } };
  };
  const ink = (f) => f.locator('.rough canvas').evaluate((c) => { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i]) n++; return n; });
  const apart = async (f) => { const a = await f.locator('.card').boundingBox(), b = await f.locator('.rough').boundingBox(); return a.x + a.width <= b.x; };
  const line = async (page, f, dy) => { const b = await f.locator('.rough .sheetbox').boundingBox(); await page.mouse.move(b.x + 60, b.y + dy); await page.mouse.down(); for (let i = 1; i < 20; i++) await page.mouse.move(b.x + 60 + i * 12, b.y + dy + Math.sin(i / 2) * 14); await page.mouse.up(); await page.waitForTimeout(60); };
  try {
    /* a laptop */
    let { page, f, shot } = await start({ viewport: { width: 1440, height: 900 } });
    const btn = f.locator('#rough'), box = f.locator('.rough'), notes = f.locator('.rough textarea'), t = (k) => f.locator(`.rough [data-t=${k}]`), k = (n) => f.locator(`.rough [data-k=${n}]`), card = () => f.locator('.fr .dn').innerText();
    assert.equal(await box.isVisible(), false); await shot('1-laptop-closed');
    await btn.click(); assert.ok(await apart(f), 'the card and the sheet are side by side');
    assert.equal(await notes.evaluate((e) => e === document.activeElement), true, 'a laptop is ready to type');
    await page.keyboard.type('u = 2x + 1, du = 2 dx'); await page.keyboard.press('Enter'); await page.keyboard.type('12');
    assert.equal(await f.locator('.flip.turned').count(), 0, 'Enter in the notes does not check the card'); assert.equal(await notes.inputValue(), 'u = 2x + 1, du = 2 dx\n12'); await shot('2-laptop-typed');
    await t('pen').click(); await line(page, f, 150); await line(page, f, 210); const two = await ink(f); assert.ok(two > 500); await shot('2-laptop-pen');
    await k('undo').click(); const one = await ink(f); assert.ok(one > 0 && one < two, 'Undo takes off one line');
    await k('clear').click(); assert.equal(await ink(f), 0); assert.equal(await notes.inputValue(), ''); await k('clear').click(); assert.equal(await ink(f), one, 'Put back'); assert.match(await notes.inputValue(), /du = 2 dx/);
    await k('close').click(); assert.equal(await box.isVisible(), false); await btn.click(); assert.equal(await ink(f), one, 'closing the sheet keeps it');
    /* marked, then the next card has a clean sheet that is still open, and Undo brings the first one back */
    const first = await card(); await f.locator('[data-idk]').click(); await f.locator('.flip.turned').waitFor(); assert.equal(await ink(f), one, 'still there beside the marks'); await shot('3-laptop-marked');
    await f.locator('#nx').click(); await f.locator('.flip:not(.turned) #check').waitFor(); await page.waitForTimeout(600);
    assert.equal(await box.isVisible(), true); assert.equal(await ink(f), 0, 'a clean sheet'); assert.equal(await notes.inputValue(), '');
    await f.locator('#undo').click(); await page.waitForTimeout(800); assert.equal(await card(), first); assert.equal(await ink(f), one, 'the last card has its sheet back');
    await t('rub').click(); await line(page, f, 150); assert.equal(await ink(f), 0, 'the rubber');
    await f.locator('#x').click(); await page.waitForTimeout(300);
    await page.evaluate(() => A.fc.start('', false, { ids: ['play-ma-substitution'], label: 'One card' })); await f.locator('.fr #check').waitFor(); assert.equal(await box.isVisible(), false); await btn.click(); assert.equal(await notes.inputValue(), '', 'nothing is kept once you close the cards');
    await page.context().close();

    /* an iPad, on its side and upright: starts on the pen. A Pencil turns Finger off, and then a hand leaves no mark */
    for (const [name, w, h] of [['ipad', 1180, 820], ['ipad-upright', 820, 1180], ['phone', 390, 844]]) {
      ({ page, f, shot } = await start({ viewport: { width: w, height: h }, hasTouch: true, isMobile: true }));
      await f.locator('#rough').tap(); await page.waitForTimeout(400); assert.equal(await f.locator('.rough').getAttribute('data-tool'), 'pen');
      if (w >= 1000) assert.ok(await apart(f), name);
      assert.ok(await f.locator('body').evaluate((b) => b.scrollWidth <= innerWidth), name + ' does not scroll sideways');
      const fits = await f.locator('.rough header').evaluate((e) => e.scrollWidth <= e.clientWidth); assert.ok(fits, name + ': the buttons fit');
      const draw = (type, y) => f.locator('.rough canvas').evaluate((c, [pt, dy]) => { const r = c.parentNode.parentNode.getBoundingClientRect(), go = (n, i) => c.dispatchEvent(new PointerEvent(n, { bubbles: true, pointerId: pt === 'pen' ? 7 : 8, pointerType: pt, pressure: 0.5, buttons: 1, clientX: r.x + 50 + i * 9, clientY: r.y + dy + Math.sin(i / 2) * 12 })); c.setPointerCapture = () => {}; go('pointerdown', 0); for (let i = 1; i < 24; i++) go('pointermove', i); go('pointerup', 24); }, [type, y]);
      await draw('touch', 60); const a = await ink(f); assert.ok(a > 0, name + ': a finger writes until a Pencil is used');
      await draw('pen', 120); const b = await ink(f); assert.ok(b > a); await draw('touch', 180); assert.equal(await ink(f), b, name + ': then a hand leaves no mark'); await page.waitForTimeout(100);
      assert.equal(await f.locator('.rough [data-k=finger]').isVisible(), false); await shot('4-' + name); await page.context().close();
    }
    assert.deepEqual(errors, []); console.log('rough notes: all good');
  } finally { await br.close(); srv.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
