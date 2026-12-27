// Run with node tools/checks/space-windows.cjs (needs Playwright). The floating windows in Space (docs/v4.md): videos, writing on them,
// questions, scribble to rub out, pinning, and what each page remembers. YouTube is played by a stand-in, so this does not prove that a real
// video plays. Also the formula booklet in Lessons. Set SHOTS=<folder> to save pictures.
const assert = require('node:assert/strict'), http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..', '..'), TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const server = http.createServer((req, res) => { const file = path.join(root, decodeURIComponent(req.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html')); fs.readFile(file, (err, data) => { res.writeHead(err ? 404 : 200, { 'content-type': TYPE[path.extname(file)] || 'application/octet-stream' }); res.end(data); }); });
// YouTube's player as its documentation describes it: a frame in place of the element, with a clock that runs while it plays. A video called "blocked" can't be shown here
const YT = `window.YT = { Player: function (el, o) {
  const f = document.createElement('iframe'); f.srcdoc = '<body style="margin:0;background:#274">'; el.replaceWith(f); const me = this, say = (d) => o.events.onStateChange({ data: d }); let t = o.playerVars.start || 0, on = 0, sp = 1; me.log = []; (window.YTS = window.YTS || []).push(me); me.id = o.videoId; me.vars = o.playerVars;
  me.getCurrentTime = () => t + (on ? (performance.now() - on) / 1000 * sp : 0); me.getDuration = () => 600; me.playVideo = () => { if (!on) { on = performance.now(); setTimeout(() => say(1)); } }; me.pauseVideo = () => { if (on) { t = me.getCurrentTime(); on = 0; setTimeout(() => say(2)); } };
  me.seekTo = (s) => { t = s; if (on) on = performance.now(); else if (!me.went) me.playVideo(); me.went = 1; }; me.setPlaybackRate = (r) => { t = me.getCurrentTime(); if (on) on = performance.now(); sp = r; }; me.destroy = () => { on = 0; me.dead = true; f.remove(); };
  setTimeout(() => (window.YTBAD ? o.events.onError({ data: window.YTBAD }) : o.events.onReady({ target: me })), 30);
} }; window.onYouTubeIframeAPIReady();`;

(async () => {
  await new Promise((ok) => server.listen(0, ok)); const url = `http://localhost:${server.address().port}/index.html`, browser = await chromium.launch(), errors = [], shots = process.env.SHOTS;
  const open = async (size, more = {}) => {
    const c = await browser.newContext({ serviceWorkers: 'block', viewport: size, deviceScaleFactor: shots ? 2 : 1, ...more }), p = await c.newPage(), asked = []; p.on('pageerror', (e) => { if (!e.message.includes("reading 'update'")) errors.push(e.message); }); // no service worker here
    await c.route(/youtube\.com|ytimg|googlevideo/, (r) => { asked.push(r.request().url()); return r.fulfill({ contentType: 'text/javascript', body: YT }); }); return { c, p, asked };
  };
  const space = async (p, name, sid = 'maths') => {
    await p.goto(url); await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000); await p.evaluate(([s, n]) => { location.hash = '#/space?t=' + encodeURIComponent(A.subject(s).topics.find((t) => t.name.includes(n)).id) + '&new=1'; }, [sid, name]);
    await p.waitForSelector('#space.on'); const f = await (await p.$('#space')).contentFrame(); await f.waitForFunction(() => window.WINS && document.body.dataset.at === 'write'); await p.waitForTimeout(1000); return f;
  };
  const line = async (p, pts) => { await p.mouse.move(...pts[0]); await p.mouse.down(); for (const q of pts.slice(1)) await p.mouse.move(...q, { steps: 4 }); await p.mouse.up(); };
  const shot = (p, n) => (shots ? p.screenshot({ path: path.join(shots, n + '.png') }) : null), middle = async (f, sel) => { const r = await (await f.$(sel)).boundingBox(); return [r.x + r.width / 2, r.y + r.height / 2, r]; };

  // a modelling page also lists the modelling videos filed under other topics, and says where they are from; the exam ones play too
  const linked = async () => {
    const { c, p } = await open({ width: 1440, height: 900 }), f = await space(p, '1.2.10'); await f.click('[data-w=list]');
    const top = await f.$$eval('.vidlist > .vid', (l) => l.map((x) => x.querySelector('span').innerText.replace('\n', ' / '))); assert.ok(top.includes('Trig modelling / Trig in context'), top.join('; ')); assert.ok(top.length > 12);
    await shot(p, 'linked'); await f.click('.vidlist > .vid:has-text("Trig modelling")'); assert.equal(await f.textContent('.w-video header b'), 'Trig modelling');
    await f.fill('.vfind input', 'fx-CG100'); await f.click('.vidlist .vid:has-text("How to use the fx-CG100")'); await p.waitForTimeout(200); assert.ok((await f.$$eval('.w-video header b', (l) => l.map((x) => x.textContent))).includes('How to use the fx-CG100'));
    await p.evaluate((id) => { location.hash = '#/wheel?t=' + encodeURIComponent(id) + '&videos=1'; }, await p.evaluate(() => A.subject('maths').topics.find((t) => t.name.startsWith('1.2.10')).id)); await p.waitForSelector('#tvids a'); assert.match(await p.innerText('#tvids'), /From other topics[\s\S]*Trig modelling\s+Trig in context/); await p.waitForTimeout(900);
    if (shots) { await p.screenshot({ path: path.join(shots, 'topic.png'), fullPage: true }); await p.setViewportSize({ width: 390, height: 844 }); await p.waitForTimeout(500); await p.screenshot({ path: path.join(shots, 'topic-phone.png'), fullPage: true }); }
    await c.close();
  };
  const laptop = async () => {
    const { c, p, asked } = await open({ width: 1440, height: 900 }), f = await space(p, '1.8.4');
    assert.equal(await f.$$eval('.win', (l) => l.length), 0, 'nothing is open to start with');
    // the list is on the page's topic, and YouTube is not asked for anything until a video is picked
    await f.click('[data-w=list]'); assert.match(await f.textContent('.vidlist .now'), /substitution/i); assert.equal(await f.textContent('.w-list header b'), 'Bicen Maths'); assert.equal(asked.length, 0, 'nothing from YouTube yet');
    await f.fill('.vfind input', 'proof contradiction'); assert.ok(await f.$$eval('.vidlist .vid', (l) => l.length) >= 1); await f.fill('.vfind input', '');
    await f.click('.vidlist .vid'); await f.waitForFunction(() => window.YTS && YTS.length === 1); assert.equal(asked.length, 1); const real = await p.evaluate((v) => A.lessons.some((l) => l.video === v && l.teacher === 'Bicen Maths'), await f.evaluate(() => YTS[0].id)); assert.ok(real);
    // before the first play the sheet is out of the way, so the press lands on YouTube's own button
    const [x, y] = await middle(f, '.screen'); assert.equal(await f.evaluate(() => getComputedStyle(document.querySelector('.inklay.wet')).pointerEvents), 'none');
    await f.evaluate(() => YTS[0].playVideo()); await f.waitForFunction(() => !document.querySelector('.screen').classList.contains('through')); await p.waitForTimeout(600);
    // the pen on a playing video pauses it, and the writing stays with that moment
    await line(p, [[x - 60, y], [x, y - 40], [x + 60, y]]); await p.waitForTimeout(150); const state = () => f.evaluate(async () => { const w = WINS.all.find((v) => v.type === 'video'), k = 'v-' + w.d.v, n = await WINS.box.get(k); return n.map((q) => [Math.round(q.t), q.s.length]); });
    const first = await state(); assert.equal(first.length, 1); assert.equal(first[0][1], 1); assert.equal(await f.getAttribute('.w-video .pp', 'aria-label'), 'Play', 'it paused'); assert.equal(await f.$$eval('.line i', (l) => l.length), 1); assert.equal(await f.evaluate(() => NB.ink.page.s.length), 0, 'the page under it was not written on');
    // scribbling over it rubs it out, and Undo brings it back
    const zig = []; for (let i = 0; i < 16; i++) zig.push([x - 66 + i * 9, y + (i % 2 ? 12 : -48)]); await line(p, zig); await p.waitForTimeout(100); assert.deepEqual(await state(), [], 'scribbled out'); await f.click('.w-video .undo'); assert.equal((await state())[0][1], 1, 'and back');
    // a jump along the bar leaves it, the dot goes back to it
    await f.evaluate(() => { const i = document.querySelector('.line input'); i.value = 300; i.dispatchEvent(new Event('input')); i.dispatchEvent(new Event('change')); }); assert.equal(await f.textContent('.w-video time').then((t) => t.trim().slice(0, 4)), '5:00'); await f.click('.line i'); assert.match(await f.textContent('.wrote span'), /Your writing at/); await shot(p, 'video');
    // a second page has its own windows; a pinned one comes along, and its video is not loaded again
    await line(p, [[330, 700], [380, 720]]); assert.equal(await f.evaluate(() => NB.ink.page.s.length), 1, 'the page still takes the pen'); await f.click('.w-video .pin'); const one = await f.evaluate(() => NB.ink.page.id); await f.click('#new'); await p.waitForTimeout(300); if (await f.evaluate((id) => NB.ink.page.id === id, one)) await f.evaluate(() => NB.goSky()).then(() => f.click('#newSky')); await p.waitForTimeout(400);
    assert.deepEqual(await f.evaluate(() => WINS.all.map((w) => w.type)), ['video'], 'only the pinned one is on the new page'); assert.equal(await f.evaluate(() => YTS.length), 1, 'still the same player');
    await f.evaluate((id) => NB.open(NB.pages.get(id)), one); assert.deepEqual(await f.evaluate(() => WINS.all.map((w) => w.type).sort()), ['list', 'video'], 'the first page has its list back'); await p.waitForTimeout(400);
    // move one, resize it, tidy up
    const w0 = await f.evaluate(() => { const w = WINS.all.find((v) => v.type === 'video'); return [w.x, w.y, w.w]; }), [hx, hy] = await middle(f, '.w-video header b'); await line(p, [[hx, hy], [hx - 80, hy + 50]]); const w1 = await f.evaluate(() => { const w = WINS.all.find((v) => v.type === 'video'); return [w.x, w.y, w.w]; }); assert.ok(w1[0] < w0[0] - 60 || w1[1] > w0[1] + 30, 'it moved');
    await f.click('[data-w=forms]'); await p.waitForTimeout(200); assert.equal(await f.$$eval('.fk-sec', (l) => l.length), 15); assert.match(await f.textContent('.fk-sec.mine h3'), /Integration/); assert.equal(await f.$$eval('.fk .katex-error', (l) => l.length), 0); await f.click('[data-w=quest]'); await f.waitForSelector('.askq .qq'); await p.waitForTimeout(400);
    await f.click('#aside'); await p.waitForTimeout(700); const laps = await f.evaluate(() => { const r = [...document.querySelectorAll('.win')].map((e) => e.getBoundingClientRect()); let n = 0; r.forEach((a, i) => r.slice(i + 1).forEach((b) => { if (a.left < b.right - 1 && a.right > b.left + 1 && a.top < b.bottom - 1 && a.bottom > b.top + 1) n++; })); return n; }); assert.equal(laps, 0, 'nothing overlaps after Tidy up'); await shot(p, 'tidy');
    // the question: its answer, the pen, and the writing is still on it after going on and back
    const [qx, , qr] = await middle(f, '.w-quest .scr'); const low = qr.y + qr.height - 40; await line(p, [[qx - 50, low], [qx + 50, low - 10]]); assert.equal(await f.isVisible('.w-quest .undo'), true); const q1 = await f.textContent('.askq .qq'); await f.click('.w-quest .nx'); await p.waitForTimeout(400); assert.notEqual(await f.textContent('.askq .qq'), q1); await f.click('.w-quest .pr'); await p.waitForTimeout(400); assert.equal(await f.textContent('.askq .qq'), q1);
    assert.equal(await f.evaluate(async () => { const w = WINS.all.find((v) => v.type === 'quest'); return (await WINS.box.get('q-' + w.d.q)).length; }), 1); await f.click('.w-quest .ms'); assert.ok((await f.textContent('.scheme')).length > 30);
    // all of it is there after a reload, and the video waits to be played
    await p.waitForTimeout(300); const before = await f.evaluate(() => WINS.all.map((w) => w.type).sort()); await p.reload(); await p.waitForSelector('#space.on'); const g = await (await p.$('#space')).contentFrame(); await g.waitForFunction(() => window.WINS && window.NB && NB.pages.size); await g.evaluate((id) => NB.open(NB.pages.get(id)), one); await p.waitForTimeout(900);
    assert.deepEqual(await g.evaluate(() => WINS.all.map((w) => w.type).sort()), before); assert.equal(await g.evaluate(async () => (await WINS.box.get('v-' + WINS.all.find((w) => w.type === 'video').d.v)).length), 1); assert.equal(await g.getAttribute('.w-video .pp', 'aria-label'), 'Play');
    // the calculator is a window as well, and the bar hides
    await g.click('#calcb'); assert.equal(await g.$$eval('.w-calc iframe', (l) => l.length), 1); await g.click('#calcb'); assert.equal(await g.$$eval('.w-calc', (l) => l.length), 0); await g.click('#tuck'); await p.waitForTimeout(400); assert.equal(await g.isVisible('#dock'), false); await g.click('#untuck'); await p.waitForTimeout(400); assert.equal(await g.isVisible('#dock'), true);
    assert.equal(await g.getAttribute('#dock a', 'href'), 'https://chatgpt.com/');
    // the ChatGPT button tries the app. There is none here, so Areté stays put and offers the website
    const was = p.url(); await g.click('#dock a'); await g.waitForFunction(() => /ChatGPT app/.test(document.querySelector('#toast').textContent) && !document.querySelector('#toast').hidden, null, { timeout: 6000 }); assert.equal(p.url(), was); assert.equal(await g.isVisible('#dock'), true); await c.close();
  };

  // Economics gets EconplusDal and no booklet, on an iPad; and a video that may not be shown here says so
  const ipad = async () => {
    const { c, p } = await open({ width: 1180, height: 820 }, { hasTouch: true }), f = await space(p, 'Market structure', 'econ').catch(async () => space(p, '', 'econ')); assert.equal(await f.isVisible('[data-w=forms]'), false); await f.tap('[data-w=list]'); assert.equal(await f.textContent('.w-list header b'), 'EconplusDal'); await shot(p, 'econ-list');
    await f.evaluate(() => { window.YTBAD = 150; }); await f.tap('.vidlist .vid'); await f.waitForSelector('.sorry:not([hidden])'); assert.match(await f.textContent('.sorry'), /EconplusDal doesn’t let this one play here/); assert.match(await f.getAttribute('.sorry a', 'href'), /^https:\/\/www\.youtube\.com\/watch\?v=[\w-]{11}$/); await shot(p, 'econ-blocked');
    await f.tap('[data-w=quest]'); await f.waitForSelector('.askq .qq'); const kinds = await f.$$eval('.lv option', (l) => l.map((o) => o.textContent)); assert.ok(kinds.includes('Multiple choice') && kinds.includes('25 marks'), kinds.join()); await f.selectOption('.lv', '25 marks'); await p.waitForTimeout(400); assert.match(await f.textContent('.w-quest header b'), /25 marks/); await shot(p, 'econ-question');
    // a pen whose lift never comes does not stop the next stroke, and a finger does not write
    const pen = await f.evaluate(async () => { const c = document.querySelector('.w-quest .inklay.wet'), r = c.getBoundingClientRect(), ev = (n, x, y, o) => c.dispatchEvent(new PointerEvent(n, { bubbles: true, cancelable: true, pointerType: 'pen', pressure: 0.5, buttons: 1, clientX: r.left + x, clientY: r.top + y, ...o })); const go = (id, y, up) => { ev('pointerdown', 40, y, { pointerId: id }); for (let i = 1; i < 9; i++) ev('pointermove', 40 + i * 8, y, { pointerId: id }); if (up) ev('pointerup', 110, y, { pointerId: id }); }; go(5, 60, false); go(6, 90, true); go(7, 120, true); ev('pointerdown', 40, 150, { pointerId: 9, pointerType: 'touch' }); ev('pointermove', 90, 150, { pointerId: 9, pointerType: 'touch' }); ev('pointerup', 90, 150, { pointerId: 9, pointerType: 'touch' }); const w = WINS.all.find((v) => v.type === 'quest'); return [(await WINS.box.get('q-' + w.d.q)).length, WINS.writing]; }); assert.deepEqual(pen, [3, true]);
    await f.click('[data-w=pages]'); await p.waitForTimeout(300); await c.close();
    const cs = await open({ width: 820, height: 1180 }, { hasTouch: true }), h = await space(cs.p, 'Networks', 'cs').catch(() => space(cs.p, '', 'cs')); assert.equal(await h.isVisible('[data-w=list]'), false, 'there are no Comp Sci videos'); await h.tap('[data-w=quest]'); await h.waitForSelector('.askq .qq'); await cs.p.waitForTimeout(400); await shot(cs.p, 'cs-portrait'); await cs.c.close();
  };

  // scribble on the page itself
  const page = async () => {
    const { c, p } = await open({ width: 1180, height: 820 }), f = await space(p, '1.2.2'); const n = () => f.evaluate(() => NB.ink.page.s.length), [x] = await middle(f, '.sheaf.now .sheet'); const y = 420;
    await line(p, [[x - 60, y], [x - 20, y - 20], [x + 20, y]]); await line(p, [[x + 120, y], [x + 200, y]]); assert.equal(await n(), 2); const zig = (ox) => Array.from({ length: 18 }, (_, i) => [ox - 70 + i * 6, y + (i % 2 ? 10 : -32)]);
    await line(p, zig(x)); assert.equal(await n(), 1, 'what was under the scribble has gone, and so has the scribble'); await f.click('#undo'); assert.equal(await n(), 2, 'one Undo brings it back'); await line(p, zig(x).map(([a, b]) => [a, b + 160])); assert.equal(await n(), 3, 'over nothing it is only ink'); await c.close();
  };

  const lesson = async () => {
    const { c, p } = await open({ width: 1180, height: 820 }); await p.goto(url); await p.waitForFunction(() => window.A && A.state && A.state.questions.length > 1000);
    const go = async (subject, topic) => { const id = await p.evaluate(([s, t]) => { const r = A.taught.take(JSON.stringify({ title: 'Check ' + s, subject: s, date: '2026-12-26', topics: [A.subject(s).topics.find((x) => x.name.includes(t)).name], parts: [{ name: 'One', teach: [{ text: ['Words'] }], ask: [{ q: ['Find it'], marks: 2, working: ['$x=1$'] }] }] })); if (r.error) throw new Error(r.error); return r.lesson.id; }, [subject, topic]); await p.evaluate((x) => { location.hash = '#/lesson?id=' + encodeURIComponent(x); }, id); await p.waitForSelector('.lookb'); };
    await go('maths', '1.8.4'); await p.click('.formb'); await p.waitForSelector('#formulas .fk-sec.mine .katex'); assert.match(await p.textContent('#formulas .fk-sec.mine h3'), /Integration.*For this lesson/); await p.waitForTimeout(200); await shot(p, 'lesson');
    const at = () => p.evaluate(() => { const r = document.querySelector('#formulas').getBoundingClientRect(); return [r.left, r.top]; }), a = await at(), r = await (await p.$('#formulas header b')).boundingBox(); await line(p, [[r.x + 20, r.y + 10], [r.x - 180, r.y + 60]]); const b = await at(); assert.ok(b[0] < a[0] - 100, 'it moves');
    await p.evaluate(() => A.render()); assert.equal(await p.$$eval('#formulas', (l) => l.length), 1, 'it stays when the page is drawn again'); await p.fill('#formulas input', 'binomial'); assert.ok(await p.$$eval('#formulas .fk-sec:not([hidden])', (l) => l.length) < 8); await p.click('#formulas .x'); assert.equal(await p.$('#formulas'), null);
    await p.click('.formb'); await p.waitForSelector('#formulas'); await p.evaluate(() => { location.hash = '#/lessons'; }); await p.waitForTimeout(300); assert.equal(await p.$('#formulas'), null, 'it goes with the lesson'); await go('econ', 'Fiscal'); assert.equal(await p.$('.formb'), null, 'Economics has no booklet'); await c.close();
  };
  try { await Promise.all([laptop(), ipad(), page(), lesson()]); await linked(); assert.deepEqual(errors, []); console.log('Space windows checks passed'); } finally { await browser.close(); server.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
