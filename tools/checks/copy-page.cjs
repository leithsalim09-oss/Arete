// Copy page on every page you can write on: the real clipboard holds one picture with the question and the writing in it.
// Run with node tools/checks/copy-page.cjs (needs Playwright). SHOTS=<folder> saves the screens and the copied pictures. ONLY=lesson runs one part.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path'), { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png' };
const server = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
const [w, h] = (/^\d+x\d+$/.test(process.argv[2] || '') ? process.argv[2] : '1440x900').split('x').map(Number), SHOTS = process.env.SHOTS, errors = [];
(async () => {
  await new Promise((ok) => server.listen(0, ok)); const url = `http://localhost:${server.address().port}`, b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const open = async () => {
    const c = await b.newContext({ serviceWorkers: 'block', viewport: { width: w, height: h }, deviceScaleFactor: 2 }); await c.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: url }); const p = await c.newPage(); p.setDefaultTimeout(12000);
    await p.route((u) => u.hostname !== 'localhost' && /^http/.test(u.protocol), (r) => r.abort()); await p.route('**/sim/drive.js', (r) => r.abort()); p.on('pageerror', (e) => /reading 'update'/.test(e.message) || errors.push(e.stack)); p.on('dialog', (d) => d.accept());
    await p.goto(url + '/index.html'); await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000 && A.state.cards.length > 500); return p;
  };
  const shot = async (p, n) => { if (SHOTS) { await p.waitForTimeout(500); await p.screenshot({ path: `${SHOTS}/${n}-${w}.png` }); } };
  const line = async (p, box, y = 40, n = 160) => { await p.mouse.move(box.x + 50, box.y + y); await p.mouse.down(); for (let i = 1; i <= 24; i++) await p.mouse.move(box.x + 50 + i * n / 24, box.y + y + Math.sin(i / 2) * 12); await p.mouse.up(); await p.waitForTimeout(60); };
  // presses the button and reads the clipboard. blue: how much writing is in the picture, dark: how much print
  const copied = async (p, f, btn, name, least = 1, print = 1) => {
    await f.evaluate(() => navigator.clipboard.writeText('old')); const t = Date.now(); await btn.click(); await f.locator('#cpnote').waitFor(); const ms = Date.now() - t;
    assert.equal(await f.locator('#cpnote').getAttribute('class'), '', name + ': the browser took it');
    const r = await f.evaluate(async () => { const i = (await navigator.clipboard.read())[0], z = await i.getType('image/png'), m = await createImageBitmap(z), c = document.createElement('canvas'); c.width = m.width; c.height = m.height; const x = c.getContext('2d'); x.drawImage(m, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data; let blue = 0, dark = 0; for (let k = 0; k < d.length; k += 4) { if (d[k + 2] > d[k] + 60) blue++; else if (d[k] < 90) dark++; } return { w: m.width, h: m.height, blue, dark, png: c.toDataURL() }; });
    if (SHOTS) fs.writeFileSync(`${SHOTS}/${name}-copied.png`, Buffer.from(r.png.split(',')[1], 'base64')); console.log(name, r.w + 'x' + r.h, 'writing', r.blue, 'print', r.dark, ms + ' ms');
    assert.ok(r.blue >= least * 300, name + ': the writing is in it'); assert.ok(r.dark >= print * 500, name + ': the question is in it'); assert.equal(await f.locator('.cpsheet').count(), 0); await f.evaluate(() => COPY.shut()); return r;
  };
  const parts = {
    long: async () => { // an answer six pages long comes out in columns, with nothing lost and no line cut through
      const p = await open(), r = await p.evaluate(async () => {
        const S = []; for (let y = 60; y < 9000; y += 62) S.push(Array.from({ length: 60 }, (_, i) => [60 + i * 14, y + Math.sin(i) * 12, 0.42])); const count = (c) => { const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let k = 0; k < d.length; k += 4) if (d[k + 2] > d[k] + 60) n++; return n; };
        const c = await COPY.picture([{ html: '<p>A long one</p>', pad: S }]); return { w: c.width, h: c.height, n: count(c), png: c.toDataURL() }; });
      if (SHOTS) fs.writeFileSync(`${SHOTS}/long-copied.png`, Buffer.from(r.png.split(',')[1], 'base64')); console.log('long', r.w + 'x' + r.h, 'writing', r.n); assert.ok(r.h < r.w * 1.6 && r.w < r.h * 1.6, 'near enough square'); assert.ok(r.n > 100000); await p.context().close();
    },
    round: async () => { for (const sid of ['maths', 'cs']) {
      const p = await open(); await p.evaluate((s) => { const t = A.subject(s).topics.find((x) => A.state.questions.some((q) => q.topicId === x.id && q.style === 'exam' && q.type !== 'mcq')); A.acts.cbGo({ dataset: { t: t.id, k: '' } }); }, sid);
      await p.locator('.pad[data-inked]').waitFor(); await p.locator('.pad[data-q]').evaluate((e) => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(900); /* the page is still sliding in, and takes no pen until it has */ const r = await p.locator('.pad[data-q]').boundingBox(); await line(p, { x: r.x, y: Math.max(r.y, 200) }); await shot(p, 'round-' + sid);
      const a = await copied(p, p, p.locator('.sit [data-act=v4copy]'), 'round-' + sid); await p.locator('[data-act=cbDone]').first().click(); await p.locator('.msc [data-act=v4copy]').waitFor(); await p.waitForTimeout(300); await shot(p, 'round-marking-' + sid); const z = await copied(p, p, p.locator('.msc [data-act=v4copy]'), 'round-marking-' + sid); assert.equal(a.h, z.h); await p.context().close();
    } },
    paper: async () => {
      const p = await open(); await p.evaluate(() => { const id = A.subject('maths').topics.find((t) => A.state.questions.filter((q) => q.topicId === t.id && q.style === 'exam').length > 8).id, pl = A.paperPlan({ subjectId: 'maths', topicIds: [id], sub: '', source: '', marks: 25, grade: 'B' }); A.startPaper(pl, { subjectId: 'maths', topicIds: [id], grade: 'B' }); });
      await p.locator('.sit [data-act=v4view][data-v=split]').click(); await p.locator('.pad[data-q] canvas').first().waitFor(); const pad = p.locator('.pad[data-q]').nth(1); await p.locator('[data-leaf="1"]').evaluate((e) => e.scrollIntoView({ block: 'start' })); await p.waitForTimeout(400); await line(p, await pad.boundingBox(), 160); await shot(p, 'paper');
      const a = await copied(p, p, p.locator('.sit [data-act=v4copy]'), 'paper'); await p.locator('.sit [data-act=pFinish]').click(); await p.locator('[data-leaf="1"] .msc [data-act=v4copy]').waitFor(); await p.waitForTimeout(300); await shot(p, 'paper-marking'); const z = await copied(p, p, p.locator('[data-leaf="1"] .msc [data-act=v4copy]'), 'paper-marking'); assert.equal(a.h, z.h, 'the same question from the marking page'); await p.context().close();
    },
    quali: async () => {
      const p = await open(); await p.evaluate(() => { location.hash = '#/quali'; }); await p.locator('[data-act=qGo]').click(); await p.locator('#sheet .pad[data-inked]').waitFor(); await p.locator('#sheet .pad').evaluate((e) => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(400); const r = await p.locator('#sheet .pad').boundingBox(); await line(p, { x: r.x, y: Math.max(r.y, 200) }, 60); await shot(p, 'quali');
      await copied(p, p, p.locator('.sheetact [data-act=v4copy]'), 'quali'); await p.locator('[data-act=rkDone]').click(); await p.locator('[data-act=rkSubmit]').waitFor(); await shot(p, 'quali-marking'); await copied(p, p, p.locator('.sheetact [data-act=v4copy]'), 'quali-marking'); await p.context().close();
    },
    sim: async () => { for (const sid of ['maths', 'econ']) {
      const p = await open(); await p.evaluate(() => { localStorage.setItem('racesim-view', 'page'); location.hash = '#/papers'; }); const f = await (await p.waitForSelector('#sim')).contentFrame(); await f.waitForFunction(() => window.RACE); await f.waitForSelector('#facts .go');
      await f.locator('#wall button').last().click(); await f.click(`[data-own=sid][data-v=${sid}]`); await f.click('[data-own=marks][data-v="25"]'); await f.click('[data-do=use]'); await f.waitForFunction(() => document.querySelector('#build').hidden && document.querySelector('#facts .go')); await p.waitForTimeout(800); await f.click('[data-do=quali]');
      await f.waitForSelector('.dock [data-do=finish]'); await p.waitForTimeout(500); const pad = f.locator('.bk .pad[data-q]').first(); await pad.evaluate((z) => z.scrollIntoView({ block: 'start' })); const r = await pad.boundingBox(); await line(p, { x: r.x, y: Math.max(r.y, 120) }); await shot(p, 'sim-' + sid);
      await copied(p, f, f.locator('.dock [data-do=copy]'), 'sim-' + sid); await f.click('.dock [data-do=finish]'); await f.waitForSelector('.ms3'); await shot(p, 'sim-marking-' + sid); await copied(p, f, f.locator('.ms3 [data-do=copy]'), 'sim-marking-' + sid);
      if (sid === 'econ') { assert.equal(await f.getByText('Send it to Claude').count(), 0); await f.click('[data-do=share]'); await p.waitForTimeout(200); const t = await f.evaluate(() => navigator.clipboard.readText()); assert.match(t, /^You are a strict/); assert.match(t, /QUESTION\n\S/); assert.match(t, /MARK SCHEME\n\S/); assert.equal(await f.innerText('[data-do=share]'), 'Copied'); }
      await p.context().close();
    } },
    lesson: async () => {
      const p = await open(), id = await p.evaluate(() => { const r = A.taught.take(JSON.stringify({ title: 'Check maths', subject: 'maths', date: '2026-12-26', topics: [A.subject('maths').topics[5].name], parts: [{ name: 'One', teach: [{ heading: 'Completing the square', text: ['Write $x^2+6x$ as $(x+3)^2-9$.'], formula: '\\frac{-b\\pm\\sqrt{b^2-4ac}}{2a}' }], ask: [{ q: ['Solve $x^2+6x+1=0$.'], marks: 3, working: ['$x=-3\\pm2\\sqrt2$'] }] }] })); if (r.error) throw new Error(r.error); return r.lesson.id; });
      await p.evaluate((x) => { location.hash = '#/lesson?id=' + encodeURIComponent(x); }, id); await p.locator('.wb canvas').waitFor(); await p.waitForFunction(() => document.querySelector('.wb .katex')); await p.waitForTimeout(500); await line(p, await p.locator('.wb .pad').boundingBox(), 60); await shot(p, 'lesson-board'); await copied(p, p, p.locator('.wb [data-act=v4copy]'), 'lesson-board');
      await p.evaluate(() => { A.v4.look.board = 'black'; A.render(); }); await p.locator('.paper .pad canvas').waitFor(); await p.waitForTimeout(400); await line(p, await p.locator('.paper .pad').boundingBox(), 60); await shot(p, 'lesson-paper'); await copied(p, p, p.locator('.paper [data-act=v4copy]'), 'lesson-paper'); await p.context().close();
    },
    own: async () => { // a card you added yourself, and Rough paper in the Race sim
      const p = await open(); await p.evaluate(() => { const s = A.subject('econ'), c = A.fc.makeCards({ deck: s.name + '::' + s.topics[0].name, type: 'basic', front: 'What is a merit good?', back: 'A good that is under-consumed in a free market', tags: [], subjectId: 'econ', topicId: s.topics[0].id })[0]; A.state.cards.push(c); location.hash = '#/cards'; A.fc.start('', false, { ids: [c.id], label: 'One' }); });
      await p.locator('#flip .jot[data-inked]').waitFor(); await p.waitForTimeout(700); await p.evaluate(() => { A.v4.book('cards').pads[A.ui.review.cur].push(Array.from({ length: 40 }, (_, i) => [60 + i * 9, 80 + Math.sin(i / 2) * 20, 0.42])); }); await shot(p, 'own-card'); await copied(p, p, p.locator('.sttop [data-act=v4copy]'), 'own-card');
      await p.evaluate(() => { location.hash = '#/papers'; }); const f = await (await p.waitForSelector('#sim')).contentFrame(); await f.waitForSelector('#facts .go'); await f.evaluate(() => WIN.toggle('rough')); await line(p, await f.locator('.win .rough').boundingBox(), 60); await shot(p, 'sim-rough'); await copied(p, f, f.locator('.win .cp'), 'sim-rough', 1, 0); await p.context().close();
    },
    cards: async () => {
      const p = await open(); await p.evaluate(() => { location.hash = '#/cards'; A.fc.start('', false, { ids: ['play-ma-substitution', 'play-cs-hash-purpose'], label: 'Two cards' }); }); const f = await (await p.waitForSelector('#playbox iframe')).contentFrame(); await f.waitForSelector('.fr #check'); await p.waitForTimeout(900); await f.click('#rough');
      await f.click('.rough [data-t=type]'); await p.keyboard.type('u = 2x + 1, so du = 2 dx'); await f.click('.rough [data-t=pen]'); await line(p, await f.locator('.rough .sheetbox').boundingBox(), 150); await shot(p, 'rough'); await copied(p, f, f.locator('.rough [data-k=copy]'), 'rough');
      await f.click('[data-idk]'); await f.locator('.flip.turned').waitFor(); await p.waitForTimeout(800); assert.equal(await f.getByText('Send to Claude').count(), 0); await f.click('.bk [data-copy]'); await p.waitForTimeout(200); const t = await f.evaluate(() => navigator.clipboard.readText()); assert.match(t, /^Teach me this flashcard/); assert.match(t, /MY ROUGH NOTES\nu = 2x/); await shot(p, 'card-copied'); await p.context().close();
    }
  };
  for (const k of Object.keys(parts)) if (!process.env.ONLY || process.env.ONLY === k) try { await parts[k](); } catch (e) { errors.push(k + ': ' + e.stack); }
  await b.close(); server.close(); if (errors.length) { console.error(errors.join('\n\n')); process.exit(1); } console.log('All good');
})();
