/* Qualifies, races, sits, marks and finishes a paper in each subject and checks the marks add up. node check.cjs 1440x900 [maths|cs|econ] */
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'), root = __dirname;
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.webp': 'image/webp','.svg':'image/svg+xml', '.woff2': 'font/woff2' };
const s = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')); fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); });
const [w, h] = (process.argv[2] || '1440x900').split('x').map(Number); let bad = 0; const fail = (...m) => { bad++; console.log('FAIL', ...m); };
(async () => {
  await new Promise((k) => s.listen(0, k)); const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await (await b.newContext({ viewport: { width: w, height: h }, reducedMotion: 'reduce' })).newPage(); p.setDefaultTimeout(6000);
  p.on('pageerror', (e) => fail(e.message)); p.on('console', (m) => m.type() === 'error' && fail(m.text(), m.location().url));
  const tx = (q) => p.locator(q).first().innerText(), tools = { maths: 3, econ: 2, cs: 1 }; // stands in for Claude on Economics essays: it fails first, so the mark goes in by hand, then it marks
  await p.addInitScript(() => { window.__ai = 'fail'; window.__sent = []; const f = Object.assign(async () => ({}), { limits: async () => ({ images: { maxCount: 5 } }), json: async (t, o) => { window.__sent.push(o.images.length); await new Promise((r) => setTimeout(r, 60)); if (window.__ai === 'fail') throw { code: 'rate_limited' }; return { marks: (t.match(/AWARD HERE/g) || []).map(() => 5), good: 'You <b>used</b> the extract.', next: 'Draw the diagram.' }; } }); window.claude = { use: async () => f }; }); await p.goto(`http://localhost:${s.address().port}/`); await p.waitForFunction(() => window.RACE && RACE.drive() && (RACE.drive().stop = true), null, { timeout: 20000 }); // the drive is drawn only where it is looked at: there is no graphics card here
  for (const [sid, m, g] of [['maths', 100, 'A*'], ['cs', 25, 'B'], ['econ', 75, 'A']].filter((x) => !process.argv[3] || x[0] === process.argv[3])) {
    await p.waitForSelector('#facts .go'); if (await p.locator('#wall button').count() !== 4) fail('papers on the screen'); await p.click('[data-pick="3"]'); await p.click(`[data-own=sid][data-v=${sid}]`); await p.click(`[data-own=marks][data-v="${m}"]`); await p.click(`[data-own=rank][data-v="${g}"]`);
    await p.locator('.tops [aria-pressed=false]').first().click(); await p.click('[data-do=use]'); await p.waitForTimeout(300);
    // qualifying comes first: three laps with full marks put you in the top ten, and the race starts from there
    if (await p.locator('[data-do=grid]').count()) fail('raced without qualifying', sid); await p.click('[data-do=quali]'); let place = '';
    for (let i = 0; i < 3; i++) {
      await p.waitForSelector('.dock [data-do=finish]'); if (await p.locator('.cars [data-k]:not([hidden])').count() !== [22, 16, 10][i]) fail('cars in the session', sid, i); if (sid === 'cs' && i === 1) { await p.click('[data-split="1"]'); if (await p.locator('.bk .pg').count() !== 2 || await p.locator('.cars').isVisible()) fail('split view', sid); await p.click('[data-split="0"]'); }
      if (sid === 'econ') { const r = await p.locator('.pad').boundingBox(); await p.mouse.move(r.x + 40, r.y + 20); await p.mouse.down(); await p.mouse.move(r.x + 140, r.y + 30, { steps: 5 }); await p.mouse.up(); } await p.click('.dock [data-do=finish]'); if (sid === 'econ') { await p.waitForSelector('.ai .step'); if (await p.locator('.note, .lvl, .pt').count()) fail('an essay shows its mark scheme'); } await p.evaluate(() => { document.querySelectorAll('.ms3 .pt').forEach((x) => x.click()); document.querySelectorAll('.ms3 [data-step="1"]').forEach((x) => { for (let n = 0; n < 25; n++) x.click(); }); });
      place = (await tx('#place')).match(/^P\d+/)[0]; if (place !== 'P1') fail('a perfect quick lap is not first', sid, i, place); if (sid === 'econ' && i === 0) { await p.evaluate(() => { document.querySelectorAll('.ms3 [aria-pressed=true]').forEach((x) => x.click()); document.querySelectorAll('.ms3 [data-step="-1"]').forEach((x) => { for (let n = 0; n < 25; n++) x.click(); }); }); place = (await tx('#place')).match(/^P\d+/)[0]; if (+place.slice(1) < 17) fail('no marks still goes through', place); }
      await p.click('[data-do=settle]'); if (await p.evaluate(() => document.body.dataset.view) === 'grid') break;
    }
    await p.waitForSelector('.bk .cov', { timeout: 15000 }); if (!await p.evaluate(async () => { const m = document.querySelector('.bk .cov .xc img'); return !!m && m.decode().then(() => m.naturalWidth > 0, () => false); })) fail('no front cover', sid); const from = await p.evaluate(() => 'P' + (RACE.paper().start.indexOf(-1) + 1)); if (from !== place) fail('grid place', sid, place, from);
    // flick through: the button, the arrow keys, a drag, and back
    const at = () => p.evaluate(() => RACE.book().at()), N = await p.locator('.tower button').count(); await p.click('[data-do=next]'); await p.keyboard.press('ArrowRight'); if (await at() !== 2) fail('turning pages', sid, await at());
    { const z = await p.locator('.bk').boundingBox(), y = z.y + 14; await p.mouse.move(z.x + 60, y); await p.mouse.down(); await p.mouse.move(z.x + z.width * 0.8, y + 4, { steps: 8 }); await p.mouse.up(); await p.waitForTimeout(400); if (await at() !== 1) fail('dragging a page back', sid, await at()); }
    for (let i = 1; i < N; i++) await p.keyboard.press('ArrowRight'); if (await at() !== N) fail('last page', sid);
    if (await p.locator('.cars [role=listitem]').count() !== 22) fail('running order', sid); if (!await p.evaluate(() => { const c = document.querySelector('.onboard canvas'), d = window.RACE.drive(); if (!c || !d) return false; d.draw(0.05); const a = d.S.me; d.draw(0.2); return c.width > 100 && d.S.me > a; })) fail('no live drive', sid);
    await p.click('.onboard'); if (!await p.locator('#stage canvas').count()) fail('watching the race', sid); await p.click('.paperup'); if (!await p.locator('.onboard canvas').count()) fail('back to the paper', sid);
    const n = await p.locator('.tower button').count(); if (await p.locator('.qtop [data-win]').count() !== tools[sid]) fail('wrong windows', sid);
    for (let i = 0; i < n; i++) {
      await p.locator('.tower button').nth(i).click(); const ids = await p.$$eval('.aq-opt[data-opt]', (x) => [...new Set(x.map((z) => z.dataset.opt))]);
      if (ids.length) { for (const id of ids) await p.locator(`[data-opt="${id}"]`).nth(1).click(); } else {
        await p.locator('.pad').first().evaluate((z) => z.scrollIntoView({ block: 'start' })); const r = await p.locator('.pad').first().boundingBox(); await p.mouse.move(r.x + 40, r.y + 50); await p.mouse.down(); await p.mouse.move(r.x + 140, r.y + 70, { steps: 6 }); await p.mouse.up();
        if (await p.evaluate(() => { const c = document.querySelector('.pad canvas'); return !c.getContext('2d').getImageData(0, 0, c.width, c.height).data.some((v) => v); })) fail('no ink', sid, i);
      }
      if (await p.evaluate(() => [...document.querySelectorAll('.scr')].some((z) => z.scrollWidth > z.clientWidth + 2))) fail('question too wide', sid, i);
    }
    if (await p.evaluate(() => ['.dock', '.qtop'].some((q) => { const d = document.querySelector(q); return d.scrollWidth > d.clientWidth; }))) fail('buttons do not fit', sid);
    if (await p.evaluate(() => { const a = document.querySelector('.say').getBoundingClientRect(), b = document.querySelector('.lm .jump').getBoundingClientRect(), c = document.querySelector('.cars').getBoundingClientRect(); return a.bottom > b.top || c.bottom > innerHeight || b.bottom > innerHeight; })) fail('side columns do not fit', sid);
    for (const x of await p.$$('.qtop [data-win]')) await x.click();
    await p.evaluate(() => { window.__ai = 'ok'; }); await p.locator('.dock [data-do=finish]').dispatchEvent('click');
    for (let i = 0; i < n; i++) {
      if (sid === 'econ' && await p.locator('[data-essay]').count()) { await p.waitForFunction(() => document.querySelector('.qgot span').textContent === '5', null, { timeout: 5000 }); if (await p.locator('.ai b, .note, .lvl, .pt').count()) fail('an essay shows its mark scheme'); }
      const st = p.locator('[data-step="1"]').first(); if (await st.count()) { await st.click(); await st.click(); } else if (await p.locator('.pt').count()) await p.locator('.pt').first().click();
      if (i < n - 1) await p.click('[data-do=mnext]');
    }
    const sum = (await p.locator('.tower em').allInnerTexts()).reduce((a, x) => a + (parseInt(x) || 0), 0), top = parseInt(await tx('#left strong')); if (await p.evaluate(() => { const a = document.querySelector('.tally .tower').getBoundingClientRect(), b = document.querySelector('.bookwrap').getBoundingClientRect(), d = document.querySelector('.dock'); return a.bottom > b.top || d.scrollWidth > d.clientWidth; })) fail('marking does not fit', sid); await p.click('[data-do=mnext]');
    const big = await tx('.big'); if (top !== sum || parseInt(big) !== sum) fail('marks do not add up', sid, sum, top, big);
    { const said = await tx('.place'), row = await p.locator('.rows3 .me b').textContent(), pts = [50, 36, 30, 24, 20, 16, 12, 8, 4, 2][row - 1] || 0; if (said !== 'P' + row || +(await tx('.pts')) !== pts || await p.locator('.rows3 > div').count() !== 22) fail('finishing place and points', sid, said, row); }
    if (await p.evaluate(() => document.querySelector('#view').scrollHeight > innerHeight + 1)) fail('result scrolls', sid);
    if (await p.locator('.lapline .tower button').count() !== n) fail('lap', sid); if (await p.evaluate(() => { const r = ['.finish', '.nextup', '.lapline'].map((q) => document.querySelector(q).getBoundingClientRect()); return r.some((z, i) => z.left < 0 || z.right > innerWidth || z.bottom > innerHeight || (i && z.top < r[i - 1].bottom)); })) fail('result does not fit', sid);
    await p.click('.lapline [data-do=times]'); if (await p.locator('.rows2 > div').count() !== n) fail('times', sid); await p.click('.times [data-do=times]');
    console.log(sid, n + ' sectors', big.replace(/\s+/g, ' '), 'from', from, 'to', await tx('.place')); await p.click('.nextup [data-do=home]');
  }
  await b.close(); s.close(); console.log(bad ? bad + ' problems' : 'no problems'); process.exit(bad ? 1 : 0);
})().catch((e) => { console.log(e); process.exit(1); });
