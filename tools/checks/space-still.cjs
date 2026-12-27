// Run with node tools/checks/space-still.cjs (needs Playwright). The sky behind the books in Space holds still: nothing on it moves by
// itself or with the mouse, only the stars dim and brighten a little, slowly. Drags still move it.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css' };
const server = http.createServer((req, res) => fs.readFile(path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')), (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(req.url.split('?')[0])] || 'application/octet-stream' }); res.end(data); }));
(async () => {
  await new Promise((ok) => server.listen(0, ok)); const browser = await chromium.launch();
  try {
    const p = await (await browser.newContext({ viewport: { width: 900, height: 600 } })).newPage(), errors = []; p.on('pageerror', (e) => errors.push(e.message));
    await p.goto(`http://localhost:${server.address().port}/space/none.html`);
    await p.setContent(`<body style="margin:0"><div id="h"><canvas style="position:fixed;inset:0;width:100%;height:100%"></canvas></div>`);
    // the same moment of the sky, drawn at a chosen time and mouse place
    await p.evaluate(() => { window.requestAnimationFrame = (f) => { window.next = f; return 1; }; window.cancelAnimationFrame = () => {}; const get = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, o) { return get.call(this, k, { ...o, preserveDrawingBuffer: true }); }; });
    for (const f of ['cosmos', 'sky']) await p.addScriptTag({ url: `/space/${f}.js` });
    await p.evaluate(() => { window.sky = Sky(document.querySelector('canvas'), document.querySelector('#h'), () => ({ l: 0, t: 0, r: innerWidth, b: innerHeight }), { move() {}, busy: () => false }); sky.run(true); });
    await p.waitForFunction(() => window.PANORAMA === null); await p.waitForTimeout(1500);
    const at = (t) => p.evaluate((x) => { const c = document.querySelector('canvas'), g = c.getContext('webgl'); next(x); const b = new Uint8Array(c.width * c.height * 4); g.readPixels(0, 0, c.width, c.height, g.RGBA, g.UNSIGNED_BYTE, b); return Array.from(b.filter((_, i) => i % 4 === 1)); }, t);
    const apart = (a, b) => a.reduce((n, v, i) => n + (Math.abs(v - b[i]) > 6), 0) / a.length; // the share of the picture that is different
    let t = 10000; for (let i = 0; i < 100; i++) await p.evaluate((x) => next(x), t += 16);
    const one = await at(t += 16), soon = await at(t += 50); console.log('changed after 50 ms', apart(one, soon));
    let far = 0; for (let i = 0; i < 5; i++) far = Math.max(far, apart(one, await at(t += 1370))); console.log('changed over 7 s', far);
    await p.mouse.move(20, 20); await p.mouse.move(880, 580); for (let i = 0; i < 60; i++) await p.evaluate((x) => next(x), t += 50); const lean = apart(one, await at(t += 16)); console.log('changed with the mouse', lean);
    assert.ok(one.some((v) => v > 40), 'there is a sky'); assert.ok(apart(one, soon) < 0.0005 && far < 0.01 && lean < 0.01, 'the sky holds still');
    await p.mouse.down(); await p.mouse.move(600, 400, { steps: 5 }); await p.mouse.up(); assert.ok(apart(one, await at(t += 16)) > lean + 0.005, 'a drag moves it'); assert.deepEqual(errors, []); console.log('Space still check passed');
  } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
